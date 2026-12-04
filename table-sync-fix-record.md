# 项目审查表同步机制系统性修复记录（2026-12-04）

## Gate 0

- 核心出处：本记录为一手修复记录——故障事实来自 2026-12-04 14:19 用户发现与主代理核实（试点日志 #23），修复与验证均为本机实测（hook 日志、ack 文件、审查表读回）。
- 关键数字勾稽核验人：修复工人（脚本 dry run 推导结果、真实轮询 wake/ack 时间戳、回放验证前后审查表读回，三处互证）。

## 故障

2026-12-04 14:19，用户发现项目审查表（space `xin-kuang-jia-liu-cheng-biao`）蓝条还在、数字却是旧的，三处与现实脱节：

1. 定稿窗停在 88%/「进行中」，实际定稿 14:01 已完成、处理版 final2 已推库（c4d4b701）；
2. 最后终审窗停在 0%/「空闲」（时间戳 08:54），实际终审 14:13 已送 Antigravity 在跑；
3. 测试运行第 4 条备注仍写「第2类余项待拍板」，实际 D1–D4 已全部拍板（c667edaf）。

主代理当场手工改对三处；用户明确要求系统性修复、不许再靠人动嘴发现。

## 根因

旧 `pilot-table-autosync` 只盯目标文件夹里 `workbuddy-migration-*` 文件落盘做指纹触发，再唤醒同步工人对账。但链上三类关键事件不全是它盯的文件事件——定稿完成是浏览器任务回执、终审送出是主代理的派单动作、用户裁决虽有文件但语义（哪一窗该变）无从由文件名推导——没有触发源或推导依据，相关窗口就冻结。心跳只保页面活着，不保语义新鲜。

## 新机制

### 1. 事件标记（第一证据源）

目录：`~/workspace/goals/ai-work-framework-from-douyin-video/hidden_files/active-work/`

命名：`evt-<stage>-<event>.json`，event ∈ {start, done}。字段：

```json
{"stage": "finalize", "event": "done", "ts": "2026-12-04T14:02:43-07:00", "evidence": "证据指针（提交号/文件名/任务标识）", "source": "写入方"}
```

链序 stage 名：pm 起草 → first 一审 → reviewer 对抗审查 → eval 第三方评估 → decisions 用户裁决 → finalize 定稿 → final 最后终审；裁判启用时用 judge。

### 2. 双证据合并指纹

`~/hooks/scripts/pilot-table-autosync.sh`（60 秒轮询）对 files/ 的 `workbuddy-migration-*` 文件与 active-work/ 的 `evt-*.json` 标记做合并指纹（文件名|大小|mtime 的 sha256），任一变化即 wake 同步工人，载荷含脚本确定性推导的 stage_states、current_step、chain_active，工人不再靠猜。

### 3. 阶段状态推导（轮次感知，覆盖全部岗位窗）

每阶段取 ts 最新的一枚标记为最新事件：后续阶段存在比本阶段最新标记更新的标记 → done；否则最新事件为 done → done、为 start → active；无标记 → pending。环节重入（如终审打回后定稿修订）只需重写该阶段 start 标记刷新 ts，即自动回到 active。judge 无标记＝idle（未启用，正常）；secretary 在链上有 active 阶段时为 coordinating、否则 idle；scribe 与 worker 不在链序内、不推导完成态。current_step＝最新标记 ts 所在的阶段。

### 4. 同步确认（ack）

同步工人对账并 getboard 读回核验通过后，必须写 `active-work/table-sync-ack.json`（含其已同步到的指纹）。无 ack ＝ 没同步。

### 5. 自愈与升级

证据指纹变化后 10 分钟内未收到相符 ack（＝表可能落后于证据），脚本自动以 self_heal=true 重新 wake 工人重同步，自愈事件记入 `active-work/self-heal-log.jsonl`，工人负责把自愈记录转记进试点日志文末「表同步自愈记录」节。同一指纹自愈 3 次仍未获 ack，才 wake `pilot-table-sync-escalation` 升级提醒主对话。不许只报警不修。

### 6. 派单纪律（防复发，全队执行）

今后任何岗位的派单、回收（产出/回执到手）、用户裁决，派单工人与主代理必须在动作当场写对应事件标记（重入须刷新 start 标记 ts），不许事后补记、不许只落文件不写标记。此纪律同时写在 autosync 脚本头部注释与 hook 定义 prompt 里。

## 本次落地

- 回填当前链 9 枚标记：pm/first/reviewer/eval/decisions/finalize 各 done、final start（14:13 送审）；其后链推进再补 final done（终审打回，ef4e0b0d）与 finalize 二轮 start（打回修订重入）。
- hook 定义 `pilot-table-autosync` 的 prompt 已更新：stage_states 为第一依据、decisions 的表内落点、ack 必写、自愈转记、升级口径。
- 部署中顺带修掉脚本一处真 bug：无变化轮次里 grep 无匹配返回 1、被 pipefail＋set -e 静默杀死（Case 2 路径），已给两条管道补 `|| true` 并复测通过。旧脚本备份在 `~/hooks/archive/pilot-table-autosync.sh.bak-20261204`。

## 验证

1. 干跑推导：stage_states = {pm/first/reviewer/eval/decisions/finalize: done, final: active, judge: idle, secretary: coordinating}，与当时现实一致；补二轮标记后推导自动变为 finalize: active、final: done、current_step=finalize，与打回重入现实一致。
2. 有机同步：回填标记触发真实 wake，同步工人 14:27:49 写 ack（指纹 8af6e335…），读回审查表——定稿进行中（修订）、终审 100%（打回）、测试运行 #4 步骤=定稿，全部与现实一致，且未回滚主代理先前手工修正的语义。
3. 回放自愈：人为把最后终审窗改回 0%/「空闲」（复刻卡点 2），并使 ack 失效、回拨证据变更时间 900 秒 → 14:29:58 轮询自动触发自愈（self-heal-log 已记）→ 同步工人 14:30:36 将终审窗修复为 100%（状态文字含 ef4e0b0d）、在试点日志留下自愈记录、写回新 ack。验证完表处于正确状态，无需人工恢复。
