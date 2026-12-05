# 对话登记表

## 规矩

每个 AI 按工作线保留一个标好名的常驻对话，同类活一直复用它（带记忆、免重复交代）；全新的活（视频、音频等）另开新对话，不与旧线混。

维度说明（用户 2026-12-02 澄清）：常驻线按「AI × 领域」分。本表现在登记的全部是 ComfyUI 图像领域的线——各 AI 已熟悉这套软件与口径，未来 ComfyUI 活直接复用这套记忆。将来开音频、视频等新领域时，每个 AI 在该领域从零另开新线，单独积累该领域的标准与总结，与 ComfyUI 线互不重叠、互不串味。

## 运维注记

单个对话太长会变慢变贵、易串味，到阈值时开 successor 对话并在旧对话留一页交接摘要，结论性材料始终落文件+仓库，对话不是唯一记忆。

**PM 窗口 120KB 硬阈值（2026-12-05 定，Audit #6 提分项第 2 件配套）：** 项目经理窗口（及任何承载方案全文往返的常驻窗口）累计材料（上传文件＋粘贴正文＋生成全文回读）超过 120KB，强制开接续新窗：旧窗留一页交接摘要后停用，新窗以落库文件为底稿继续，不许把多版全文继续堆在同一窗口。起因：选股方案旧 PM 窗口塞入 v1–v6 六版全文后触发 Gemini 1211 错误、指令发不出去，换接续新窗后一次通过（v7 即在接续窗生成）。判定口径：以经手文件字节数累计估算，宁早勿晚。

## 登记

### DeepSeek

- 标准线（评分标准）：https://chat.deepseek.com/a/chat/s/d3e1a5c5-8b93-42fe-b036-0ebc82cda4b5
- 拟案线（调整评估环拟案）：https://chat.deepseek.com/a/chat/s/7af086a2-3594-446e-aaa2-d94292f616b8
- 初选线：历史上是逐批一次性对话（NoobAI https://chat.deepseek.com/a/chat/s/8da49638-10ae-4a2a-993a-a076e24e991b、av2 https://chat.deepseek.com/a/chat/s/7a5db75a-64f4-415b-9a6c-1ebe09da6817、Klein https://chat.deepseek.com/a/chat/s/24a31573-2d2e-420e-9550-e8b270c8503c）；自 Qwen 初选起改为常驻——常驻初选线：https://chat.deepseek.com/a/chat/s/67a4bbfe-4e7b-4a68-9b5a-3df6bcb2941b（Qwen 第一轮初选在此线完成，此后每批初选都回此对话）。

### Gemini

- 终审线：历史上逐批一次性（av2 终审 https://gemini.google.com/app/4f47e2dbd8579450、Qwen 前最近一次 av2s2 终审 https://gemini.google.com/app/741f75a57e681497）；自 Qwen 终审起改为常驻——常驻终审线：https://gemini.google.com/app/acff33a8fd37942d（Qwen 第一轮终审在此线完成，此后每批终审都回此对话）。评分口径已在此线锁定：风格分对齐图1（暖色厚涂国风、同系列感），现任主线 Animagine 最佳组女 79 / 男 83，换主线门槛为人脸与风格中位数高出现任最佳约 10 分（约 88–90）。
- 审核线（调整环/复查）：复查裁决 https://gemini.google.com/app/d39bbb81237b2dcf、Klein 环审核 https://gemini.google.com/app/db090a209d8fd054，暂逐次登记，后续复用最近一条。

### Doubao

- 收集线：原始 https://www.doubao.com/chat/38457944536047362；复查用了 https://www.doubao.com/chat/38457108583081218、https://www.doubao.com/chat/38457144230931970；后续复用最近一条收集对话。
- 初选盲测线（审图初选盲测，ComfyUI 图像领域）：https://www.doubao.com/chat/38458307525401602（对话名「图片初选」，账号 yanfei shao；2026-12-03 审图初选三模型盲测豆包场在此完成）

### Grok

- 额度冻结至 12 月 6 日，暂无常驻线，解冻后按线开。

## 视频领域

### Doubao

- 收集线（视频）：https://www.doubao.com/chat/38458176040063746

### DeepSeek

- 拟案线（视频）：https://chat.deepseek.com/a/chat/s/503b32d2-45b8-48d5-a6f5-24588453fae4

### Gemini

- 审核线（视频）：https://gemini.google.com/app/b1030c23bf1ac316

## 炒股领域（2026-12-03 新开，美股短线，全程虚拟交易）

### Gemini

- 项目经理线（炒股）：https://gemini.google.com/app/66b923610d258e07 —— 按项目经理 bot 制专开，只负责美股短期炒股（虚拟/模拟交易）这一个项目：拆任务、写规划、中审。已产出《短期炒股方案 v1（全程虚拟交易修订版）》，落档 stock-task-01-plan-v1-gemini.md。后续该项目的背景、标准、裁决都回此窗口，不与其他领域串味。**【2026-12-05 停用】此窗因累积 v1–v6 全文过长，反复报「无法生成内容（1211）」，已停用、不再派活；由下方接续窗接任。**
- 项目经理接续窗（选股方案）：https://gemini.google.com/app/fafcfce70b321e8b —— 2026-12-05 新开，接任上窗任《美股AI短线选股方案》项目经理窗（Gemini 4 Neon + thinking High）：旧窗停用后在此窗以 v6 全文附件为底稿生成 v7，v7 已落库 stock-sim（提交 5f50e989）并经 Grok 2号终审通过（97 分）。此后选股方案的修订与后续版本回此窗。
- 项目经理线（A股中长线）：https://gemini.google.com/app/2a8ab43891bbfde1 —— 只负责 A股中长线模拟（虚拟本金约 30 万元人民币、富途沪深模拟盘）这一个项目：出方案、中审。开场包 stock-task-11-a-share-midlong-project-brief.md（含开场白全文）；方案 v1 已出，落档 stock-task-11-a-share-plan-v1-gemini.md，待用户初审。
- 项目经理线（美股中长线）：https://gemini.google.com/app/0e5ed090ae902f88 —— 只负责美股中长线模拟（虚拟本金 100,000 美元、与短线同盘分账）这一个项目：出方案、中审。开场包 stock-task-12-us-midlong-project-brief.md（含开场白全文）；方案 v1 已出，落档 stock-task-12-us-midlong-plan-v1-gemini.md，待用户初审。

## 团队流程领域（2026-12-03 新开，项目审核流程）

### Gemini

- 争议项审查线（团队流程 v2）：https://gemini.google.com/app/a412d528eb0a7506 —— 只负责团队流程 v2 外审争议项的三方表态（第三方外审／Muse／Gemini 三方对齐用），不碰其他领域。模型口径：Gemini 4 Neon + thinking High，账号 <email-redacted>。已产出五项争议表态，落档 team-process-v2-gemini-opinion.md；后续团队流程争议项复用此对话。
- 项目经理线（WorkBuddy 搬迁可行性讨论）：https://gemini.google.com/app/a79a60deb89efe26 —— 本项目专属窗口，本项目起草岗：只负责「项目审核流程搬迁 WorkBuddy 可行性讨论」这一个项目（拆任务、写规划、起草），不碰其他领域。模型口径：Gemini 4 Neon + thinking High。已产出方案初稿 v0.2（《项目审核流程搬迁 WorkBuddy 可行性讨论方案初稿（v0.2）》，2026-12-04）。
- 第五轮评估线（系统现状独立评估）：https://gemini.google.com/app/bf027f980552e5b4 —— 2026-12-04 新开，对《当前完整系统现状包 v5（证据版）》做独立评估打分（Gemini 4 Neon + thinking High），总分 55/100，报告全文落档 team-process-v5-gemini-evaluation-report.md（ai-team 库 team-process/，提交 457d4a6b）。

### Antigravity

- 网页版裁判/终审通道（2026-12-04 接通）：https://antigravity.google.com/remote —— 方案类最后终审与裁判走此通道，Muse 经用户已登录的设备 Chrome 自动驱动（开对话、选 Claude Sonnet 5.5＋思考「高」、送包、取回结果），用户不再手动递包；冒烟测试对话标题「裁判通道测试通过」（2026-12-04 实测通过）。
- 定稿线（Sonnet 5.5）与终审线（Opus 5.5）（2026-12-04 用户拍板新设）：Antigravity 网页版内两个独立常驻对话——定稿线选 Claude Sonnet 5.5 任定稿岗（对抗审查与辩论之后裁决取舍、钉定稿版），终审线选 Claude Opus 5.5 任方案类最后终审（裁判维持 Sonnet 5.5，走上方裁判/终审通道）；待首个方案任务开启时建窗并回填链接。

### DeepSeek

- 对抗审查线：https://chat.deepseek.com/a/chat/s/a404887c-3328-4155-9fec-41a6336bda02 —— 标题「对抗审查方案异议」，团队流程领域对抗审查岗常驻对话，只负责项目审核流程领域方案的对抗审查，不碰其他领域。首活=WorkBuddy 搬迁方案 v0.4 对抗审查（结论：需辩论，19 条异议），意见全文落档 workbuddy-migration-feasibility-adversarial-review-deepseek.md（ai-team 库提交 d149b375）；后续团队流程领域对抗审查复用此对话。
  - 同线云端对话（云浏览器）：https://chat.deepseek.com/a/chat/s/af729214-a5fd-4a07-9f24-79cc9b2cdbda —— 标题「搬迁方案对抗审查打回」，同一对抗审查线的云浏览器对话；同题复跑=WorkBuddy 搬迁方案 v0.4 对抗审查（结论：打回（需修订后再审），异议 10 条），意见全文落档 workbuddy-migration-feasibility-adversarial-review-deepseek-cloud.md。
- DeepSeek 文书秘书线（团队流程域，2026-12-04 新开）：https://chat.deepseek.com/a/chat/s/e679d5ce-c50b-4eb4-bb9b-7449790bf751 ——已交「压缩法」固定规矩并确认复述无误（不可压缩五项：硬数字/裁决与结论原话/异议与风险原文/出处指针/待拍板事项）。
- Grok 2 号工程派单线（2026-12-04 新开）：https://grok.com/c/4f71b9c2-2e5e-4f58-ae33-c8148c8c0a84 ——状态机派单首轮因 Cursor 同账户确认未过而停工待裁。

### Doubao

- 沙盘试跑线（团队流程域，2026-12-05 新设）：常驻对话待开（链接暂缺，开窗后回填）—— 沙盘试跑岗（豆包占岗）常驻对话，只负责项目审核流程领域的沙盘试跑：终审前以未参与者身份拿落库稿冷启动照干试跑，只报能/不能照干＋卡点与数字损伤清单，不碰其他领域。岗位定案见 AGENTS.md「终审与裁判定版（2026-12-05）」条。注：2026-12-05 三家沙盘试跑对比中的豆包场（https://www.doubao.com/chat/38458548449540866 ）为逐次对话、不算常驻线。
