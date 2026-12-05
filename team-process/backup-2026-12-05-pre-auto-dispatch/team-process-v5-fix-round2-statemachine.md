# 第五轮修复第二批：最小管道状态机落地记录

- 日期：2026-12-04（温哥华）／2026-12-05（服务器时间 +0800）
- 对应：Gemini 第五轮评估问题①（P0）——核心流程层无状态机，人工充当人肉状态机
- 执行口径：用户令「该打的补丁继续打」；原定 Grok 2号指挥同账户 Cursor 路线卡在 API 密钥（用户没有），本单改由 Muse 侧工人直接建，用户已知悉改派

## 产物

- 服务器脚本：腾讯云 <server-ip-redacted> `~/pipeline-orchestrator/pipeline-orchestrator.py`（纯代码，无 AI 参与运行）
- 状态目录：服务器本地 `~/pipeline-orchestrator/state/`（每项目一个 JSON 状态文件＋`pipeline.log` 逐行 JSON 日志，推进与拒绝都落日志）

## 规则（写死）

- 五状态顺序：IDEA → DRAFT → REVIEW → FINAL → PACKAGED，只能推进到紧邻下一状态；跳步、回退、重复推进、重复建项一律拒绝并落日志
- 每步必需产物，缺产物拒绝并写明缺什么：
  - 进 DRAFT：方案文件存在，且含 Gate 0 两栏标记（核心出处清单／核验人）
  - 进 REVIEW：审查记录文件存在
  - 进 FINAL：终审结论文件存在
  - 进 PACKAGED：文件包清单存在，且清单内含提交号（commit hash）

## 验收证据（服务器实测，2026-12-05T14:54 +0800）

1. **正向走通**：虚拟项目 demo-walk 五步全过——IDEA→DRAFT→REVIEW→FINAL→PACKAGED，status 显示五段历史时间戳与产物路径齐全，pipeline.log 落 5 条 advance 记录
2. **跳步被拒**：demo-skip 在 DRAFT 直接推 FINAL → 拒绝（退出码 2），原因「顺序写死：当前 DRAFT，下一步只能是 REVIEW」，pipeline.log 落 advance_rejected 一条
3. **缺产物被拒**（附加项）：demo-skip 推 REVIEW 不带审查记录 → 拒绝（退出码 2），原因写明缺审查记录文件，日志落 advance_rejected 一条；项目状态停在 DRAFT 未被污染

## 备注

- 本状态机只管项目审核流程主链路流转，与故障切换用的 failover-state-machine.py 是两个东西，不混用
- demo-walk / demo-skip 为验收用虚拟项目，留在服务器状态目录作证据
