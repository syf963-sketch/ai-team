# 止血三件实施记录（Gemini 第五轮评估「优先改三件事」第 1 件，2026-12-05）

用户 2026-12-04 晚批准开工。三件均已落地并实测验收，证据如下（时间为 UTC）。

## 1. 队列滞留报警搬到腾讯云服务器

- 新增服务器侧纯脚本 `~/write-gateway/queue-stall-check.py`（腾讯云 43.129.189.30）：直接查网关队列目录，文件滞留超 10 分钟即报警——同时写 `~/write-gateway/gateway-alerts.log` 与 `~/gatekeeper/gatekeeper-alerts.log`（与守门脚本同一报警流）；脚本带 Healthchecks 失败信号钩子（读 `~/write-gateway/queue-alert.env` 的 HC_FAIL_URL），但服务器上没有为该信号单独建的 Healthchecks 检查项，故该钩子已装未设值——当前落地的报警通道是服务器本地双报警文件，不依赖 Muse 本机存活。cron 每 5 分钟一行已加入（原有 :17 守门、:47 心跳两行未动）。
- 自测（隔离测试队列目录）：回拨 15 分钟的假单 → 06:47:44Z `QUEUE_STALL id=selftest-fake-1 age_seconds=900 threshold_seconds=600 source=server-check` 两处报警文件均落；移除后 `QUEUE_CLEAR` 正常落账。
- 真单实测：停本机提交器后经网关下真实写单 id `20261205T064812-0875c2`，回拨排队时间 → 06:48:12Z 服务器侧 `QUEUE_STALL` 触发；重启提交器排空后 06:49:08Z `QUEUE_CLEAR previously_alerted=['20261205T064812-0875c2']`。
- 如实备注：首轮尝试时因变量名误读（口令变量为 WG_SECRET）产生过一条空 id 的测试报警行（06:48:05Z）及随后的 QUEUE_CLEAR，已清理队列里的误触空文件，报警日志原文保留不删改。

## 2. 提交器心跳确认

- 本机提交器 `write-gateway-committer.py` 改为每轮（约 20 秒）写心跳 `~/workspace/scripts/failover-state/committer-heartbeat.json`（ts＋pid＋上轮处理数，原子替换写）。
- 哨兵 `failover-sentinel-tick.py` 探活新增心跳新鲜度：健康文件 `submitter-health.json` 新增 `heartbeat_age_seconds`、`heartbeat_stale` 字段；心跳超 15 分钟未更新判 stale，由新鲜转 stale 时经既有 needs-attention 通道报警。
- 验收：心跳连续推进实测 06:49:16Z → 06:49:37Z（pid 74993）；哨兵 06:49:22Z 一拍读到 hb_age=6、hb_stale=false；`write-gateway-committer.service` enabled＋active。

## 3. 网关落库自动 SHA-256 回执

- 提交器回执（服务器 `~/write-gateway/results/<id>.json`）新增 `content_sha256` 与 `readback_sha256`：写单为所写内容的 SHA-256 与落库后读回内容的 SHA-256，两者与 blob sha 一并比对，一致才 verified=true；删单回执带被删内容的 SHA-256、被删 blob sha 与删除提交号。服务器 gateway.log 的 COMMIT 行同步带 sha256 字段。
- 验收（真实写单＋删除单，路径 team-process/gateway-sha256-selftest.md）：
  - 写单 id `20261205T064812-0875c2`：commit `6d0fad5b92be16fdbf016dc4f99919be0970a3c9`，blob `37b1cb19c867d1a41df9a9465066c29f16273287`，content_sha256＝readback_sha256＝`50add79385f2c410419f357008017a50120bcda5444d3e89403109303b83b89d`，verified=true。
  - 删除单 id `20261205T064908-0475df`：commit `10c7683044e41e916556245bb5042d67194b07bb`，blob_sha 与 content_sha256 同上，verified=true。测试文件已删除，库内无残留。

## 未做/未变（如实）

- 网关调用方口令如何交付 WorkBuddy 一事不在本单范围，未动。
- 整机重启实测仍未做（与 D6 记录同一缺口）。
- 本记录经写库网关→常驻提交器自动提交 ai-team 库 team-process/，回执含 SHA-256（提交号见仓库读回）。
