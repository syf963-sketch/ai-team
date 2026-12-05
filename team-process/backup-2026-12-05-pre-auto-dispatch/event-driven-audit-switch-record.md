# 事件驱动审计切换记录（Audit #6 第 6 条落地，2026-12-05）

用户批准：2026-12-05（方向批准于当日早些时候，实施令「改」）。

## 停用的盲查 cron（已核验不在 cron 列表）
- `pilot-flow-watch-5min`（每 5 分钟巡检）
- `board-audit-fix-10min`（每 10 分钟看板审计）

## 新机制
- Hook `repo-head-audit-watch`：60 秒一轮零 token 脚本只查 ai-team / stock-sim 两库 HEAD，与状态文件比对；无变化 silent 不唤醒，有变化才 wake agent 执行对账。
- Worker 职责完整迁移自两个旧 job：在跑活对账与卡住报警、企划部表证据对账、防回退四条硬规矩、测试运行逐版一行、新任务换届、board-audit.py 违规修复、用量账完整性死规则（usage_entry_missing）；每轮记录追加到 hidden_files/event-audit-rounds.jsonl。

## 验证（2026-12-05 12:23–12:24 MST，主代理亲自核验）
- dry_run 三态全对：状态初始化 silent、无变化 silent、假变化（HEAD 清零模拟）wake 且 payload 正确（ai-team from 0000… to a8350f08）。
- 启用后已发生一次真实 wake 并进入执行（日志含 execute_resolve_run_id）。
- 两旧 cron 经 cron.list 核验确已移除；其他 cron（WorkBuddy 巡检、哨兵、保活等）未动。

## 说明
执行切换的子代理在收尾前结束、未落本记录，本记录由主代理核验后补写。
