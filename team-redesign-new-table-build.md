# 新框架流程表 · 构建记录（2026-12-03）

## 成品
- 名称：「新框架流程表」
- Slug：`xin-kuang-jia-liu-cheng-biao`
- 类型：全栈 Web artifact（独立新建；旧表 `ai-tuan-dui-liu-cheng-biao` 未动、未引用其数据）
- 顶部总状态：新框架搭建中；页面约 5 秒自动刷新并显示数据更新时间；手机端竖排可读。

## 结构（三岗 + 两区）
1. **项目经理槽（活槽位）**：默认 Gemini（Google AI Pro 订阅，网页版 Gemini 4 Neon + thinking High）；职责=拆任务、写规划、中审。可点选换人：候选 Grok / DeepSeek / Doubao 或填其他人选，点选即持久化，表上同时显示当前人选与候选列表。每岗含职责、当前任务、状态文字、0–100% 实时进度条。
2. **员工槽**：WorkBuddy 本体固定不换（网页版 https://www.workbuddy.cn/app，账号「恕」）；内部模型可点选切换：Doubao（默认）/ DeepSeek / 便宜中国 API（待定），点选持久化。
3. **董秘槽**：Muse，标注「固定岗位 · 不换人」，无切换控件；职责=派活、盯进度、一审、向用户汇报，不干其他活。
4. **测试运行区**：端到端测试记录，含步骤轨（派活→规划→执行→一审→中审）与结果。初始一条：WorkBuddy 网页版接入测试（2026-12-03 09:14 Vancouver 发测试消息，35 秒收到回复，通过；会话 conversation/2128523248659726336）。
5. **待定事项区**：初始两条——①便宜的中国 API 待选（装进 WorkBuddy 用）；②本地文件桥待补（网页版 WorkBuddy 碰不到 PC 本地文件，后续本地桥补位）。可勾选完成。

初始状态：三岗均空闲、进度 0、无当前任务。

## 已发布动作（list_actions 实查，2026-12-03）
- `getBoard` 读全表状态；`seedInitial` 仅空表时写初始数据（不覆盖后续更新）
- `updateRole` 更新任一岗状态/进度/当前任务；`setOverallStatus` 改顶部总状态
- `setSlotOccupant` 项目经理槽换人（仅 pm 槽，持久化）；`setSlotModel` 员工槽换内部模型（持久化）
- `addTestRun` / `updateTestRun` 测试记录新增与更新；`addPendingItem` / `setPendingItemDone` 待定事项新增与完成标记

## 验证结果（构建方审计 + 沙盒实测，2026-12-03 16:24 UTC）
- 审计 verdict=pass，无 fix_before_attesting、无安全发现；手机端零横向溢出、无控制台错误。
- 沙盒实测：seedInitial + getBoard 核对初始数据与设计逐项一致；setSlotOccupant（Gemini→Grok→Gemini）、setSlotModel（Doubao→DeepSeek→Doubao）均成功并恢复初始选择；页面控件探针：点 PM 槽 Grok 芯片标题实时变「Grok 项目经理」，员工槽 DeepSeek 模型芯片生效，Muse 岗位编辑表单（状态/进度 40/任务）保存后进度条渲染正确，新增测试记录出现在列表，待定事项勾选后显示「已完成」。探针写入只落审计沙盒副本，正式库仅由 seedInitial 写入初始行。
- 本人自查：artifact.list_actions 已确认上述 10 个动作全部发布。

## 追加（2026-12-03 09:26 Vancouver）：董秘窗常驻说明
- 董秘（secretary）岗位新增持久字段 notes，含两小节：「巡检规矩」（仅任务在跑时每 10 分钟查 WorkBuddy：读 GitHub 同步进度＋看窗口产出，合格放行、不合格打回返工；无任务不巡检不空转）与「每日固定动作」（①自动化活先用 WorkBuddy 内 DeepSeek 每日免费自动化约 1–2 小时，用完再换；②每日签到/领积分由 Muse 自动办）。
- 验证：构建审计 pass；本人调 getBoard 读回线上数据——secretary.notes 与要求逐字一致，pm/worker 两岗 notes 为空、其余数据不变。
