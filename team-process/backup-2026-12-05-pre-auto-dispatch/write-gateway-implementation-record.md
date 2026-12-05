# 受限写库网关实施记录（不经 Muse 的 ai-team 写库通道）

日期：2026-12-04（温哥华）。用户拍板背景：WorkBuddy 的 GitHub 连接器（腾讯 CodeBuddy-Connector GitHub App）权限由厂商定死为只读、写回实测 403、我方无开关可开，故另建一条独立写库通道，让 Muse 没 token 时顶班者也能把产出落进 ai-team 库。

## 架构（两段式，全程无模型参与）

1. **服务器端网关**（腾讯云 <server-ip-redacted>）：`~/write-gateway/gateway.py`，systemd 服务 `write-gateway.service`（User=ubuntu、AmbientCapabilities=CAP_NET_BIND_SERVICE、Restart=always、已 enable）。只负责收单、鉴权、校验、脱敏扫描、排队（`~/write-gateway/queue/`），**不持有任何 GitHub 凭证**。源码副本：`~/workspace/scripts/write-gateway-server.py`。
2. **本机端提交器**（Muse VM）：`~/workspace/scripts/write-gateway-committer.py`，常驻 Python 进程（脱离会话存活），自持一条 SSH 主连接轮询服务器队列（20 秒一轮，轮询复用同一连接、不反复登录），用 custom.github-pat 连接器的既有代理凭证方式执行 GitHub 提交，逐单读回 blob SHA 核验，再把结果 JSON 写回服务器 `~/write-gateway/results/<id>.json` 并在服务器日志补 COMMIT 行。纯确定性脚本，不吃模型 token——Muse 模型没额度时照常运行。

**与原设想的一处如实偏差**：PAT 真值在本环境里不存在、不可导出——连接器用的是 authd 代理凭证（`hsurr:`），只在本机发往 api.github.com 时由系统换成真值，无法把真值文件放到服务器上。所以「提交」一段留在本机以脚本形式跑，服务器端零 GitHub 凭证，安全性反而更高。PAT 权限未做任何扩大（仍仅 ai-team、Contents 读写、2027-03-04 到期），stock-sim 私有库全程未碰。

## 端点

- 写/删：`POST http://<server-ip-redacted>:443/write`，请求头 `X-Gateway-Secret: <口令>`，请求体 JSON `{op: "write"|"delete", path, content_base64, message}`。受理回 202 + 请求 id。
- 查结果：`GET http://<server-ip-redacted>:443/status/<id>`（queued / done / failed，含 commit SHA）。
- 健康：`GET http://<server-ip-redacted>:443/health`。
- 客户端脚本（顶班者/测试用）：`~/workspace/scripts/write-gateway-client.py`（口令经 SSH 从服务器 env 文件进程内取用，不打印、不落盘）。

## 凭证存放（只记位置，不记值）

- 网关共享口令：服务器 `/home/ubuntu/write-gateway/gateway.env` 里的 `WG_SECRET`（文件权限 600，目录 700；口令在服务器端生成，从未离开服务器、未进任何日志/记录）。
- GitHub PAT：仍在 Muse 连接器（custom.github-pat）的凭证托管里，本通道没有复制、导出或新存任何一份。

## 校验规则（网关侧，提交前全过才排队）

- 口令头不对 → 401；仓库写死 syf963-sketch/ai-team，无参数可改。
- path：不许绝对路径、不许 `..`/`.` 段、不许反斜杠与双斜杠、不许 `.git`，长度 ≤300。
- 只许文本扩展名：.md .txt .json .yaml .yml .csv；解码后 ≤200 KB（204800 字节）；必须 UTF-8。
- 脱敏扫描（与服务器 gatekeeper.py 的 SCAN_PATTERNS 同口径，另加私钥头一条）：github_token（ghp_/github_pat_）、api_key_sk（sk-）、secret_assignment、cn_mobile、email、local_abs_path、私钥头（-----BEGIN … PRIVATE KEY-----）。命中 → 422 scan_blocked，不排队、不落库。

## 端到端实测（2026-12-04 17:18–17:19 UTC）

模拟 WorkBuddy 侧调用（客户端经 SSH 隧道调网关 HTTP 接口——本机出口对该服务器 HTTP 直连不通，见下方待办；网关→排队→提交→核验全链真实执行）：

- 写入 `workbuddy-write-gateway-test.md`（186 字节）：受理 id `20261204T171840-d5d711`；commit `222ea75e372c64e931d15b6688e72ead37a35a42`；blob `87e337f4da5b4ea796710e03aba56ea2d0240373`；提交器读回核验 verified=true。
- 独立读回：raw 链接 `https://raw.githubusercontent.com/syf963-sketch/ai-team/main/workbuddy-write-gateway-test.md` 返回 200，与原文 diff 一致（CONTENT_IDENTICAL）。
- 删除：commit `9b5abe9629b38f4230c506d97fe5fca76f84fd84`，verified=true；其后用连接器查该文件返回 404 Not Found，库已恢复干净。
- 负向测试：含假 ghp_ token 的内容 → 422 scan_blocked（hits=github_token），未排队未落库；`../evil.md` 路径 → 400 bad_path。

## 日志

- 服务器：`/home/ubuntu/write-gateway/gateway.log`——每单一行 ACCEPT（时间、id、op、path、字节数、scan=PASS）+ COMMIT（commit SHA、status、verified）；拦截记 SCAN_BLOCK / REJECT。注：首两单的 COMMIT 行是提交器日志组件修复后按结果 JSON 补记的（行尾标 backfill=1），其余为实时写入。
- 本机：`~/workspace/scripts/write-gateway-committer.log`（提交器逐单处理记录）。
- 结果回执：服务器 `/home/ubuntu/write-gateway/results/<id>.json`；已处理队列文件归档在 `/home/ubuntu/write-gateway/done/`。

## 停用 / 吊销方法

- 停网关：服务器 `sudo systemctl stop write-gateway`（彻底停用加 `disable` 并删 `/etc/systemd/system/write-gateway.service`）。
- 停提交器：本机 `pkill -f write-gateway-committer.py`（重启命令：`cd ~/workspace/scripts && setsid nohup python3 write-gateway-committer.py > write-gateway-committer.out 2>&1 < /dev/null &`；VM 重启后需手动拉起一次）。
- 换口令：改服务器 `gateway.env` 的 WG_SECRET 后 `sudo systemctl restart write-gateway`，旧口令即刻失效。
- PAT 吊销/轮换：仍走 GitHub 设置或连接器重连，与本通道无关；PAT 一吊销，提交器立刻无法提交（网关只会排队报警，不会越权）。

## 遗留待办（如实）

1. **外部直达性未完全确认**：网关在服务器上监听 0.0.0.0:443、本机 health 实测通、服务器 ufw 未启用；但从 Muse VM 出口直连该地址 HTTP 不通（本环境出口白名单限制），实测改走 SSH 隧道完成。WorkBuddy 网页版等真正外部调用方能否直达，取决于腾讯云轻量控制台的防火墙规则——若外部调用失败，需用户在 Lighthouse 控制台确认/放行入站 TCP 443（控制台操作，本次未动）。
2. 当前为 HTTP + 口令鉴权；后续可加 TLS（自签或域名证书）作为加固项。
