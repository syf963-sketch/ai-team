# 仓库→GPU 桥 · build-01 简报（残余清单 A1 第一段）

- 日期：2026-12-04（UTC 07:42 实跑）
- 范围：流程基础设施，**不是出图活**。本段未启动 GPU 实例、未生成图片、未产生任何 GPU 费用。
- 依据：A1 原文（`team-process-audit-residuals.md`）＋`workbuddy-auto-bridge-verification.md`（WorkBuddy 桌面桥路线已弃，本桥按外审建议改走「脚本轮询仓库任务单＋vast-ssh.sh」）。

## 设计

链路：任务单 JSON 写进公开库 ai-team `gpu-bridge/tasks/` → 桥脚本轮询 → 领取 pending 单（status 改 claimed 并提交）→ 调 `~/workspace/scripts/vast-ssh.sh` 驱动 Vast 实例 63708568 的 ComfyUI（真实段，后续）→ 结果存回 `gpu-bridge/results/<task_id>/` → 任务单写回 done＋结果指针。

任务单格式（全文见仓库 `gpu-bridge/README.md`）：字段 task_id / created_at / created_by / type / dry_run / status（pending→claimed→done|failed）/ claimed_by / claimed_at / finished_at / params（workflow、prompt_summary、seed、count、size）/ result（pointer、files、note）/ history 流水。

## 本段产出

1. 桥脚本：`~/workspace/scripts/repo-gpu-bridge.py`（子命令 seed / run / status；经 custom.github-pat 连接器走 GitHub Contents API，令牌不进进程与日志）。
2. 安全闸：默认 dry-run；`--execute` 在 build-01 直接拒绝（exit 2，已实测），真实执行未启用，防误触开机/花钱。
3. 仓库目录：ai-team 新增 `gpu-bridge/README.md`（格式规范）＋示例任务单 `gpu-bridge/tasks/gb-20261204-001.json`（dry_run=true）。

## dry-run 实跑证据（2026-12-04T07:42Z，日志 `~/workspace/scripts/repo-gpu-bridge.log`）

| 步 | 结果 | 提交号（前 12 位） |
|---|---|---|
| seed README | HTTP 201 | 242c98b6a2c6 |
| seed 示例任务单 | HTTP 201 | 925bd85c5fea |
| 轮询发现 | 1 张 pending 单 | — |
| 领取 claimed 写回 | HTTP 200 | bacab5671c47 |
| 模拟执行 | 仅日志记录 3 条 WOULD 行（ssh/提交工作流/回传路径），未真连 | — |
| done 写回 | HTTP 200 | c752cff2736c |
| 读回核验 | 仓库内任务单 status=done、claimed_by=repo-gpu-bridge/build-01、blob sha 992b9184dff6 | — |
| --execute 守卫 | REFUSED，exit 2，未联系任何主机 | — |

## 未做（后续段，须另行排期/验收）

- 真实执行段：开机策略（实例停机时桥不得自行开机，须定规矩）、vast-ssh 调用、ComfyUI 队列提交、结果图回传仓库、失败重试与超时。
- 常驻轮询：cron/定时拉起（现为手动单次运行）。
- 与 A4 运维代理岗的合并口径（PAT 已配通，代理岗未建）。

## 结论

A1 第一段完成：任务单格式已定、桥脚本已建、dry-run 全链（发现→领取→模拟→写回→日志）已实跑验证。A1 整体未结案——真实出图段未启用，待图片线解冻后另段验收。
