# 第五轮修复 · 第二轮：问题④（P1）清黑盒核查记录

- 日期：2026-12-04（温哥华）
- 范围：Gemini 第五轮评估问题④的核查部分（U2/U5/U8/D2/D4）
- 口径：只核查＋顺手小修；查不清的如实标未核实，不猜。

## D2 哨兵 free_up=False 与「免费层在岗」冲突 —— 已核实，口径已修

**根因：错在哨兵侧的聚合口径，不在免费层。**

- 网页通道（豆包/DeepSeek/千问/Kimi）的状态只来自浏览器执行层回写的 `failover-state/channel-health.json`；该文件在生产环境**不存在**，且无任何在跑机制调用 `set-health` 回写它。
- 证据（state.json，2026-12-05T06:52Z）：doubao/deepseek/kimi 均为 unknown（原因为「无执行层健康记录，需浏览器执行层探活」）；qianwen 为 down（注册表硬编码 known_down「登录已掉，卡 Google 验证，待用户恢复（2026-12-04）」）。failover.log 历轮 tick 均为 free_up=[]。
- 旧口径：`free_layer_recovered = 任一免费通道 status==up`，unknown 被与 down 混同，tick 输出「免费层仍全故障」——数据只支持「三家未核实＋一家已知掉线」，不支持「全故障」。而派单逻辑 pick_channel 本就把 unknown 网页通道作「先探活候选」，并未真跳过免费层；「在岗」叙述另有真实使用证据（DeepSeek 秘书与对抗审查 2026-12-04 晚实际产出）。冲突源头是哨兵呈报失真。
- **修复（2026-12-05）**：`failover-state-machine.py` 新增 `free_layer_verdict` 三态判定（up / down=四家全已确认故障 / unverified），tick 与 probe 的日志、state（新增 `free_layer_verdict` 字段）与输出如实区分三态；`free_layer_recovered` 布尔语义不变（有 up 才算恢复，保守口径，哨兵翻转报警不受影响）。备份 `failover-state-machine.py.bak-d2fix-20261205`；内置自测全部 PASS；真实 tick 输出已变为「免费层未核实（unknown=['doubao', 'deepseek', 'kimi']，down=['qianwen']）」。
- **未清两点**：① qianwen 的 known_down 与「千问登录已恢复并完成复签」的记录冲突，但不凭叙述清除——须待 U8 浏览器实测后用 `set-health` 回写覆盖（健康文件优先级高于 known_down，代码已支持）；② channel-health.json 的常态回写未接线（保活检查未调用 set-health），属执行层接线，待 U8 核查链路定版后补。

## U2 WorkBuddy「AI团队执行层」项目现状 —— 未核实（待浏览器核查）

本轮执行环境无实时浏览器权限，未查。核查条件（交主代理）：云浏览器打开 https://www.workbuddy.cn/app ，项目 p_6a273825bc6d4256b7c3d944445f2239，逐项看：项目在不在、项目指令是否为执行层口径、5 张执行卡是否仍在「已完成」列。

## U5 Healthchecks.io 外部侧最新 ping —— 未核实（待浏览器核查）

核查条件：登录账号 syf963＠gmail.com 的 Healthchecks 控制台，看 check d235d69c-1c03-4ecf-9e66-48c7e83e67b3 的最近一次 ping 时间与状态。注意：不得直接打开 ping URL 本身——那会伪造一次 ping，污染核查。

## U8 免费层四家当前登录态 —— 未核实（待浏览器核查）

核查条件：豆包/DeepSeek/千问/Kimi 逐家只验登录在不在，不发测试消息；DeepSeek 走云浏览器 Environment 2。核查结果应经 `failover-state-machine.py set-health` 回写 channel-health.json——此步同时补上 D2 的健康文件缺口，哨兵三态随之落到实测状态。

## D4 企划部表员工窗模型字段「Doubao」—— 未核实（待浏览器核查）

核查条件：WorkBuddy 网页版设置页实查「新任务默认模型」当前值（部署口径为 DeepSeek-V4.1-Flash 0.11× 档）；实查值与表字段不符时由主代理改表对齐事实。本轮未动表。
