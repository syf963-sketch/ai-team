# 第五轮修复第二批：服务器守门层三件（问题⑤ P1）

- 执行时间：2026-12-05 06:56–07:06Z（温哥华 2026-12-04 晚）；服务器 43.129.189.30
- 改前备份：gatekeeper.py.bak-freeze-remote-20261205、boardcheck.py.bak-align8-20261205、crontab.bak-hbtest-20261205（均在服务器原目录）

## 1. 冻结核查加远程验证路径

- 改动：gatekeeper.py 的 freeze 对非 live 条目新增 remote_freeze_check()——每轮经 GitHub API 只读解析 ref→commit，再比对登记 commit 与每个冻结文件在该 commit 下的 blob sha；不一致走 ALERT FREEZE_REMOTE_VIOLATION。支持可选只读凭证 ~/gatekeeper/github.env（GITHUB_TOKEN=），服务器现无此文件（按设计不持 GitHub 凭证），配上后同一路径直接实查。
- 实测（2026-12-05T06:56:33Z 手动跑一轮）：API 对私有库 stock-sim 返回 http=404，日志落行：
  `FREEZE_REMOTE_UNAVAILABLE repo=syf963-sketch/stock-sim ref=refs/heads/frozen/stock-short-v1.3-final http=404 reason=repo_not_visible_without_credential (entry stays unmonitored; remote path attempted every run, not silently skipped)`
  汇总行：`FREEZE CHECK entries=1 live_checked=0 unmonitored=1 remote_checked=0 remote_unavailable=1 violations=0`
- 口径：条目继续如实标 unmonitored，但原因每轮明写、远程路径每轮真试，不假装查过。

## 2. boardcheck 对齐（11 → 8）

- 改动：boardcheck.py 新增遗留口径规则——旧板 ai-tuan-dui-liu-cheng-biao / prod_stages 的无证据行属已结案方案线的阶段标记（结案证据在目标文件夹，不在 ai-team 仓库口径内），排除出对账总数并在报告中逐条列明；有证据的 prod_stages 行、其他表的无据行照旧核查报警，不放水。
- 实测（2026-12-05T06:56:33Z）：`BOARDCHECK total=8 verified=8 claimed_unverified=0 no_evidence=0 excluded_legacy=3`（此前为 total=11 / no_evidence=3）。被排除 3 条：方案一 · Animagine、方案三 · WAI v16、方案四 · NoobAI 1.1，逐条列于服务器 ~/reconcile/board-reconcile-report.md「已排除」节。

## 3. 心跳报警通道实测——未通过（如实记录）

- 做法：06:56Z 注释停 :47 心跳 cron 行（备份后改）；06:56:43Z 向该 check 的 ping URL 发 /fail 信号，HTTP 200 受理；07:04:09Z 用备份还原 cron 并手动跑 heartbeat.py，输出 `HEARTBEAT fresh age=0.13h ping HTTP 200`，gatekeeper.log 心跳行新鲜，恢复确认。
- 结果：06:59Z、07:03Z、07:06Z 三次查用户 Gmail，healthchecks.io 来信只有 2026-12-04 的两封登录邮件，**没有 down 报警邮件、也没有恢复邮件**。
- 结论：ping 侧是通的（每小时 HTTP 200），但外部报警派发侧未能证实触发——该 check 的通知通道很可能没有真正武装，与第五轮证据 U5（Healthchecks 外部侧未核实）一致。本次不冒充通过；坐实需用户登录 healthchecks.io 后台确认该 check 的通知集成已开启后再复测。
