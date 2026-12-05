# 物理断路关口 · 建档记录（2026-12-05）

> 依据：用户 2026-12-05 拍板按 Gemini「物理断路」方案建关口（评估见 `team-process-secretary-bypass-gemini-evaluation.md`），取代 Muse 自查报告原方案中的对账／报警／事故台账那套——那些不建。整套封顶两个轻量脚本。

## 交付物（本机 `~/workspace/scripts/`）

| 脚本 | 行数 | 职责 |
|---|---|---|
| `inbound-gate.py` | 106 | 入站/回传硬路由：`check <file> --task <name>`、`register-brief <ticket.json> <brief-file>` |
| `report-hash-hook.py` | 103 | 状态哈希去重＋超时：`touch`、`set-status`、`should-report`、`check-timeouts` |

状态文件：`gate-state.json`（按任务累计直读字数）、`report-state.json`（artifact_hash／last_reported_hash／last_output_ts／status）。隔离目录：`~/workspace/quarantine/<task>/`。

## 口径

- 单件 ≤3000 字且任务累计直读 ≤3000 字 → PASS；超限 → 原文移入隔离目录、原路径留占位说明、生成简报工单 JSON（源路径、字数、要求）。累计计数防拆分绕行。
- 简报登记：≤2000 字且含四格标记（核心结论／硬数字／异议与风险／原文路径）才标 resolved。
- 哈希钩子：哈希未变且状态未跃迁 → SILENT（禁占位汇报）；新产物或状态变 done/failed/timeout → REPORT；running 超 15 分钟无新产出 → check-timeouts 列出。

## 自测结果（2026-12-05 真跑）

1. 4,800 字假报告 → `BLOCKED chars=4800`，工单生成于 `quarantine/selftest/ticket-20261205T081147.json`，原路径留占位说明。✔
2. 400 字文件 → `PASS chars=400 task_cumulative=400`。✔
3. 同任务两段各 2,000 字：第一段 PASS（累计 2,000），第二段 `BLOCKED`（累计将超 3,000），拆分绕行被拦。✔
4. 哈希钩子：新产物 → REPORT；未变 → `SILENT reason=no_change`；产物变更后 → REPORT。✔
5. 造一条 30 分钟无产出的 running 记录 → `check-timeouts` 输出 `TIMEOUT task=stale-demo idle_min=30.0`。✔
6. 附带验：register-brief 对合规四格简报输出 RESOLVED。✔
（演示任务条目已从两份状态文件清除，生产状态从空起步。）

## 诚实边界

- **脚本不调用 DeepSeek**：用户无 DeepSeek API、网页版靠派单。脚本只负责拦截与生成工单；把工单派给 DeepSeek 文书秘书压简报、再 register-brief 登记，这一段仍靠派单流程，不是全自动。
- 关口拦的是「经文件进出」的材料；Muse 在对话里被直接贴入的长文不在脚本射程内，靠工单纪律与本记录在案。
- 超时检测是被动查询（check-timeouts 需被调用），未挂常驻定时器；如需自动巡检再议。
