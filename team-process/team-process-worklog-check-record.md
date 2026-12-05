# 守门脚本 worklog-check 子命令实施记录

日期：2026-12-04（温哥华）／实施：Muse 侧工人（服务器批次单连接完成）

## 背景

用户 2026-12-05 新规：每个 AI 在 ai-team 库 `team-process/work-logs/` 各有一本工作日志（doubao/deepseek/grok/gemini/workbuddy-work-log.md），每干完一件活必须留一条；防忘靠结构——守门脚本每小时对账，缺条目报警（WORKLOG_MISSING）。本记录为该对账机制的落地实施。

## 改了什么

1. **gatekeeper.py 新增子命令 `worklog-check`**（服务器 ~/gatekeeper/gatekeeper.py，改前备份 gatekeeper.py.bak-worklog-20261205；文件头 docstring 同步加第 6 条说明；现有子命令逻辑未动）：
   - 读通道沿用 gatekeeper 既有的无凭证 GitHub API 通道（gh_get，公开库 ai-team），经 Contents API 拉 5 本日志全文，不新引入任何凭证。
   - 逐本核对：①文件拉不到或无条目 → 报警 `ALERT WORKLOG_MISSING`；②「建本」之后的新条目逐条查字段（日期／活名／结论／指针，条目以全角／分隔），缺字段 → 报警 `ALERT WORKLOG_FIELD_MISSING`（注明缺哪项）；③本子最新条目距今超过 7 天（按温哥华日期）只在 gatekeeper.log 记 `WORKLOG INFO`，不报警（没活干不算错）。
   - 每轮在 gatekeeper.log 记一行汇总：`WORKLOG CHECK books=5 ok=<n> missing=<n> field_missing=<n>`；报警行写入 gatekeeper-alerts.log，格式与既有 ALERT 行一致。
2. **crontab :17 行尾追加** `gatekeeper.py worklog-check`（排在 freeze 之后），改完读回核对无误；:47 heartbeat 行未动。

## 验收（手动跑一次，五本刚建、只有建本条目）

- 命令输出：`WORKLOG OK books=5 ok=5 missing=0 field_missing=0`（退出码 0）
- gatekeeper.log 新行原文：`2026-12-05T06:00:20Z WORKLOG CHECK books=5 ok=5 missing=0 field_missing=0`
- gatekeeper-alerts.log 无 WORKLOG 报警行（不误报，符合预期）
- gatekeeper.py 改后 19,142 字节，py_compile 通过。
