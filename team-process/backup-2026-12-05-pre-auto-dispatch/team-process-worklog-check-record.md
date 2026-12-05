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

## 补充两点核实（2026-12-04 温哥华续查）

背景：实施时中途补过两点要求，原回报未提，本节逐条核实——结论是两点在原代码里都**不在**，本次已补齐（gatekeeper.py 改前备份 gatekeeper.py.bak-worklogfix-20261205，只改 worklog-check 相关段，其他子命令未动，py_compile 通过）。

1. **死指针检查——原本没有，刚补上。** 新增 extract_repo_pointers / repo_path_exists：条目里的「详细材料文件指针」若指向本仓库路径（裸 team-process/… 路径，或 github.com/syf963-sketch/ai-team 的 blob/tree 链接），经 Contents API 验存在，干净 404 才记 WORKLOG_DEAD_POINTER；指向仓库外的指针（本地路径、私有库、外部链接）一律跳过不报；网络等其他错误按「存在」处理，防误报。死指针计数进汇总行 dead_pointer=\<n\>，并令该本不计 ok。
2. **首周只记录不报警——原本没有，刚补上。** 常量 WORKLOG_OBSERVE_DEADLINE＝2026-12-12 00:00（温哥华时间），即观察期覆盖到 2026-12-11 全天：期内 worklog-check 的全部问题行（WORKLOG_MISSING／WORKLOG_FIELD_MISSING／WORKLOG_DEAD_POINTER）经 report() 改标 WORKLOG_OBSERVE、只写 gatekeeper.log，不写 gatekeeper-alerts.log；2026-12-12 起自动恢复写 alerts，无需再改代码。

验收：

- 观察路由合成测试（临时日志文件＋构造的问题条目，不碰真实日志与真实五本）：5 本各触发 1 条 FIELD_MISSING＋1 条 DEAD_POINTER，10 条问题行全部以 WORKLOG_OBSERVE 落入临时 gatekeeper.log，临时 alerts 文件未生成；汇总 field_missing=5 dead_pointer=5 observe=1。
- 真实五本手动跑：输出 `WORKLOG OK books=5 ok=5 missing=0 field_missing=0 dead_pointer=0 observe=1`；gatekeeper.log 新行原文：`2026-12-05T06:04:07Z WORKLOG CHECK books=5 ok=5 missing=0 field_missing=0 dead_pointer=0 observe=1`；gatekeeper-alerts.log 行数前后不变（190→190），其中 WORKLOG 行总数为 0，不误报。
