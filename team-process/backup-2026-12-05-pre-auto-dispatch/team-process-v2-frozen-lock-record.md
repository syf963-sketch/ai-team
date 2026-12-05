# [FROZEN] 章节冻结物理锁 — 实施记录（外审清单第 8 项，2026-12-04 落地）

## 1. 标签规范

- **命名格式**：冻结 ref 一律以 `frozen/` 或 `frozen-` 前缀命名，格式 `frozen-<项目>-<基线版本>`（标签）或分支 ref `frozen/<项目>-<基线版本>`。例：`frozen/stock-short-v1.3-final`。
- **冻结登记**：每个冻结条目登记进守门脚本注册表（服务器 `~/gatekeeper/frozen.json`），字段：repo、ref、ref_type（tag/branch）、commit（冻结时提交号）、files（被冻结文件路径 → blob SHA 逐个钉死）、mode（live/unmonitored）。
- **一个「轮次」的定义**（沿用现有规矩）：1 轮 = 1 次落库提交 + 1 份完整审查结论落档；起草↔审查满 3 轮无共识触发熔断（次序见 AGENTS.md 熔断条）。
- **校验方式**：gatekeeper.py 新增 `freeze` 子命令，已并入服务器每小时 :17 的 cron（与 reconcile/redlist/boardcheck 同行）。live 条目每轮校验两件事：①冻结 ref 仍指向登记的 commit（被移动/删除 → `ALERT FREEZE_REF_MOVED`）；②被冻结文件在 HEAD 的 blob SHA 与登记值一致（被改/被删且无解锁记录 → `ALERT FREEZE_VIOLATION` 写入 `~/gatekeeper/gatekeeper-alerts.log`）。

## 2. 解锁流程

- 解锁前必须先落一条解锁记录：服务器 `~/gatekeeper/freeze-unlocks.json`，字段 {repo, path, date, evidence（新证据文件路径）, approver}。Muse 在解锁获批后用 scp 同步（与红榜同一通道），记录在位后改动才不报警（日志记 `FREEZE_CHANGE_UNLOCKED`）。
- **批准权限**：技术/参数类解锁 = 团队内定（项目经理 + 对抗审查共识，记录里写明）；涉及花钱、底线/红线、方向三类的解锁 = 只能用户批准。
- 无解锁记录先行改动 = 违规，gatekeeper 报警留痕，不许事后补记录洗白（补记录只对补记之后的新改动生效，历史报警不撤销）。

## 3. 第一批冻结（已落地）

- **美股短线 v1.3 定稿基线**（私有库 stock-sim）：
  - ref：`refs/heads/frozen/stock-short-v1.3-final` → commit `2d7136129e2b9f893163b45934a0a5f136f48c36`（读回核验与 main HEAD 一致）。
  - 被冻结文件：`stock-task-18-plan-v1.3-final-gemini.md`，blob SHA `d45f35636dac83cb8a2de2b2f944b43dafdaa6e2`。
  - 口径说明：原始定稿提交为 `879f39da`（blob `f8106439…`）；其后唯一改动是用户本人 2026-12-04 拍板的 C1 目标数回写（基准 18 percent / 冲刺 +40 percent），故冻结对象为含 C1 裁决的当前版，这才是现行基线。
  - **两个如实记录的卡点**：①GitHub 官方连接器（MCP）没有建标签的工具（只有 get_tag/list_tags 读取），故 stock-sim 用的是同等钉住 commit 的分支 ref，不是 tag；日后若有带 git-refs 写权限的 stock-sim 通道（如该库专用 PAT），应补建真标签 `frozen-stock-short-v1.3-final` 并把注册表 ref_type 改为 tag。②stock-sim 是私有库，守门服务器无读取凭证，服务器侧无法 live 校验，注册表标 mode=unmonitored，每小时日志明记 `FREEZE_UNMONITORED`（不静默跳过）；该条目的 blob 比对目前只能在 Muse 侧经连接器人工/半自动核验。

## 4. 测试验证（ai-team 公开库，真实标签全流程，已清理）

- 建测试文件 `freeze-lock-test.md`（commit `4405faf2`，blob `256d9fe5…`）→ 经 PAT 通道建真注释标签 `frozen-test-20261204`（tag 对象 `0d9f943c`）→ 注册 live 条目。
- 基线跑：`FREEZE OK entries=2 live_checked=1 unmonitored=1 violations=0`。
- 无解锁改动测试文件（blob 变为 `fec9e063…`）→ 重跑触发报警，原文落 `gatekeeper-alerts.log`：
  `2026-12-04T13:57:45Z ALERT FREEZE_VIOLATION repo=syf963-sketch/ai-team ref=refs/tags/frozen-test-20261204 file=freeze-lock-test.md change=modified frozen_sha=256d9fe5a190 current_sha=fec9e0638247 unlock_record=none`
- 补解锁记录后重跑：violations=0，日志记 `FREEZE_CHANGE_UNLOCKED`——解锁路径验通。
- 插曲（如实记）：首次改动后立即重跑曾报 violations=0，原因是 GitHub 无凭证 API 响应滞后一个提交（服务器看到 HEAD `490a350d`，实际 HEAD 已是 `eb73839b`）；约 20 秒后重跑即正确报警。小时级 cron 语义下此滞后无影响，但说明 freeze 报警不是实时拦截，是小时级事后核查。
- 清理：测试文件已删（commit `99ed1ac2`）、测试标签已删（listtags 读回为空）、注册表测试条目已移除、解锁文件已重置为空 `[]`；最终跑 `FREEZE OK entries=1 live_checked=0 unmonitored=1 violations=0`。ai-team 历史里留有 4 个测试提交（建/改/删文件），无 force-push 通道可抹除，如实保留。
- gatekeeper.py 旧版备份在服务器 `~/gatekeeper/gatekeeper.py.bak-freeze-20261204`。

## 5. 改动清单

- 服务器 `~/gatekeeper/gatekeeper.py`：新增 `freeze` 子命令（+约 110 行）与文档头第 5 项说明；crontab :17 行尾追加 `gatekeeper.py freeze`。
- 服务器新增 `~/gatekeeper/frozen.json`（当前 1 条：stock-sim v1.3）、`~/gatekeeper/freeze-unlocks.json`（空）。
- AGENTS.md 外审修订节追加「[FROZEN] 物理锁」一条（2026-12-04）。
- 未动：任何已定稿方案正文、股票执行/Stage 0、补账 4 份文件、GPU（未启动）。
