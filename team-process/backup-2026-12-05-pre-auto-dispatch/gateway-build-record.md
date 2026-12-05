# WorkBuddy 受限写库网关建成记录

日期：2026-12-04（温哥华）。用户当日亲自下令开建并实测收尾。实施细节全档见 `write-gateway-implementation-record.md`，本文件只记建成结论与本次补完实测。

## 结论：已建成、端到端实测通过（2026-12-04 第二轮复测）

网关用途：让 WorkBuddy 侧会话（内挂 DeepSeek 等）能把产出文件写进 GitHub 公开库 ai-team（WorkBuddy 本身对 GitHub 只有读权限）。

## 架构（如实，含与原设想的一处偏差）

两段式、全程无模型参与：
1. **服务器端网关**（腾讯云 <server-ip-redacted>）：`~/write-gateway/gateway.py`，systemd `write-gateway.service`（active＋enabled、Restart=always）。只负责收单、口令鉴权、路径/扩展名/大小校验、脱敏扫描、排队，**不持有任何 GitHub 凭证**。端点：`POST :443/write`（头 `X-Gateway-Secret`）、`GET :443/status/<id>`、`GET :443/health`。
2. **本机端提交器**（Muse VM）：`~/workspace/scripts/write-gateway-committer.py` 常驻进程，轮询服务器队列，用 custom.github-pat 连接器的代理凭证经 GitHub Contents API 提交，逐单读回 blob SHA 核验后回写结果。

**偏差说明**：原设想「PAT 存服务器」，实测不可行——连接器凭证是 authd 代理凭证（`hsurr:`），真值不存在、不可导出。故改为提交段留在本机脚本、服务器零 GitHub 凭证，安全性更高；PAT 权限未扩大（仅 ai-team、Contents 读写、2027-03-04 到期），stock-sim 未碰。调用方口令与 PAT 完全分开：口令只存服务器 `gateway.env`（600 权限），从未离开服务器。

## 脱敏扫描（提交前拦截，命中即 422 不落库）

github_token（ghp_/github_pat_）、api_key_sk（sk-）、secret_assignment、cn_mobile、email、local_abs_path、私钥头。与服务器 gatekeeper.py 同口径。另有路径校验（禁绝对路径/`..`/`.git` 等）、仅文本扩展名（.md/.txt/.json/.yaml/.yml/.csv）、≤200 KB、须 UTF-8。

## 本次补完（2026-12-04 14:47–14:52 温哥华）

盘现状发现唯一缺口：本机提交器进程已停（网关服务本身一直 active）。已按实施记录命令重新拉起（21:47:56Z、21:49:25Z 两次启动日志，第二次为最终存活实例）。其余组件无缺口，未推倒重来。

## 端到端复测结果（模拟 WorkBuddy 侧调用，经 SSH 隧道调网关接口）

- 写入 `gateway-selftest.md`（186 字节）：受理 id `20261204T214820-6ee74a`，scan=PASS；提交 commit `0beaf2691e2704f8358aa3706b61d097dbfb5809`，提交器 verified。
- 独立读回：raw 链接返回 HTTP 200，186 字节，与原文 diff 一致（CONTENT_IDENTICAL）。
- 负向测试：含假 `sk-` 串的文件 → HTTP 422 `scan_blocked`（hits=api_key_sk），未排队、未落库。
- 清理：删除 id `20261204T215028-92cb8e`，commit `f1b90af9ee05c467704fe8b8c877d3272f009478`，verified=true；其后 raw 返回 404，库恢复干净。
- 首轮实测（同日 17:18 UTC）另有 ghp_ 假串拦截与 `../evil.md` 路径拒绝记录，见实施记录。

## 已知限制（如实）

1. **提交器不随 VM 重启自启**：VM/服务重启后需手动拉起一次（命令见实施记录）；本次盘点即因此发现它已停。网关排队不丢单，提交器拉起后自动补交（本次实测即如此）。
2. **外部直达性未完全确认**：从 Muse VM 出口直连服务器 :443 不通（出口白名单），实测走 SSH 隧道；WorkBuddy 网页版等真实外部调用方能否直达，取决于腾讯云 Lighthouse 控制台防火墙是否放行入站 TCP 443——需用户在控制台确认，本次未动控制台。
3. 当前为 HTTP＋口令鉴权，TLS 为后续加固项。
