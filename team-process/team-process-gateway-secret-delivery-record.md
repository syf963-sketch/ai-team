# 网关口令交付落实记录（WorkBuddy 自助落库）

> 事项：写库网关调用口令交付给 WorkBuddy，使其能自行经网关落库，不再每次靠 Muse 代落。
> 对应红榜 #6（已划掉结案）；小本子第 55 条。
> 本记录绝不含口令本身：口令只存在于服务器 `gateway.env` 与 WorkBuddy 项目配置两处。

## 一、用户拍板

- 2026-12-04 用户拍板：口令交付走**配置方式**——写入 WorkBuddy「AI团队执行层」项目配置，持久保存、自动使用。
- 理由：用户要最省事（两个选项里明确选省事的那个，不走每次临时授权）。

## 二、落实路径

1. 口令正本：腾讯云服务器 `~/write-gateway/gateway.env`（权限 600，从未离开服务器存放口径不变）。
2. Muse 侧取回一份，存本机 `~/workspace/.secrets/gateway-secret.txt`（文件 600、目录 700），仅作交付中转，不进仓库、不进任何记录正文。
3. 经用户设备浏览器把口令写进 WorkBuddy「AI团队执行层」项目的项目指令，新增段（网关脚本路径＋口令＋使用口径）；保存后重开核对，配置在位。
4. WorkBuddy 落库时从项目配置取口令，设入环境变量后调用网关 /write 落单。

## 三、端到端验证证据（2026-12-04 晚，温哥华）

- WorkBuddy 在项目内新对话中，用项目配置里的口令自助落库一张测试单：
- 受理 id：`20261205T070619-b19191`（网关 UTC 时间戳）
- POST /write → **202 queued**；轮询 /status → **done**
- 落库文件：ai-team `team-process/gateway-secret-selftest.md`
- 文件 103 字节；blob sha `790ef123c085735a42099ac9288d0aa93920e3ae`；内容 sha256 `4c4de503…`
- 经 PAT 读回：字节级一致 ✓
- 结论：WorkBuddy 自助落库通道打通，红榜 #6 结案。

## 四、过程中发现的真问题（已修）

- **网关 /write 不收 `{"path","content"}`**：返回 400 `missing_content`；实际字段是 **`content_base64`**（内容 base64 编码）。WorkBuddy 改用 content_base64 后一次通过。
- `land_via_gateway.py` 原按 `{"path","content"}` 写 payload，照它跑必然 400——已同步修正为 content_base64，本地副本与仓库版一并更新。
- 附带：该脚本 import 的 `scan_gate` 本地预检模块从未被创建（仓库与本地均无此文件），脚本原样根本跑不起来；已把 import 改为可选（缺失则跳过本地预检并打印提示）。**网关服务端脱敏扫描为权威防线**（建成时实测含假密钥文件被 422 scan_blocked 拒绝），本地预检只是预检、缺失不降低安全性。

## 五、后续口径

- WorkBuddy 落库一律走网关＋项目配置口令；再报「没有口令」即为配置丢失，按本记录第二节重配。
- 口令轮换时：改服务器 gateway.env 与 WorkBuddy 项目配置两处，同步更新即可。
