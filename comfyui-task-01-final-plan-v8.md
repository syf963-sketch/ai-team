# ComfyUI 任务 01 — 新执行方案 v8（Gate 1 v7 KILL 后第七次重启）

* 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」

* 日期：2026-12-02（温哥华 2026-12-01 晚）；本文件在 Gate 1 v7 重审 KILL 后整体重做生成

* 状态：**v8 + Gate 1 后四项小修补（2026-12-02，见 §12.3）。Gate 1 第八次重审 PASS（14/14 通过，`comfyui-task-01-gate1-review-v8.md`），放行去 Gate 2。未租卡、未下载、未出图。今天只做文字方案。**

* 旧方案：`comfyui-task-01-final-plan.md`（v1，KILL 作废）；`comfyui-task-01-final-plan-v2.md`（v2，KILL 作废）；`comfyui-task-01-final-plan-v3.md`（v3，KILL 作废）；`comfyui-task-01-final-plan-v4.md`（v4，KILL 作废）；`comfyui-task-01-final-plan-v5.md`（v5，KILL 作废）；`comfyui-task-01-final-plan-v6.md`（v6，KILL 作废）；`comfyui-task-01-final-plan-v7.md`（v7，KILL 作废）。**七个旧文件都不改、不覆盖，只作对照。** 冲突时一律以 v8 为准。

* **Gemini 模型铁律（用户 2026-12-02 13:30 CST）：** 凡是 Gemini 网页版（Google AI Pro 订阅池）做的规划 / Gate 2 终审，必须手动选 **Gemini 4 Neon**（带 “New” 标志的最新模型），思考 High，绝不用 Auto、绝不用 Hydrogen。每次开新对话前先确认选择器上是 Neon。

* 用户仍欠的两样东西（本方案不编造，等用户给）：(1) 第一张新图的场景 / 动作 / 表情文字（测试一律先用图 4 宫殿大厅并排站立当占位场景）；(2) 第二张女参考图（真正换女测试用；目前没有，换女测试先用图 2 女的不同姿势当代理，只测流程，不冒充新女角色已定）。

## 0. 用户授权与 v7 改动日志（最高优先级）

### 0.1 用户授权原话

**用户 2026-12-02 15:21 CST 补完整授权，原话：“未达 80 就换栈或停，不降线。”**

本条授权为本方案最高优先级事实（已在 Gate 1 v5 评审主张 13 中获审稿人通过，v6 主张 13 继续通过）：

1. **脸 80 / 画风 90 是唯一目标值，阶段 1 先测。** 测完之前，任何路线均不得宣称“能到 80”或“到不了 80”。

2. **未达 80 的决策边界写死，不留模糊空间：实测脸 <80，团队必须换栈或停。** 具体走 §1.6 换栈规则：阶段 1 全部技术栈都未达 80 时，先试阶段 2 的 LoRA+FaceID 叠加栈；再不行就停。**绝不降线**——无保底分数，无分档降线，**全文已删除所有低于终线的继续或交付关口**（低于终线的分数仅保留作打分锚点描述）。

3. **改终线的只有用户一个人，团队无权自己改。** 依据核查结论（`comfyui-task-01-face80-evidence.md`：无公开可复现依据证明“动漫厚涂 + 双人同框 + FaceID/InstantID/PuLID + SDXL/Illustrious”完整场景下脸能稳定 ≥80%）用户已知情，本方案以此为前提设计测量实验。

### 0.2 Gate 3.4 书面决定（用户亲口定，2026-12-02 01:35 Vancouver）

**用户原话（逐字引用）：“Gate 3.4 不作废，本地另搭独立 Python 3.12。”**

这是 v7 的首要条件，也是 Gate 1 v6 重审反对 1 要求的“针对 Gate 3.4 这一事项的明确书面变更/确认”——本节即为该书面记录：

1. **Gate 3.4 不作废，不废止（NOT SUPERSEDED）。** v6 §0.2 / §1.3 宣布的“Gate 3.4 已废止（SUPERSEDED）、改走 py313”**全部作废**，v7 不再提废止、不再走 py313。

2. **本地另搭独立 Python 3.12 虚拟环境，绕过秋叶启动器。** 秋叶整合包（ComfyUI-aki v3.2）**原封不动**：只作模型 / 节点来源，不直接用它跑；禁止修改、降级或替换秋叶包内 `python_embeded`，禁止在秋叶包目录内写任何文件。

3. **本节即书面依据。** v7 送审时，审稿人应以本节为准，不再以“概括性技术授权”论处 Gate 3.4。执行细节见 §1.3。

4. **执行时序（云端先行）：** 新电脑未到货前，全部工作在云端进行——租云端 5070 Ti、云端 GPU 计算；本地电脑只用浏览器连云端 ComfyUI 页面，本地不装、不下载任何东西。本地独立 py312 环境的搭建与 L-1～L-9 复核，只在新电脑到货、云端跑通并验证之后执行。Python 3.12 是 Python 运行环境的版本号，不是底模；底模仍是 Animagine XL 4.0 Opt（另有 Pony/WAI/NoobAI 平行臂）。

### 0.3 v8 改动日志（相对 v7，逐项对应 Gate 1 v7 重审 §4 + §5）

v8 的工作主要是“把全文搬进 §12.1 + 修四件硬错”，不是推倒重来（v7 重审 §5.3 第 2 条：v7 通过数少不等于比 v6 差，真正新抓到的硬错只有四件）。

| # | 改动内容（相对 v7） | 对应评审项 |
| ----- | ----- | ----- |
| 1 | **起草前先做两件核实（新增 §0.4）：** (a) N1–N11 完整 40 位哈希全部查出写死（GitHub API / commit .patch / git fetch 查到，含 sd-scripts 子模块 commit）；N10 不是 git commit，改以 HF LFS SHA256 + 文件大小锁定；(b) 1216×832 已核实为 Animagine 官方 README §5 推荐横版尺寸之一（附来源），“原生尺寸”表述已纠正 | v7 §5.3 第 3 条；主张 1、7 |
| 2 | **把全文搬进 §12.1（本轮主工作）：** 可执行伪代码全文（§1.6 完整版）、模型包 URL 直接给出（§1.4 的 antelopev2/buffalo_l GitHub release v0.7 链接 + 大小）、D3 定义、L-1～L-9 表、本地 py312 部署命令（含 Torch 跨端对齐、秋叶包快照执行方案）、Stage 2 训练量化标准（脸维 ≥75、单 LoRA ≥15 张、人工四条标准）。Gate 1 只审 §12.1 + §12.2，全文有、送审包没有 = 扣分，本轮不再留这种缺口 | 主张 5、6、7、8、10、14；R1–R5 |
| 3 | **修硬错 (a)：676 张与“另预留 15% 重跑”自相矛盾。** 统一口径：Stage 1 上限 676 张，15% 重跑与蒙版迭代 2 轮配额已含在 676 张之内（从双人正式组 120 张中出，不另加）；超出 676 张即停机报用户；全任务上限 676 + 40（Stage 2，若触发）= 716 张 | 主张 3；R6 |
| 4 | **修硬错 (b)：蒙版外扩 +15%/+10% 的分母全文定义清楚。** 头顶外扩 = 脸框高度 × 15%；脚底外扩 = 踝关节至头顶可见高度 × 10%；左右外扩 = max(肩宽, 髋宽) × 15% | 主张 5；R4 |
| 5 | **修硬错 (c)：Windows 本地构建依赖补上。** VS 2022 Build Tools（C++ 桌面开发工作负载）、CMake、CUDA Toolkit 13.0 开发包，写进 §1.4 步骤 1；另补 B1/B2/B3 冒烟验收标准 | 主张 8；R2 |
| 6 | **修硬错 (d)：第 4 行抄写丢了“停机”两个字，补回。** §12.1 第 4 行统一写“Z 转真 S 仍假 → E（停下来报用户（画风缺口））”，与第 3 行同一处置代号 E；表与伪代码逐行等价 | 主张 10；R3 |
| 7 | **其余补全：** 布尔差集补全规则、N7 绑定参数、去噪起点扫表规则、D2 预校验配额归属改写（计入 676 之内的 16 张预校验配额）、女 LoRA 档期重训触发条件/周期/验收、男 LoRA 永久锁定适用范围 | 主张 5、6、14；R4、R7 |
| 8 | **表述纠正：** “1216×832 为原生尺寸”改为“官方推荐横版尺寸之一（训练分辨率为 1024×1024）”；Python 3.12.10 安装包 SHA256 起草时未查到，如实写“下载后核对，不编造” | 主张 1；R8 |

### 0.4 起草前核实结果（v8 起草时已做，2026-12-02，不编造）

**(a) N1–N11 完整 40 位哈希（已全部查出，见下表；核实方法：GitHub API `repos/{repo}/commits/{short}`、commit `.patch` 首行 `From <40 位>`、对 sd-scripts 子模块用 `git fetch` 指定 commit 后 `git ls-tree`；核实时间 2026-12-02 起草时）**

| # | 节点 / 包 | 仓库 | 完整 40 位 commit（v8 锁定值） |
| ----- | ----- | ----- | ----- |
| N1 | ComfyUI-Manager | Comfy-Org/ComfyUI-Manager | `c9c5aef804c243cc104738c4bfbcf70788e62266` |
| N2 | ComfyUI_IPAdapter_plus | cubiq/ComfyUI_IPAdapter_plus | `a0f451a5113cf9becb0847b92884cb10cbdec0ef` |
| N3 | comfyui_controlnet_aux | Fannovel16/comfyui_controlnet_aux | `c2655d2970d810d8a3d71deed204cdf416b66132` |
| N4 | ComfyUI_InstantID | cubiq/ComfyUI_InstantID | `72495e806bc2ab9c41581e15ccaa1bcf83c477e8` |
| N5 | PuLID_ComfyUI | cubiq/PuLID_ComfyUI | `93e0c4c226b87b23c0009d671978bad0e77289ff` |
| N6 | ComfyUI-Impact-Pack | ltdrdata/ComfyUI-Impact-Pack | `d95fdd33b7cba61eda507405a2501da50ede5b79`（分支 `Main`） |
| N7 | ComfyUI-KJNodes | kijai/ComfyUI-KJNodes | `a3e7a0ed74d89feaad635d11701a1901b74a0654` |
| N8 | BiRefNet 备选 lldacing | lldacing/ComfyUI_BiRefNet_ll | `5443a2aa16cfbd98bb2f7dcc8bdcb70439e08529` |
| N9 | insightface（pip 包） | PyPI sdist（非 git） | `insightface==0.7.3` sdist SHA256 `f191f719612ebb37018f41936814500544cd0f86e6fcd676c023f354c668ddf7`（439,490 字节） |
| N10 | ControlNet Union SDXL 1.0 promax（模型文件，非 git commit） | HF xinsir/controlnet-union-sdxl-1.0 | **无 git commit，以 HF LFS SHA256 锁定：`9fae2e50cb431bfcbe05822b59ec2228df545ef27f711dea8949e9f4ed9f7cdc`，文件 `diffusion_pytorch_model_promax.safetensors` 大小 2,513,342,408 字节**；v7 写过的 `801a4a3` 不是可验证的 commit，已作废 |
| N11 | kohya_ss v26.0.0 | bmaltais/kohya_ss | `45088f04af78e11cec5407ff4652ea3ed2c14422`；其内 `sd-scripts` 子模块 commit **`6721028c79ee85a78b3a06dfd8954dae310a1cce`**（`git ls-tree` mode 160000 查到） |
| 核心 | ComfyUI v0.30.2 | comfyanonymous/ComfyUI | `dec5d9450a5290bcf63430409ea41018e67f41c3`（tag v0.30.2） |

**(b) 1216×832 是否 Animagine 官方推荐尺寸：已核实是。** Animagine 官方仓库 README §5 “Recommended Resolutions”横版栏列出 1216×832（3:2），与 1152×896（9:7）、1344×768（7:4）、1536×640（12:5）并列；来源：https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/README.md 。注意：它是**官方推荐横版尺寸之一，不是唯一的“原生尺寸”**；该 README 同时注明训练分辨率（Training Resolution）为 1024×1024。v7 §12.2 主张 1 写“1216×832 为原生尺寸；无公开基准”是表述不精确，v8 已按本条纠正。

**(c) Python 3.12.10 Windows 安装包 SHA256：起草时未查到，如实记录。** python.org 发布页（https://www.python.org/downloads/release/python-31210/ ）起草时未返回可用的 SHA256 值，`python-3.12.10-amd64.exe.sha256` 直链返回 404。v8 不编造该哈希；执行时以下载页公布的 SHA256 为准，下载后先验哈希、不符即停（见 §1.3）。

**(d) Windows 构建工具版本号：起草时未锁定。** VS 2022 Build Tools、CMake、CUDA Toolkit 的具体小版本号以安装后记录为准（见 §1.4 步骤 1），v8 只写死工具名与工作负载要求，不编造版本号。

## 1. v7 KILL 三条反对的正面回答（本章是全文的裁决章）

### 1.1 反对 3（对应 P3、P8）— 唯一二元决策表、Stage 2 覆盖男女双脸

**立场（写死）：全文只保留一套终线——脸中位数 ≥80 且 画风中位数 ≥90（同时满足串模计数要求）；无保底分数，无分档降线，无低于终线的进阶关口；未达 80 就换栈或停，不降线。**

* **依据核查的诚实结论（已在 v5 主张 14 通过，v6 主张 14 继续通过，原样保留）：**

  * **找不到足够依据。** 没有任何公开可复现依据能证明“动漫厚涂 + 双人同框 + FaceID/InstantID/PuLID + SDXL/Illustrious”完整场景下脸能稳定到 ≥80%。

  * **最接近的两条及缺口：**

    * (a) Apatero《LoRA + IPAdapter Stack：95% 一致性配方》（https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ，2026-06-02）：LoRA 单独 83–85%、IPAdapter FaceID v2 单独 88–90%、两者叠加 **95%**（每种条件 20 张图、0–3 分人眼量表换算）。**缺口：写真单人，非动漫双人；靠叠加栈而非单用 FaceID；为人眼量表换算，非 ArcFace 余弦。** 仅说明阶段 2 叠加栈值得验证，不能证明本任务必达 80。

    * (b) Apatero《动漫角色一致性完整指南》（https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ）：“训练好的 LoRA + 加权提示词 + IPAdapter/ControlNet 三层叠加，跨生成 **80–90%** 一致性。”**缺口：无测量方法、无样本量、无双人数字。** 仅作方向性引用，不作达标证明。

  * **以下数字禁止当证明：** aiofm《FaceID 教程》80–90%（写真无测量）；InstantID 0.78（照片 ArcFace 基准且 <0.80）；AIFR 90.2%（arXiv:2611.15764，人脸识别非生成；仅用于解释原始 ArcFace 在动漫肖像上仅 66.1%）。

  * **双人部分无任何数字依据：** Apatero 双人指南、Latent Couple 等仅讲方法，无分数；双人表现待实测。

**阶段 1 测量实验（只出“当前条件下的实测表现”，不称“真实天花板”）：**

| 测量项 | 怎么测 | 输出指标 |
| ----- | ----- | ----- |
| M-0 InsightFace 验收 | 按 §1.4 确定性离线构建方案验收 `CUDAExecutionProvider` 及图 2/图 3 紧裁脸图检测 | 检出 / 未检出 + 置信度，记入日志 |
| M-1 B0（Plus + Plus Face，不依赖 InsightFace） | 每人 10 张（2 种动作/场景，各 5 张），1216×832，Muse 按 §7 六维表盲比打分取中位数 | 脸维中位数、画风维中位数、差值栏 |
| M-2 B1（Plus + FaceID） | 同上；InsightFace 环境失败则任务终止（见 §1.4，不记“未测”继续跑） | 同上 |
| M-3 B2（Plus + InstantID） | 同上；环境失败则任务终止（见 §1.4） | 同上 |
| M-4 B3（Plus + PuLID SDXL） | 同上；环境失败则任务终止（见 §1.4） | 同上 |
| M-5 A-control（单图直训对照，只跑一次） | 每权重（0.6 / 0.8）每人 10 张（2 种动作/场景，各 5 张） | 同上，仅作对照 |

### 1.6 唯一二元决策表（16 种组合全枚举，与伪代码逐行等价）

**四个二元条件（每组 10 张实测后取值）：**

* **M**：男脸中位数 ≥80（真）/ <80（假）
* **F**：女脸中位数 ≥80（真）/ <80（假）
* **S**：画风中位数 ≥90（真）/ <90（假）
* **Z**：双人零串模 ≥8/10（真）/ <8/10（假）

**处置代号（全文统一）：**

* **A — 提请用户确认为终线**：进入最终交付（§5.4）或按需进入阶段 2 固化资产。
* **B — 优先迭代动态蒙版 / 双人隔离策略，不得进 Stage 2**：调整动态蒙版外扩、蒙版优先级、D2 隔离重绘，最多迭代 2 轮；2 轮后仍不满足则转 D（停机报用户），不得进 Stage 2。
* **C — 进入 Stage 2（男 LoRA + 当前女 LoRA + 叠加 FaceID）重测 10 张**：Stage 2 重测须同时满足 M、F、S、Z 四个条件才转 A，否则转 D。
* **D — 停下来报用户**：汇报全部实测数、差值栏及已试路线清单，由用户定下一步；**绝不降线**。
* **E — 停下来报用户（画风缺口）**：由用户定：调风格分支 / 换底模对照臂 / 调整画风要求；团队不许自行降画风线。

| # | M | F | S | Z | 处置 |
| ----- | ----- | ----- | ----- | ----- | ----- |
| 1 | 真 | 真 | 真 | 真 | **A** 提请用户确认为终线 |
| 2 | 真 | 真 | 真 | 假 | **B** 优先迭代动态蒙版 / 双人隔离策略（最多 2 轮），2 轮后 Z 仍假 → D；2 轮后 Z 转真 → A；不得进 Stage 2 |
| 3 | 真 | 真 | 假 | 真 | **E** 停下来报用户（画风缺口） |
| 4 | 真 | 真 | 假 | 假 | **B** 先迭代动态蒙版 / 双人隔离策略（最多 2 轮）；2 轮后 Z 仍假 → D（同时报画风缺口）；2 轮后 Z 转真、S 仍假 → E；不得进 Stage 2 |
| 5 | 真 | 假 | 真 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 6 | 真 | 假 | 真 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D（Stage 2 重测本身须满足 Z，串模问题在重测中一并裁决） |
| 7 | 真 | 假 | 假 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 8 | 真 | 假 | 假 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 9 | 假 | 真 | 真 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 10 | 假 | 真 | 真 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 11 | 假 | 真 | 假 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 12 | 假 | 真 | 假 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 13 | 假 | 假 | 真 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 14 | 假 | 假 | 真 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 15 | 假 | 假 | 假 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
| 16 | 假 | 假 | 假 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |

**为什么第 2、4 行不得进 Stage 2：** 训 LoRA 只解决人脸相似度问题，无法解决零串模缺陷；双脸已达标时串模的根源在蒙版 / 隔离策略，不在身份嵌入。第 5–16 行（任一脸未达标）进 Stage 2 是因为换栈目标就是 LoRA+FaceID 叠加栈，且 Stage 2 重测本身须同时满足 Z，串模在重测中一并裁决，不存在“用 Stage 2 冒充串模已解决”。

**可执行决策伪代码（与上表逐行等价，消除任何章节歧义）：**

```
# 前置条件（§1.4）：InsightFace 确定性构建失败 → 任务直接终止，不进入下表
if insightface_build_failed:
    terminate_task_and_report_user()  # 不记"环境失败，未测"继续跑，不以 B0 冒充全栈
# 四个二元条件取自阶段 1 最好那条路线的实测中位数 / 计数
M = (male_face_median >= 80)
F = (female_face_median >= 80)
S = (style_median >= 90)
Z = (zero_bleed_count >= 8)  # 10 张中零串模张数
if M and F and S and Z:  # 第 1 行
    propose_user_confirm_final_line(80, 90)  # A
elif M and F and S and not Z:  # 第 2 行
    iterate_mask_isolation(max_rounds=2)  # B，不得进 Stage 2
    if zero_bleed_count >= 8:
        propose_user_confirm_final_line(80, 90)  # A
    else:
        halt_and_report_user_full_log()  # D，不降线
elif M and F and not S and Z:  # 第 3 行
    halt_and_report_user_style_gap(style_median)  # E
elif M and F and not S and not Z:  # 第 4 行
    iterate_mask_isolation(max_rounds=2)  # B，不得进 Stage 2
    if zero_bleed_count >= 8 and style_median >= 90:
        propose_user_confirm_final_line(80, 90)  # A
    elif zero_bleed_count >= 8:
        halt_and_report_user_style_gap(style_median)  # E
    else:
        halt_and_report_user_full_log()  # D，不降线
else:  # 第 5–16 行：not M or not F
    enter_stage2_lora_plus_faceid(train_male_lora=True, train_female_lora=True)  # C
    retest_10_images()
    if stage2_M and stage2_F and stage2_S and stage2_Z:
        propose_user_confirm_final_line(80, 90)  # A
    else:
        halt_and_report_user_full_log()  # D，不降线
```

**等价性自查（逐行核对）：** 第 1 行 → 伪代码第一分支；第 2 行 → 第二分支（含 2 轮后 Z 转真 → A、仍假 → D）；第 3 行 → 第三分支；第 4 行 → 第四分支（含 Z 转真且 S 转真 → A、Z 转真 S 仍假 → E、Z 仍假 → D）；第 5–16 行 → `else` 分支（任一脸假即进 Stage 2，重测四条件全真 → A，否则 → D）。16 行无一遗漏，无规则空白；迭代上限一律最多 2 轮（B）或 1 次 Stage 2 重测（C），无无限制消耗。

### 1.2 反对 2（对应 P4、P5）— 双人 D1/D2：OpenPose 硬约束、全参数唯一关口预校验、全身关键点与 D2 四类蒙版规则

**裁决（写死）：**

1. **OpenPose 硬约束不变：** 强度写死 **1.0**（非 0.6–0.8 区间），`start = 0.0`，`end = 1.0`。强度 1.0 下预校验不通过，**不许降强度**，直接切 D2。强度 1.0 可能带来姿势僵硬代价，由打分表第 6 维（姿势自由度）量化评估。

2. **修复预校验冲突（P4）：**

   * **非关口诊断（可选）：** 裸生成（仅 OpenPose + 区域提示词，不带 ID/风格权重）仅作为排查骨架是否畸形的**非关口诊断**，不计入正式关口，也不宣称“全量参数”。

   * **唯一关口预校验（强制，D1）：** 必须加载与正式采样 **100% 一致的全量参数**（同底模、同步数、同 CFG、同 seed、同 IPAdapter-Plus 0.6–0.7、同 FaceID 0.6–0.7、同风格分支 0.5、同 OpenPose 1.0、同动态蒙版），跑完 1 张全量采样后校验：(a) 确为 2 人；(b) 女头中心在画面中线 $x = 608$ 左侧、男头中心在中线右侧；(c) 两人身体 bbox 重叠面积 $\le 10\%$（以较小 box 为分母）；(d) 无第三人；(e) 两张脸 bbox 未超出各自对应的动态蒙版，且两人动态蒙版重叠面积 $\le 10\%$。

   * **未通过出路：** 最多调两轮（调骨架 / 加粗左右位置提示词）；两轮仍不过，**D1 记为“前置条件不成立”，不消耗 D1 的 10 张正式采样配额，直接跑 D2（10 张）**。

3. **修复 D1/D2 并行流程冲突（P4）：**

   * 若 D1 唯一关口预校验**失败** → 跳过 D1 的 10 张，直接跑 D2（10 张），D2 为唯一双人路线。

   * 若 D1 唯一关口预校验**通过** → 跑 D1（10 张），**同时并行跑 D2（10 张）作对照**，两者均按 §7 六维表打分，取综合表现更优且满足串模要求者进入后续流程。

4. **D2 自身预校验规则（R4 新增，v6 真缺口）：**

   * **触发点：** D2 第 1 遍构图冻结后、第 2 遍逐人重绘前，必须跑 D2 预校验（1 张，**计入 676 张之内的 16 张预校验配额，不计入 D2 的 10 张正式组**；v7 §12.1 写“不计入正式配额”易误读为 676 之外，v8 已改写消除歧义）。
   * **校验内容（全量参数，与 D2 正式重绘一致）：** (a) 构图确为 2 人，无第三人；(b) 女头中心在中线左侧、男头中心在右侧；(c) 两人身体 bbox 重叠面积 $\le 10\%$；(d) 四类蒙版（脸部、头发、配饰、服装）经布尔差集后两两零重叠，且每张脸 bbox 在其脸部蒙版内；(e) 蒙版外像素锁定生效（`SetLatentNoiseMask` 已接入，另一人像素在单人重绘中不变，以像素差 $\le 1/255$ 抽查验证）。
   * **失败处置：** 最多调两轮（重冻构图 / 重划蒙版）；两轮仍不过，**D2 记为“前置条件不成立”，不消耗 D2 的 10 张，直接跑 D3（10 张）**；D1、D2 双双前置不成立 → 停下来报用户，不硬跑正式组。**D3 定义（见 §5.3）：并排备用（定格男、补画女），10 张。**

5. **补全动态蒙版关键点与节点定义（P5）：**

   * **绑定关键点（补全腕、颈）：** 以 DWPose 提取的每人全部关键点为锚点——**脸框（含鼻/眼/耳）、颈、左/右肩、左/右肘、左/右腕、左/右髋、左/右膝、左/右踝**，覆盖全身。

   * **节点级绑定与参数：** ① 用 `comfyui_controlnet_aux`（N3）的 DWPose 预处理器输出 `pose_fig4.png` 与 `pose_fig4.json`（关键点坐标）；② 将各人关键点集合输入蒙版生成节点（优先使用 `ComfyUI-KJNodes` N7 的几何/多边形蒙版辅助节点；若需自定义坐标转多边形节点，具体节点名云端第 1 步冒烟确认，若确认不可用，不现写代码，直接切 D2）；③ **分部位外扩参数（写死，可直接配置；分母定义如下，v8 新增）：头顶向上外扩量 = 脸框 bbox 高度 × 15%（分母 = 脸框高度）；脚底向下外扩量 = 踝关节至头顶可见高度 × 10%（分母 = 该人从踝关节到头顶的可见身高像素）；左右外扩量 = max(肩宽, 髋宽) × 15%（分母 = 该人肩宽与髋宽两者中的最大值）**，按此外扩量生成多边形区域蒙版；④ 接入 `IPAdapterRegional`（N2），每区提示词仅写对应人物。

   * **两种姿势下的校验规则：** 姿势 1（图 4 宫殿并排站立）与姿势 2（待用户给定或第二占位站姿）切换时，重新提取 DWPose JSON 并重算多边形蒙版，均须重新通过唯一关口预校验（重叠 $\le 10\%$、脸框在蒙版内）。若云端核实动态蒙版节点不可用，不现写代码，直接切 D2。

6. **补全 D2 四类独立蒙版的重叠、顺序与锁定规则（P5）：**

   * 第 1 遍：仅用区域提示词（不带脸 ID）出双人构图，冻结最优构图。

   * 第 2 遍：按实际像素位置划分四类独立蒙版，**重绘顺序固定为：服装 → 配饰 → 头发 → 脸部**（先大面积、后核心五官，防止发丝/衣领覆盖破坏脸部），每类蒙版去噪起点 0.4–0.5（起点假设，待实测调优）：

     * (a) **服装蒙版**：圈定该人裙/袍/肩甲/腰带区域；

     * (b) **配饰蒙版**：圈定该人琵琶、金流苏等区域；

     * (c) **头发蒙版**：圈定该人发丝区域，与对面人物头发严格隔离；

     * (d) **脸部蒙版**：取 FaceDetailer bbox 向内缩 10%（仅留脸核心，不含发际线外缘）。

   * **重叠处理与跨区域锁定：** 四类蒙版按“**脸部 > 头发 > 配饰 > 服装**”的优先级做**布尔差集**（高优先级区域从低优先级蒙版中扣除，确保零重叠）；每次只重绘单人单类蒙版，蒙版外像素通过 **`SetLatentNoiseMask`（N7）** 或原图像素合成全程锁定，另一人全程处于蒙版外。最后统一跑一遍 FaceDetailer。

   * **布尔差集补全规则（v8 新增）：** 差集后若某类待重绘区域出现未覆盖像素（洞），以该类原始蒙版减去已扣区域的差集补回，优先级仍按脸部 > 头发 > 配饰 > 服装；补后重新校验四类蒙版两两零重叠；补后仍有洞 → 停机报用户，不硬绘。

   * **N7 绑定参数（v8 新增）：** `SetLatentNoiseMask`（ComfyUI-KJNodes，N7）输入为 latent + mask；mask 先二值化（阈值 0.5），再接 FeatherMask 羽化 8 px（起点假设）；蒙版外像素 100% 不被修改，以像素差 ≤1/255 抽查验证。节点实际参数名云端第 1 步冒烟核实，参数名不符即停机报用户，不现编节点参数。

   * **去噪起点扫表规则（v8 新增）：** D2 每类蒙版去噪起点 0.4–0.5，扫 0.4 / 0.45 / 0.5 三档，以脸维中位数定最终值；扫表张数计入 §5.4 第 1 行 36 张扫表配额之内，不另加。

### 1.3 反对 1（对应 P1）— Gate 3.4 合规：本地独立 Python 3.12，秋叶包原封不动

**用户书面决定（见 §0.2，原样引用）：“Gate 3.4 不作废，本地另搭独立 Python 3.12。”v6 的废止声明全部作废。**

1. **本地独立环境（写死，可执行）：**

   * **位置：** 与秋叶包不同的独立目录，例如 `D:\AI_Tools\ComfyUI-py312\`（实际盘符以用户新电脑为准，写死在执行日志里，不许写进秋叶包目录内）。
   * **建环境（可执行命令，Windows PowerShell，v8 已把步骤写进 §12.1 送审包）：** 从 https://www.python.org/downloads/release/python-31210/ 下载 `python-3.12.10-amd64.exe`（安装包 SHA256 起草时未查到，见 §0.4(c)；下载后以发布页公布的 SHA256 校验，不符即停，不编造）；安装 Python **3.12.10**（安装后记录实际 patch 号，补丁号不同不算失败，但必须记录），安装时勾选 Add Python to PATH；用以下命令建独立 venv（目录示例 `D:\AI_Tools\ComfyUI-py312\`，实际盘符以用户新电脑为准，写死在执行日志里）：
     ```
     py -3.12 -m venv D:\AI_Tools\ComfyUI-py312\venv
     D:\AI_Tools\ComfyUI-py312\venv\Scripts\Activate.ps1
     python --version   # 验收输出 3.12.10
     ```
     **不调用、不修改秋叶启动器**（`A绘世启动器.exe` / `绘世启动器.exe`）。
   * **装 Torch 与 ComfyUI（Torch 跨端对齐规则，v8 新增）：** 在独立 venv 内执行与云端**同一条**安装命令装 Torch **2.13.0+cu130**：
     ```
     pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130
     python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"  # 验收：2.13.0+cu130 且 CUDA 可用
     ```
     若 pip 在 py312 下拒绝该版本，立即停下来报用户，不擅自降版本。云端与本地均执行同一条命令、同一版本号；**全依赖哈希锁文件：** 环境装完后执行 `pip freeze > requirements-py312.lock`，再对锁文件内每个包执行 `pip download --no-deps <包名>==<版本>` 并用 `certutil -hashfile <whl文件> SHA256`（Windows）/ `sha256sum`（Linux）逐个算哈希写入锁文件附表；本地与云端比对锁文件，**所有包名、版本、SHA256 全部一致才可启动实验**，任一不一致即停机报用户。ComfyUI checkout 到 v0.30.2，commit **`dec5d9450a5290bcf63430409ea41018e67f41c3`**（GitHub tag v0.30.2 核实，2026-12-02 起草时查到）；再按 §4 锁定表 N1–N11 的完整 40 位 commit hash（见 §0.4(a)）逐个 checkout 并安装依赖。
   * **秋叶包角色：** 秋叶整合包只作**模型 / 节点来源**（按 §8 清单从中复制模型文件到独立环境，不直接用秋叶包跑）。复制是单向的：只读秋叶包，不写回。

2. **秋叶包未改动验证（写死，执行前/后各做一次）：**

   * 执行前对秋叶包目录做快照（可执行命令，PowerShell，v8 已把步骤写进 §12.1 送审包）：在秋叶包根目录执行 `Get-ChildItem -Recurse -File | Select-Object FullName, Length, LastWriteTime | Export-Csv aki-v3.2-snapshot-before.csv -Encoding UTF8`，并对每个文件执行 `Get-FileHash -Algorithm SHA256` 写入 `aki-v3.2-snapshot-before-hashes.txt`。**诚实说明：秋叶官方从未公布过 v3.2 的官方基线哈希列表，起草时编不出来；本方案的基线就是新电脑到货后首次做的这份快照，此后每次执行前后比对，不一致即停。**
   * 执行后重新快照，写入 `aki-v3.2-snapshot-after.csv` 与 `aki-v3.2-snapshot-after-hashes.txt`，逐项比对：**任何文件新增、修改、删除即判定“秋叶包被改动”，立即停机报用户**，不得继续。
   * 另查：秋叶启动器 exe 与 `python_embeded` 目录的修改时间、大小在执行前后一致，记入日志。

3. **云端同步建 `/venv/py312` 向本地对齐（取代 v6 的 `/venv/py313`）：**

   * Vast.ai 官方模板自带 `/venv/main`（Python 3.12 / Torch 2.10）**仅作回滚**，不删除、不覆盖；主环境另建 **`/venv/py312`**（Python 3.12.10 + Torch 2.13.0+cu130），要求宿主机驱动 $\ge 580$（Vast 文档 cuda-13.x 门槛）。
   * **降级规则（§12.3 补丁 2，取代原“降级备案”表述）：** Torch 版本以云端冻结的锁文件（`requirements-py312.lock`，云端第 7 步产出）为**唯一标准**，云端、本地均按锁文件安装同一版本。仅当云端宿主机驱动 <580、云端统一降级为 Torch 2.10.0+cu128 并把该版本写入锁文件时，本地才可同步安装锁文件里的 cu128 版本；该版本差异只与原计划 cu130 相比，记入执行日志作版本记录，**不构成跨端差异豁免**。本地单独驱动不足、无法匹配云端锁文件版本时，**直接停机报用户，不得单独降级**。原“标注分歧”表述删除（歧义，见 Gate 1 v8 反对 2）。降级后 Stage 1 全部基线在该（云端已冻结的）环境重测。
   * **跨平台诚实声明：** 云端 Linux py312 与本地 Windows 独立 py312 即使 Python/Torch 版本号一致，也不等于“自动保证搬回无差异”；跨端一致性必须由 §4.5 的 L-1～L-9 本地实测复核清单验证。

**云端 py312 执行步骤（步骤 0–7，失败即停）：**
0. 选机与基线记录：执行 `nvidia-smi`（查驱动 $\ge 580$）、`/venv/main/bin/python --version`、`pip list | grep -E '^(torch|insightface|onnxruntime)'`，记录 `/workspace/ComfyUI` 的实际 commit，读取 `/opt/supervisor-scripts/comfyui.sh` 与 `/etc/supervisor/conf.d/comfyui.conf` 原文。

1. 停服务并保留回滚：`supervisorctl stop comfyui`，备份 supervisor 配置与 `/venv/main` 的 `pip freeze`。

2. 建 py312 venv：`uv python install 3.12.10`（以实测 patch 为准）后 `uv venv -p 3.12.10 /venv/py312`，验收 `python --version` 为 3.12.10。

3. 装 Torch：执行 `pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130`；验收版本与 `torch.cuda.is_available()==True`。驱动 $<580$ 时：先在云端统一降级为 Torch 2.10.0+cu128 并写入锁文件，本地按锁文件同步安装；本地不得单独降级，本地单独驱动不足即停机（见 §12.3 补丁 2）。

4. 装 ComfyUI 与节点：ComfyUI checkout 到 commit `dec5d9450a5290bcf63430409ea41018e67f41c3`（v0.30.2），剔除 `requirements.txt` 中的 torch pin 后安装依赖，再按 §4 锁定表 N1–N11 的 commit hash 逐个 checkout 并安装依赖。

5. InsightFace 确定性离线构建与 GPU 验收关：见 §1.4（生死关，不可跳过；构建失败 = 任务直接终止）。

6. 改 Supervisor 指向 `/venv/py312/bin/python`（仅改解释器路径，不改端口 `--port 18188` 等参数），重启并验收 `ps` 与端口响应。

7. 冒烟与冻结记录：跑核心冒烟 + 节点冒烟，产出 `/workspace/env-freeze-py312.txt`、`/workspace/nodes-py312.txt`、`/workspace/models-sha256.txt`（及 `/venv/main` 回滚记录），建议保存为 Vast 自定义模板。

**本地回迁复核清单（L-1～L-9，云端跑通且新电脑到货后执行，缺一项不算搬回成功）：**

| # | 复核项 | 通过标准 | 不过怎么办 |
| ----- | ----- | ----- | ----- |
| L-1 | 独立 py312 环境与秋叶包快照 | 独立 venv 可启动 ComfyUI；秋叶包执行前后快照逐项一致，启动器与 `python_embeded` 未改动 | 快照不一致即停机报用户，不得继续；以实际版本为准更新对齐表 |
| L-2 | 模型文件 | 按 §8 清单 + `models-sha256.txt` 逐项核对文件名、大小、SHA256 | SHA256 不符则重下单文件 |
| L-3 | 节点清单 | 与云端 `nodes-py312.txt`（N1–N11 commit）逐项对照 | 缺节点补装并重跑冒烟；装不上即停机报用户。**仅 N8 允许用预先锁定的备选节点**（lldacing `5443a2aa16cfbd98bb2f7dcc8bdcb70439e08529`，见 §4）；其余 N1–N7、N9–N11 均无备选，不得临场换任何未预先锁定哈希的备用节点（见 §12.3 补丁 3） |
| L-4 | 工作流 JSON | 云端 `char_style_unify_sdxl_v8.json` 原样拖入本地独立环境，只改 Windows 模型路径，不改参数 | 节点不认则核对节点版本，不私改工作流参数 |
| L-5 | 冒烟图 | 本地独立环境跑 Animagine 纯文生图（Euler a、25 步、CFG 5、1216×832、batch 1） | 失败则停下来抄日志报用户，不在本地升级 Python/Torch |
| L-6 | 脸锁复核 | 本地跑单人 FaceID 图，按 §7 打分与云端同组 10 张对比 | 脸分掉 >10 分先查 L-7 与节点版本差 |
| L-7 | InsightFace 本地状态 | 在独立 py312 环境加载 `FaceAnalysis`（`buffalo_l` / `antelopev2`）测图 2/图 3 紧裁脸图，确认走 GPU | 认不出或异常则记录报用户，不现猜 |
| L-8 | 显存 / 卸载 | 本地跑 1216×832 双人 D1，记录显存峰值与耗时 | OOM 按 §4 卸载梯子逐级加（以实际开关名为准，实测记录） |
| L-9 | 终图复现 | 同 seed、同工作流、同提示词重出云端最优终图，按 §7 打分 | 分差 >5 分先查参数/路径/版本差；仍不符记“本地复现失败”，云端图仍作交付候选 |

### 1.4 反对 2（对应 P2）— InsightFace：无 drop-in 替代品 + 确定性离线构建方案（py312）

**团队已定决策（写死）：**

1. **不存在 drop-in 替代品（已核实）：** MediaPipe（BlazeFace：框 + 6 点）与 YuNet（框 + 5 点）只给检测框，**没有 512 维 embedding**；B2（FaceID）、B3（InstantID）、PuLID（SDXL）在现成 ComfyUI 节点层均硬编码调用 `insightface.app.FaceAnalysis`，无外部 embedding 注入口，且无公开项目把 MediaPipe/YuNet 接入这三条路线。AuraFace-v1 仍走 `FaceAnalysis` 且向量空间不同（未核实）；FaceNet 仅见于第三方 Flux 节点（未核实）；OpenCV SFace 为 128 维直接不匹配。

2. **移出未验证的 D-3：** v5 的“D-3 权重直跑层（研究性预案）”及“120 分钟临场诊断”**全部从关键路径删除**，不作为主链路兜底。

3. **确定性离线/源码构建方案（云端 `/venv/py312` 与本地独立 py312 内执行，同一套步骤）：**

   * **步骤 1 — 安装前置构建依赖清单：**

     * 系统级构建工具（Linux 云端）：`cmake`、C++ 编译器（`g++` / `build-essential`）、Python 头文件（`python3.12-dev` 或对应 py312 头文件包；具体 apt 包名以 Vast 实例系统为准，安装后记录实际包名与版本）。
     * **Windows 本地构建依赖（v8 新增，本地独立 py312 在 Windows 上构建 InsightFace 必须装）：VS 2022 Build Tools（Microsoft C++ Build Tools，工作负载“使用 C++ 的桌面开发”，含 MSVC v143 编译器与 Windows 10/11 SDK）、CMake（cmake.org，≥3.26）、CUDA Toolkit 13.0 开发包（与 cu130 配对；安装后记录实际版本，版本号以安装后为准，不编造）。安装后校验：`cl.exe`（MSVC）可在命令行调用、`cmake --version` 输出版本号、`nvcc --version` 输出 CUDA 13.0；任一校验失败即停，不构建。**

     * Python 依赖：`numpy==1.26.4`、`protobuf`、`cython`（安装后以 `pip freeze` 为准记录实际版本）；先卸载 CPU 版 `onnxruntime`（避免与 GPU 版共存），再按 CUDA 配对安装 `onnxruntime-gpu`（cu130 用 $\ge 1.27$ 的 CUDA 13 构建；cu128 用 `1.26.0`）。

   * **步骤 2 — 源码构建 `insightface==0.7.3`（起草时已锁定）：**

     * 官方 PyPI `insightface==0.7.3` 为 sdist-only（`insightface-0.7.3.tar.gz`，439,490 字节，2023-04-02；Linux py312 无公开预编译 wheel）。**起草时核实锁定：文件 SHA256 = `f191f719612ebb37018f41936814500544cd0f86e6fcd676c023f354c668ddf7`，下载 URL = `https://files.pythonhosted.org/packages/0b/8d/0f4af90999ca96cf8cb846eb5ae27c5ef5b390f9c090dd19e4fa76364c13/insightface-0.7.3.tar.gz`（PyPI JSON，2026-12-02 起草时查到）。** 下载后先验 SHA256，不符即停，不构建。
     * 在 `/venv/py312` 内执行 `pip install --no-binary insightface insightface==0.7.3`（或从已验 SHA256 的本地 sdist 离线包构建；构建后记录 `pip freeze` 与 wheel hash）。源码仓以该 sdist 为准，不另用 GitHub commit 冒充锁定。
     * *备选（仅当 0.7.3 源码构建失败时单独实验）：* PyPI `insightface==2.1`（2026-10-03，`insightface-2.1-py3-none-any.whl`，1.2 MB），但 2.1 与各 face 节点 API 兼容性**待核实**，未通过三项验收前不得写入定稿；且 2.1 备选本身不改变下文第 4 条的终止规则——0.7.3 构建失败即终止，2.1 只能作为终止前的一次记录在案的尝试，不得以此为由继续开展实验。

   * **步骤 3 — 预下载并校验两套模型包（起草时已核实 URL 与大小，SHA256 云端第 0 步下载后立即计算冻结）：**

     * 预下载 `antelopev2`（含 `scrfd_10g_bnkps.onnx`、`glintr100.onnx`、`2d106det.onnx`、`1k3d68.onnx`、`genderage.onnx`，供 InstantID / PuLID）与 `buffalo_l`（含 `det_10g.onnx`、`w600k_r50.onnx` 等，供 FaceID），分别放入 `/workspace/ComfyUI/models/insightface/models/antelopev2/` 与 `/workspace/ComfyUI/models/insightface/models/buffalo_l/`，避免自动下载放错子目录。
     * **已核实锁定（GitHub release v0.7，2026-12-02 起草时查到）：** `antelopev2.zip` URL = `https://github.com/deepinsight/insightface/releases/download/v0.7/antelopev2.zip`，大小 **360,662,982 字节**；`buffalo_l.zip` URL = `https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip`，大小 **288,621,354 字节**。官方 release 页未公布这两个 zip 的 SHA256（digest 字段为空），因此起草时**无法编造 SHA256**；云端第 0 步下载后立即计算 SHA256 并冻结写入 `/workspace/models-sha256.txt`，同时核对解压后每个 onnx 文件名与上述清单一致、大小与 zip 尺寸一致；URL 不可达、尺寸不符或解压文件缺失即停。这一点与审稿人 R2“起草时锁死 SHA256”的要求存在已知分歧，分歧原因已如实写明（官方未公布），不得以编造的哈希冒充锁定。

   * **步骤 4 — 三项硬验收与冒烟测试（缺一不可；B1/B2/B3 冒烟验收标准 v8 新增）：**

     1. `python -c "import insightface; print(insightface.__version__)"` 成功输出 `0.7.3`；

     2. `FaceAnalysis` 加载 `buffalo_l` 与 `antelopev2` 实际检出 `CUDAExecutionProvider`（防范 Gourieff #90 回落 CPU 的假成功），并对图 2/图 3 紧裁脸图输出 512 维向量与置信度；

     3. 跑通 B1（FaceID）、B2（InstantID）、B3（PuLID SDXL）各 1 张单人冒烟图，确认走 GPU。**冒烟验收标准（输入 / 预期输出 / 通过规则）：输入 = 图 2/图 3 紧裁脸图 + Animagine 底模 + 该路线默认权重（FaceID 0.7 / InstantID 0.8 / PuLID 0.7）；预期输出 = 对应节点加载成功、无报错、走 GPU、出 1 张 1216×832 单人图且脸框可检出；通过规则 = 三项同时满足（节点无报错、CUDA 可用、生成图脸框可检出且脸维 ≥50，冒烟只验通路、不验终线 80）；任一冒烟失败即任务直接终止。**

4. **构建失败处理规则（写死，接受审稿人更严的停机规则）：**

   * **InsightFace 确定性构建成功是实验前置必要条件。若上述构建方案失败（源码编译失败、三项硬验收任一未通过、模型包下载/校验失败），整个任务直接终止，不得带核心路线未测的缺口开展实验，不得用非 InsightFace 路线结果冒充全栈结论。**
   * 后果写明：B0（Plus + Plus Face，不依赖 InsightFace）即使可测也不单独开展；B1/B2/B3/PuLID 一律不记“环境失败，未测”继续跑；终止后报用户，由用户定：换 Vast 实例/驱动重跑确定性构建，或暂停云端、待本地新电脑到货后在本地独立 py312 环境复核。**不改变任务方向，不降线。**

### 1.5 Muse 的直接决定（沿用 v6，供备查）

按用户 15:24 规矩（专业技术细节团队内部定）：

* **(a) N8 选用 ComfyUI 原生 BiRefNet 为主、`lldacing/ComfyUI_BiRefNet_ll`（`5443a2aa16cfbd98bb2f7dcc8bdcb70439e08529`）为备：** 原 `gokayfem/ComfyUI-BiRefNet` 返回 HTTP 404 不存在，已纠正。

* **(b) N1 以 GitHub commit `c9c5aef804c243cc104738c4bfbcf70788e62266` 为准：** PyPI 4.5 与 GitHub pyproject 3.44 冲突，以 commit 为唯一复现基准。

* **(c) N11 接受 `kohya_ss` v26.0.0（`45088f04af78e11cec5407ff4652ea3ed2c14422`）自带 `sd-scripts` v0.11.1：** 不独立锁定 `sd-scripts` 0.13.1，避免子模块混用；**v8 已更正本条后半句：`sd-scripts` 子模块 commit 已在起草时锁定为 `6721028c79ee85a78b3a06dfd8954dae310a1cce`（见 §0.4(a) / §4），云端第 0 步再核对一次，不再是“第 0 步才记录冻结”。**

## 2. 锁死项（全方案最高优先级，一个字不放宽）

| 锁死项 | 内容（v7） |
| ----- | ----- |
| 图 1 | 风格基准，定死（厚涂动漫、中式奇幻、暖光宫殿、青金、细节密） |
| 图 2 女 | 人物素材，**可换插槽**。当前女 = 图 2（白发、琵琶、蓝白裙）。换女时只换女参考图 / 女提示词 / 当前女 LoRA（按档期重训），不动男分支、不动底模、不动风格分支 |
| 图 3 男 | 人物素材，**永久锁死，99% 几乎不变**。男 LoRA 为永久锁定资产，训一次、长期复用 |
| 图 4 | 结果对标，**只对标，绝不放进任何参考图节点**（唯一例外：提取纯线条 OpenPose 骨架，不含人物像素） |
| 交付尺寸 | **只许 1216×832 横图。** 原生 1216×832，不做 2 倍放大，不用 1024×1024 或 1536×1024 |
| 硬件 | RTX 5070 Ti 16G，内存 64G（云端租同型号跑通，再按 L-1～L-9 搬回本地独立 py312 环境） |
| 提示词底线 | 成年人外观底线词（见 §3.5）**全文只出现一行**，不加娃娃脸、少女等同义描述 |
| 底模铁律 | 主底模选定后不变，变化只在换 LoRA 或插件上，一次只换一个变量 |
| 终线与授权 | **脸 80 / 画风 90 是唯一目标值**，§0 顶部逐字写入“未达 80 就换栈或停，不降线”。**无保底分数，无分档降线，全文删除所有低于终线的决策关口** |
| Stage 1 样本量 | **每组 10 张样本、至少 2 个动作/场景** |
| 换栈规则 | **Stage 1 全部技术栈都未达 80 时，先试 Stage 2 的 LoRA+FaceID 栈（男、女 LoRA 都训），再不行就停。** Stage 2 是唯一换栈目标，Pony/WAI/NoobAI 是 Stage 1 平行臂，不是换栈后路 |
| OpenPose 与 D1/D2 | **OpenPose 是硬约束（强度 1.0，start 0.0，end 1.0，非 0.6–0.8 区间）**，带全参数唯一关口前置检查；D1 动态蒙版绑全身关键点（脸框、颈、肩、肘、腕、髋、膝、踝），分部位外扩头顶 +15%、脚底 +10%、左右按肩宽/髋宽最大值 15%；D2 隔离**面孔 + 头发 + 服装 + 配饰**四类蒙版，优先级脸部 > 头发 > 配饰 > 服装 |
| Python 对齐 | **Gate 3.4 不作废：本地独立搭建 Python 3.12 虚拟环境，绕过秋叶启动器，秋叶包原封不动（只作模型/节点来源）；云端同步建 `/venv/py312` 对齐 Python 3.12.10 + Torch 2.13.0+cu130** |
| InsightFace | **构建成功是实验前置必要条件；构建失败 = 整个任务直接终止**，不得带缺口开展实验 |
| 租卡顺序 | 文字先锁死 → 再租 GPU → 再下载。**今天只做文字，不租卡、不下载、不执行** |

## 3. 工作流（主路线）

### 3.1 底模（待验证假设，由 §5.2 实测裁决）

* **主底模候选：Animagine XL 4.0 Opt**（`animagine-xl-4.0-opt.safetensors`，6.94 GB，已核实，HF `cagliostrolab/animagine-xl-4.0`）。**1216×832 为 Animagine 官方 README §5 “Recommended Resolutions”横版 3:2 尺寸之一**（另有 1152×896、1344×768、1536×640；训练分辨率为 1024×1024），来源 https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/README.md ；Euler a，25–28 步（28 起步），CFG 5。*（注：Animagine 是否最贴近图 1 为待验证假设，由四臂同 seed 实测决定。）*

* **平行臂 2：Pony Diffusion V6 XL**（约 6.9 GB，**待核实**）。Pony 方言，CLIP skip -2，CFG 7，25 步，Euler a。

* **平行臂 3：WAI-Illustrious v16**（`waiIllustriousSDXL_v160.safetensors`，约 6.5–6.8 GB，走 HF 镜像 `onelevelstudio/WAI`）。Euler a，25 步，CFG 6，CLIP skip 2。

* **平行臂 4（备用）：NoobAI-XL Eps-pred 1.1**（`NoobAI-XL-v1.1.safetensors`，7.11 GB，已核实 HF `Laxhar/noobai-XL-1.1`）。Euler a，28 步，CFG 5.5，CLIP skip 2。V-pred 1.0 不用。本任务不作商业用，其非商许可不构成障碍。

* **换主底模门槛：** 某臂单人脸维中位数和画风维中位数同时比 Animagine 最好那组高 10 分以上，才停下来报用户决定是否换主底模。

### 3.2 预处理

BiRefNet_toonout 抠图存透明 PNG；图 4 不进参考图节点；工作流另存为 `char_style_unify_sdxl_v8.json`（不覆盖旧版）。

### 3.3 生成链路（一次只开一个变量）

* 基础采样：1216×832 横图，batch 1；人物分支 IPAdapter-Plus 0.75（扫 0.65/0.75/0.85，起点假设待实测），风格分支图 1 单独 0.5（扫 0.4/0.5/0.6，起点假设待实测）。

* **ControlNet OpenPose（D1 硬约束前置）：** 强度 **1.0**，start 0.0，end 1.0；唯一关口预校验必须用全量正式参数（§1.2）；未通过不许降强度，不消耗 D1 的 10 张，直接切 D2。

* **FaceID / InstantID / PuLID：** 仅在 §1.4 确定性构建验收通过（走 GPU）时运行；构建失败则任务直接终止（见 §1.4），不记“未测”继续跑。

* **双人（D1 / D2 / D3）：** D1 用全身关键点动态蒙版 + `IPAdapterRegional`；D2 用四类独立蒙版（服装 → 配饰 → 头发 → 脸部）逐人重绘，带 D2 自身预校验（§1.2 第 4 条）；D3 为并排备用（定格男、补画女）。

### 3.4 R1 / R2（交付路线对照，各 4 张）

沿用 v6 §3.4：R1 直出（FaceDetailer 一遍交付 1216×832）与 R2 同尺寸精修（低去噪 0.2–0.35），不做 2 倍放大，各 4 张。

### 3.5 提示词结构（成年人底线词全文只出现一行）

沿用 v6 §3.5 的 Animagine / Pony / WAI / NoobAI 提示词结构；**成年人外观底线词“18+”在全方案及提示词模板中严格只出现本行这一次**，不加娃娃脸、少女等同义描述；不加 `1girl`/`1boy`；左右顺序与蒙版顺序一致。

## 4. 云端环境与节点锁定表（按顺序执行，不许跳步）

* **云端平台与规格：** Vast.ai，RTX 5070 Ti 16G on-demand，可靠性 $\ge 98\%$，磁盘 200 GB，官方模板 `vastai/comfy`（自带 `/venv/main` py312 作回滚，另建 `/venv/py312` 作主环境，见 §1.3）。

* **ComfyUI 核心 commit 锁定（R5，已核实）：** 本地独立 py312 环境与云端均 checkout ComfyUI **v0.30.2**，commit **`dec5d9450a5290bcf63430409ea41018e67f41c3`**（GitHub tag v0.30.2，2026-12-02 起草时查到）。云端第 0 步再核对一次实际 checkout commit，不一致即停。

**节点锁定表 N1–N11（R5，全部照录验证备忘录 commit hash，补全仓库 URL）：**

| # | 节点 / 包 | 仓库 URL | 锁定 commit / 制品（以此为准） | 版本号（仅标注） | 用途与安装说明 |
| ----- | ----- | ----- | ----- | ----- | ----- |
| N1 | ComfyUI-Manager | https://github.com/Comfy-Org/ComfyUI-Manager | **`c9c5aef804c243cc104738c4bfbcf70788e62266`**（40 位，§0.4(a) 已核实） | PyPI 4.5 / pyproject 3.44 | 按 commit checkout（Muse 决定 (b)） |
| N2 | ComfyUI_IPAdapter_plus | https://github.com/cubiq/ComfyUI_IPAdapter_plus | **`a0f451a5113cf9becb0847b92884cb10cbdec0ef`**（40 位，§0.4(a) 已核实） | 2.0.0（maintenance-only） | Plus / FaceID / Regional；核对 `IPAdapterRegional` |
| N3 | comfyui_controlnet_aux | https://github.com/Fannovel16/comfyui_controlnet_aux | **`c2655d2970d810d8a3d71deed204cdf416b66132`**（40 位，§0.4(a) 已核实） | 1.1.6 | DWPose / OpenPose 骨架提取 |
| N4 | ComfyUI_InstantID | https://github.com/cubiq/ComfyUI_InstantID | **`72495e806bc2ab9c41581e15ccaa1bcf83c477e8`**（40 位，§0.4(a) 已核实） | 1.0.0（SDXL 专用） | InstantID（B2），用 `antelopev2` |
| N5 | PuLID_ComfyUI | https://github.com/cubiq/PuLID_ComfyUI | **`93e0c4c226b87b23c0009d671978bad0e77289ff`**（40 位，§0.4(a) 已核实） | 1.0.1（SDXL 专用） | PuLID SDXL（B3），用 `antelopev2`；Flux 版另包**待核实** |
| N6 | ComfyUI-Impact-Pack | https://github.com/ltdrdata/ComfyUI-Impact-Pack | **`d95fdd33b7cba61eda507405a2501da50ede5b79`**（40 位，分支 `Main`，§0.4(a) 已核实） | 9.4 | FaceDetailer；需另装 Impact Subpack（若用 Ultralytics） |
| N7 | ComfyUI-KJNodes | https://github.com/kijai/ComfyUI-KJNodes | **`a3e7a0ed74d89feaad635d11701a1901b74a0654`**（40 位，§0.4(a) 已核实） | 1.5.6 | `SetLatentNoiseMask`、动态蒙版辅助 |
| N8 | BiRefNet（抠图） | 主：https://huggingface.co/Comfy-Org/BiRefNet/tree/main ；备：https://github.com/lldacing/ComfyUI_BiRefNet_ll | 主：ComfyUI 核心内置（2026-05 起，v0.30.2 含 BiRefNet 节点）；备：**`5443a2aa16cfbd98bb2f7dcc8bdcb70439e08529`**（40 位，§0.4(a) 已核实） | 备：1.1.4 | **核实办法（云端第 1 步，采样前截止）：** 先在独立 py312 环境确认原生 BiRefNet 节点可用（跑 1 张抠图冒烟）；不可用时按备选 commit 安装 lldacing 包；备选仓库不可达 → 停机报用户，不擅自换抠图工具 |
| N9 | insightface（pip 包） | https://pypi.org/project/insightface/ | **源码构建 `insightface==0.7.3`，sdist SHA256 `f191f719612ebb37018f41936814500544cd0f86e6fcd676c023f354c668ddf7`，439,490 字节**（见 §1.4；以 sdist 为锁定制品，不另用 GitHub commit 冒充） | 0.7.3（备选 2.1 兼容性**待核实**，仅作终止前记录在案的一次尝试） | 按 §1.4 确定性构建方案安装并验 GPU；构建失败 = 任务直接终止 |
| N10 | ControlNet Union SDXL 1.0（模型文件，非 git commit） | https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/tree/main | **HF LFS SHA256 `9fae2e50cb431bfcbe05822b59ec2228df545ef27f711dea8949e9f4ed9f7cdc`，文件 `diffusion_pytorch_model_promax.safetensors` 大小 2,513,342,408 字节**（§0.4(a) 已核实；v7 的 `801a4a3` 不是可验证的 commit，已作废） | 1.0 | **只下 promax 版** `diffusion_pytorch_model_promax.safetensors`（2.51 GB）+ `config_promax.json` |
| N11 | Kohya ss GUI / sd-scripts | https://github.com/bmaltais/kohya_ss | **`45088f04af78e11cec5407ff4652ea3ed2c14422`**（40 位，v26.0.0，自带 `sd-scripts` v0.11.1；其内 `sd-scripts` 子模块 commit **`6721028c79ee85a78b3a06dfd8954dae310a1cce`**，`git ls-tree` mode 160000，§0.4(a) 已核实） | v26.0.0 / sd-scripts v0.11.1 | Stage 2 训男/女 LoRA；不独立锁 0.13.1（Muse 决定 (c)）。**子模块已锁定（v8 新增）：** `sd-scripts` 子模块 commit **`6721028c79ee85a78b3a06dfd8954dae310a1cce`**（起草时 `git ls-tree` 查到）；云端第 0 步克隆到 N11 commit 后执行 `git submodule status` 再核对一次该值，不一致即停；子模块初始化失败 → 停机报用户，不擅自换训练器 |

* **`PROVISIONING_SCRIPT` 与锁定文件：** 云端第 0 步产出可重跑的 `PROVISIONING_SCRIPT`（建 `/venv/py312` + 按 commit checkout N1–N11 + 源码构建 N9 + 下载模型），冒烟通过后冻结产出 `/workspace/env-freeze-py312.txt`、`/workspace/nodes-py312.txt`、`/workspace/models-sha256.txt`。

* **显存卸载兜底（待实测假设，仅 OOM 时启用）：** 触发阈值 OOM 或显存峰值 $\ge 15$ GB；梯子 0→3 级（1 级 VAE 卸载、2 级 `--lowvram`、3 级 `--lowvram` + `--novram`）；各级省显存/降速/是否黑图均**待云端实测**，若 `--novram` 仍失败或黑图则停机报用户。

### 4.5 本地回迁复核清单

见 §1.3 复核清单 **L-1～L-9**（云端跑通 + 新电脑到货后执行，今天不做）。

## 5. 云端执行顺序与样本量/成本重算（R6）

**对照铁律与校准：** 同提示词、同 seed、同底模、同 1216×832，盲比打分。开测前校准：图 2 对图 2 = 100，图 3 对图 3 = 100，图 4 打一遍作参照。

**前置关（§1.4）：** InsightFace 确定性构建失败 → 任务直接终止，不进入以下任何正式组。

### 5.1 阶段 1：单人测量实验（每组 10 张、至少 2 种动作/场景）

* **B0（Plus + Plus Face，不依赖 InsightFace）**：每人 10 张（2 种动作/场景，各 5 张）。

* **B1（Plus + FaceID）**：每人 10 张。

* **B2（Plus + InstantID）**：每人 10 张。

* **B3（Plus + PuLID SDXL）**：每人 10 张。

* **A-control（单图直训对照，仅在主底模跑一次）**：权重 0.6 / 0.8 各 10 张 × 2 人 = 40 张。

* **权重扫表口径：** 风格（0.4/0.5/0.6）× 人物（0.65/0.75/0.85）扫表仅在主底模 Animagine 的 B1（或 B0）上先做 1 轮小样本筛选（9 组 × 2 张 = 18 张/人，合计 36 张），定下最优起点权重后再跑全量 10 张正式组，不把扫表乘到全量 480 张上。

* **取消低于终线的进阶线：** 阶段 1 不再设任何低于终线的进阶门槛；单人与双人测量完成后，统一按 §1.6 唯一二元决策表（16 种组合全枚举）裁决。

#### 5.1.6 换栈规则（写死，与 §1.6 唯一二元决策表 100% 一致）

* **触发条件：** §1.6 第 5–16 行——Stage 1 全部技术栈（四臂 × B0/B1/B2/B3 + A-control）的最好结果中，**男脸中位数 <80 或 女脸中位数 <80**。

* **换栈动作（唯一换栈目标）：** 进入 Stage 2，**训练男 LoRA（永久资产）+ 当前女 LoRA（按档期资产）**，叠加 FaceID 重测 10 张（2 种动作/场景，各 5 张），按 §7 六维表盲比打分。

* **结果裁决：** Stage 2 达到 **男脸 ≥80 且 女脸 ≥80 且 画风 ≥90 且 零串模 ≥8/10** → 提请用户确认为终线；仍未达标 → **停下来报用户**（汇报 Stage 1 与 Stage 2 全部实测数、差值栏及已试路线清单），**绝不降线**。

* **禁止项：** Pony/WAI/NoobAI 是 Stage 1 平行臂，不是换栈后路；不许换栈为“重跑零样本”或“降线交付”；第 2、4 行（双脸已达标、零串模不足）**不得进 Stage 2**，只能迭代蒙版/隔离策略。

### 5.2 底模对照（M → P → W → N）

四臂（Animagine / Pony / WAI v16 / NoobAI Eps 1.1）单人各跑 B0–B3 × 2 人 × 10 张；换主底模门槛为双维同时高 10 分以上且报用户决定。

### 5.3 阶段 1 后半：双人（D1 / D2 / D3，姿势先锁死）

* **测试姿势：** 姿势 1 = 图 4 宫殿大厅并排站立（女左、男右）；姿势 2 = 换姿势重测用（待用户提供，未提供前用占位第二站姿）。

* **D1（OpenPose 1.0 硬约束 + 全身关键点动态蒙版 + `IPAdapterRegional`）：** 先跑唯一关口全参数预校验（1 张，最多调 2 轮）；通过则跑 10 张（2 种姿势各 5 张），**失败则不消耗 D1 的 10 张，直接跑 D2**。

* **D2（先构图、后锁脸，四类独立蒙版）：** 先跑 D2 自身预校验（§1.2 第 4 条，1 张，计入 676 张之内的 16 张预校验配额，不计入 D2 的 10 张正式组）；预校验通过才跑 10 张（2 种姿势各 5 张）；预校验两轮不过则不消耗 D2 的 10 张，直接跑 D3。D1 通过时 D1/D2 并行对照取优，D1 失败时 D2 为唯一路线。

* **D1-S / D2-S（换女测试）：** 男分支、底模、风格、seed、骨架不动，仅换女分支，各 10 张（当前无第二张女图，先用图 2 不同姿势作流程代理）。

* **D3（备用，仅并排不重叠）：** 定格男、补画女，10 张。

* **D4（PuLID Flux II 对照）：** 4 张（Flux 版包**待核实**，核实不了则跳过并写明原因，OOM 即停）。

* **D5（Unblend 探索）：** 4 张（有时间才测）。

* **双人串模计数要求：** 10 张里至少 **8 张零串模**（脸未换边、发未串色、配饰未错位、无第三人）；换姿势与换女测试后零串模仍须 ≥8/10。双人最终脸分/画风分统一按 §1.6 唯一二元决策表判定。

### 5.4 R1 / R2 实测与全量样本量/成本重算（R6）

**全量图数拆解表（多维口径：路线 × 底模臂 × 权重组合 × 姿势 × D1/D2 × 预校验 × R1/R2）：**

| 类别 | 计算口径 | 张数 |
| ----- | ----- | ----- |
| 1\. 权重扫表（主底模） | 9 组 × 2 张 × 2 人 | 36 张 |
| 2\. Stage 1 单人正式组 | 4 臂 × 4 路线（B0–B3）× 2 人 × 10 张（含 2 种动作/场景） | 320 张 |
| 3\. A-control 对照（主底模） | 2 权重 × 2 人 × 10 张 | 40 张 |
| 4\. D1 全参数预校验 + D2 自身预校验 | 4 臂 × 2 姿势 ×（D1 预校验 1 张 + D2 预校验 1 张），每臂每姿势最多 2 轮 → 上限 4 臂 × 2 姿势 × 2 张 | 最多 16 张 |
| 5\. Stage 1 双人正式组 | 4 臂 ×（D1 10 + D2 10 + D3 10，含 2 种姿势） | 120 张（D1 或 D2 预校验失败时对应少 10 张/臂） |
| 6\. 换女测试（D1-S / D2-S） | 4 臂 ×（D1-S 10 + D2-S 10） | 80 张 |
| 7\. D4 / D5 对照探索 | 4 臂 ×（D4 4 + D5 4） | 32 张 |
| 8\. R1 / R2 交付对照 | 4 臂 ×（R1 4 + R2 4） | 32 张 |
| **Stage 1 合计** | **36+320+40+16+120+80+32+32** | **最多 676 张** |
| 9\. Stage 2 重测（若触发换栈） | 男 LoRA + 女 LoRA 叠加 FaceID：**单人 20 张 + 双人 10 张 + 换女 10 张 = 40 张**（单人每人 10 张；双人 10 张含 2 种姿势；换女 10 张，男分支不动仅换女） | 40 张 |
| 10\. 重跑与蒙版迭代配额（上限内预留 15%） | 676 张之内预留约 100 张（15%），用于失败重跑与 B 迭代 2 轮（每轮 ≤10 张，从双人正式组 120 张中出，不另加）；超出 676 张即停机报用户，不得另加 | 0 张（已含在 676 内，不另加） |
| **Stage 1 + Stage 2 合计上限** | **676 + 40（Stage 2，若触发）** | **最多 716 张** |

**加总核对（v8 统一口径，修 v7 自相矛盾）：** 36+320+40+16+120+80+32+32 = **676**。Stage 2 的 40 张不计入 676 张 Stage 1 合计，触发换栈时另加，全任务上限 716 张；**失败重跑与蒙版迭代配额已含在 676 张之内，不再另加**——v7 一面写“最多 676 张”一面写“另预留 15%（约 100 张）”是自相矛盾，v8 以本口径为准，全文统一。

**耗时与费用单列（均为预估，非承诺，实际以云端实测为准）：**

* **环境搭建与模型下载：** 建 `/venv/py312` + 源码编译 `insightface==0.7.3` + 下载约 18–41 GB 模型，约 1.0–1.5 小时。

* **Stage 1 生成与打分：** 约 676 张（按单张 25 秒预估纯生成约 4.7 小时），加上换参数、盲比打分、备份，计划 **2–3 个工作日**（夜间 Stop 不计费）。

* **Stage 2 LoRA 训练（若触发）：** 训男 LoRA + 当前女 LoRA 两套，训练时间与显存**待核实**（预留 1.5–3 小时）。

* **费用预估：** 按约 \$0.24/小时（以 Vast 当天列表为准），纯生成 + 环境 + 训练约 **\$5–$10**（按上限 716 张计，预估区间，非成本承诺；实际以实测为准）。

## 6. 阶段 2：角色 LoRA（R7 量化 + 团队决策 (c)：男、女两个 LoRA 都训）

* **开工条件（与 §1.6 统一）：** (i) 触发 §5.1.6 换栈规则（Stage 1 男脸 <80 或 女脸 <80，即 §1.6 第 5–16 行）；或 (ii) Stage 1 已达标且用户确认进入阶段 2 固化角色资产。

* **双 LoRA 资产策略（修正 v5 错误）：**

  * **男 LoRA（永久锁定资产）：** 对应图 3 男主角，男主角永不更换，训一次、长期复用。

  * **当前女 LoRA（按档期资产）：** 对应图 2 当前女主角，当男/女任一在 Stage 1 未达 80 时同步训练，确保女脸失败同样被覆盖；**女主角更换时，作废旧女 LoRA，按同一流程重训新女 LoRA**，绝不把女角色烤进男 LoRA 或固定工作流。**女 LoRA 档期重训触发条件（v8 新增）：每次更换女参考图时触发；周期：换女即重训，同一档期内不重复训；验收：重训后叠加 FaceID 重测 10 张，按 §1.6 四条件（男脸 ≥80、女脸 ≥80、画风 ≥90、零串模 ≥8/10）全真才算通过，否则停机报用户。男 LoRA 永久锁定适用范围（v8 新增）：图 3 男主角全部场景与档期，训一次长期复用；男主角更换（用户已声明 99% 不变）时作废重训并报用户。**

* **训练集筛选标准（R7，量化阈值，均为可执行标准）：**

  1. **来源与数量：** 从 Stage 1 表现最好的路线中筛选 **15–20 张/人**（单 LoRA 最低样本量 **15 张**；不足 15 张时按 §12.3 补丁 1 补充：优先从 Stage 1 已生成的 676 张实验图中筛选，确需新生成时占用 Stage 2 的 40 张重测配额，全任务总生成张数严格不得超过 716 张；凑不齐 15 张合格图则该 LoRA 不开训、停机报用户，不得无限制生成）；

  2. **参考相似度门槛：** 入选图须同时满足：Muse 六维打分中**脸维得分 ≥75**（仅作训练集筛选阈值，**不是**交付关口；交付关口仍为脸中位数 ≥80），且该图**零串模**（脸未换边、发未串色、配饰未错位、无第三人）；脸维 <75 的图一律不得入库；

  3. **角度与场景多样性：** 必须覆盖至少 **2 种动作/场景**，且每人至少包含 **正面 ≥5 张、四分之三侧脸 ≥5 张**（其余 5–10 张可为侧脸/背身/动作帧），防止单角度过拟合；

  4. **人工筛选判定标准：** 每张入库训练图须经 Muse 逐张目测核验并记录清单，**通过标准四条全满足**：(a) 脸五官无畸变（眼、鼻、口数量与位置正常）；(b) 发色与服装配饰与参考图一致、无串色；(c) 无第三人、无背景文字残留；(d) 与参考图同人（Muse 盲比认得出）。任一条不满足即剔除，不补分。

* **训练与重测设置：** Kohya（N11，v26.0.0 自带 `sd-scripts` v0.11.1，先跑 1 次 LoRA smoke），rank 16–32，权重 0.6–0.8 起步；训完叠加 FaceID（0.7）重测 **40 张（单人 20 + 双人 10 + 换女 10，见 §5.4）**，按 §1.6 唯一二元决策表裁决。阶段 2 仅以 Apatero 95%（写真单人）为值得验证的依据，动漫双人无公开依据，结果以实测为准。

## 7. 验收线与六维评分表

### 7.1 三线

Muse 目测 6 维主线、机器分数辅线（永不作关口）、用户一票否决。

### 7.2 六维打分表（锁死，10 张口径）

| 维度 | 对标对象 | 评判要点 |
| ----- | ----- | ----- |
| 维 1：脸 A（女） | 图 2 女 | 脸型、五官比例、红眼、发线、眉眼间距（不看发长与服装） |
| 维 2：脸 B（男） | 图 3 男 | 脸型、五官比例、眉眼、轮廓（不看发长与服装） |
| 维 3：头发 | 图 2 + 图 3 | 发色（全白 vs 黑底白挑染）、发长、发髻/束发、发丝走向、是否串色 |
| 维 4：服装/配饰 | 图 2 + 图 3 | 蓝白裙/琵琶、白袍/黑肩甲/金流苏/黑腰带 |
| 维 5：画风 | 图 1 | 厚涂质感、暖光、青金宫殿、细节密度、笔触（不看脸像不像） |
| 维 6：姿势自由度 | 换姿势前后 | 换姿势后脸和服装的保持度、是否因 OpenPose 1.0 锁僵 |

* **0–100 锚点（低于终线的分数段仅作锚点描述，不作任何决策关口）：** 90–100 = 同一张脸 / 混入图 1 分不出；80–89 = 一眼认出，1–2 处小偏差；70–79 = 认得出但有明显偏差；50–69 = 靠服装头发才认出；30–49 = 仅 1–2 个特征对上；0–29 = 不是此人 / 换边 / 崩脸。

* **盲比纪律与算法：** 不看路线名/权重/seed/上轮分数，10 张打乱同会话打完；每维取 10 张中位数（第 5、6 名平均）并必填**差值栏**（离 80/90 差几分、差在哪维）。

* **串模一票否决：** 脸换边、头发串色、配饰错位、出现第三人，记 1 次串模且该图脸维直接记 0 分。

* **机器分数永不作关口的理由：** 原始 ArcFace 在妆容+动漫肖像上 TAR 仅 66.1%（AIFR，arXiv:2611.15764）；CLIP 与人类卡通评价相关性仅 0.20、DINOv2 仅 0.34、人类间 0.83（CHARIS，arXiv:2511.08087）；CLIP 对多主体身份崩塌不敏感（arXiv:2603.26078）。

### 7.3 唯一验收终线

**全文只保留一套终线：男脸中位数 ≥80 且 女脸中位数 ≥80 且 画风中位数 ≥90 且 双人零串模 ≥8/10。** 不再设任何低于终线的关口。每轮只给用户看最好 2–3 张。

### 7.4 第三人模糊兜底

沿用 v6 §7.4（仅边角背景可模糊，模糊后重打分；主体旁第三人必须重抽）。

## 8. 下载清单（MUST / LATER / DEFERRED）

沿用 v6 §8：

* **MUST-A（约 13–15 GB）+ MUST-B（约 5.2 GB）**，合计约 18–20 GB（四臂全加约 39–41 GB），含 `antelopev2` 与 `buffalo_l` 两套 InsightFace 模型包（antelopev2.zip 360,662,982 字节、buffalo_l.zip 288,621,354 字节，见 §1.4；下载后算 SHA256 记入 `/workspace/models-sha256.txt`）。

* **LATER：** 秋叶 v3.2 整合包 2.8 GB（只写 v3.2，不写未核实的 3.2.7 后缀），等新电脑到货后下；**秋叶包只作模型/节点来源，不直接用它跑**（见 §1.3）。

* **DEFERRED（约 63.7 GB 不下）：** Minimax H3、SD1.5 ControlNet、旧版本、放大模型。

* **节点清单：** 按 §4 N1–N11 commit 锁定表安装。

## 9. 分工与巡查

沿用 v6 §9：Muse 协调与盲比打分；豆包 Pro（`doubao-seed-2-1-pro-260915`）负责 Gate 1 第八次重审（流式调用，单次读取超时 300 秒）；Gemini 4 Neon（思考 High）负责 Gate 2 终审（不兼任起草）；用户只做授权与终验。

## 10. 仍未核实 / 风险清单（R8，全部标为待验证假设或风险预案）

沿用 v6 §10 全部 38 项未核实/风险项，并按 R8 与 v7 改动补充/明确以下 4 项（39–42）：
39\. **底模、权重、D1/D2 效果均为待验证假设：** Animagine 是否最贴近图 1、人物 0.75/风格 0.5 是否最优、D1/D2 能否零串模、显存卸载 1–3 级是否黑图或 OOM，均无先验保证，全部以云端实测为准。
40\. **成年人穿衣图与平台条款风险：** 未发现三底模、插件或 Vast.ai 因成年穿衣动漫图硬拦或封号的公开案例，但不保证不会触发审核；预案为随时备份生成图与工作流、输出不对外发布，遇提示即换主机或等本地新电脑跑。
41\. **InsightFace 模型包 SHA256、D4 的 PuLID Flux II 独立包地址：** 官方 release 页未公布 antelopev2/buffalo_l 的 SHA256，起草时无法编造，云端第 0 步下载后立即计算冻结（见 §1.4）；D4 包地址核实不了则跳过并写明原因。
42\. **动态蒙版自定义节点名：** 附件未提供，标为待验证，云端第 1 步冒烟确认；确认不可用则不现写代码，直接切 D2。
43\. **v8 起草前核实结果（见 §0.4）：** N1–N11 完整 40 位哈希、N10 HF LFS SHA256、sd-scripts 子模块 commit、1216×832 官方推荐尺寸来源均已核实；Python 3.12.10 安装包 SHA256 起草时未查到，下载后核对，不编造；VS 2022 Build Tools、CMake、CUDA Toolkit 的具体小版本号以安装后记录为准。

## 11. 未确认项（执行前逐项打勾）

Gate 1 第八次重审通过（不通过则停，不租卡、不下载）

Gate 2 终审（Gemini 4 Neon）通过

用户提供第一张新图场景/动作/表情文字与第二张女参考图

本地独立 py312 环境建好且秋叶包快照前后一致（见 §1.3）

云端第 0 步核实宿主机驱动 $\ge 580$、ComfyUI 核心 commit、N9 构建与 GPU 验收、模型 SHA256

云端第 1 步核实 `IPAdapterRegional`、动态蒙版节点、原生 BiRefNet、OpenPose 全参数预校验

D4 的 PuLID Flux II 独立包地址核实（核实不了则跳过并写明原因）

本地新电脑到货后完成 L-1～L-9 复核

## 12. Gate 1 第八次重审包（只送本节大纲 + 关键主张；本节即完整送审包）

* 送审人：豆包 Pro（`doubao-seed-2-1-pro-260915`），流式调用，单次读取超时 300 秒。
* **本节起草规则（v8 新增，针对连续三次同一类扣分）：§12.1 就是完整方案的压缩版，全文有的可执行内容必须一字不差地出现在 §12.1 里；起草后已由 Muse 对照全文逐项打勾核对（见本节末“§12.1 与全文逐项核对表”），遗漏一项不送审。**

### 12.1 送审大纲（完整版：全文可执行内容全部在此，Gate 1 只审本节 + §12.2）

* **目标与锁死项：** 图 1 画风 + 图 2 女（可换插槽）+ 图 3 男（永久锁死）；图 4 只对标（仅允许提取纯线条 OpenPose 骨架）。硬件 RTX 5070 Ti 16G，交付尺寸锁死 **1216×832 横图**（不做放大；1216×832 为 Animagine 官方 README §5 “Recommended Resolutions”横版 3:2 尺寸之一，另有 1152×896、1344×768、1536×640，训练分辨率为 1024×1024，来源 https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/README.md ）。成年人外观底线词全文只出现一行（见 §3.5，此处不重复该词）。

* **用户授权（最高优先级，v5/v6/v7 主张 13 已通过）：** 用户 2026-12-02 15:21 CST 原话：“**未达 80 就换栈或停，不降线。**”终线唯一：**男脸中位数 ≥80 且 女脸中位数 ≥80 且 画风中位数 ≥90 且 双人零串模 ≥8/10**。**全文删除所有低于终线的决策关口与分档**（低于终线的分数仅作打分锚点描述）。

* **Gate 3.4 书面决定（R1，用户亲口定，2026-12-02 01:35 Vancouver，原话）：“Gate 3.4 不作废，本地另搭独立 Python 3.12。”** v6 的废止声明全部作废。本地独立搭建 Python 3.12.10 虚拟环境，绕过秋叶启动器；秋叶包 v3.2 原封不动，只作模型/节点来源，不直接用它跑。

* **本地独立 py312 部署命令（R1，可执行，Windows PowerShell；与云端同一套步骤，同一版本号）：**
  ```
  # 1. 下载 Python 3.12.10：https://www.python.org/downloads/release/python-31210/ ，文件 python-3.12.10-amd64.exe
  #    安装包 SHA256 起草时未查到（见 §0.4(c)），下载后以发布页公布的 SHA256 校验，不符即停，不编造；安装时勾选 Add Python to PATH
  py -3.12 -m venv D:\AI_Tools\ComfyUI-py312\venv
  D:\AI_Tools\ComfyUI-py312\venv\Scripts\Activate.ps1
  python --version   # 验收输出 3.12.10
  # 2. 装 Torch（与云端同一条命令，版本以云端锁文件为准）：驱动 ≥580 装 cu130；仅当云端统一降级并写入锁文件时才装 cu128，本地不得单独降级，本地单独驱动不足即停机（见 §12.3 补丁 2）
  pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130
  python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"  # 验收：2.13.0+cu130 且 CUDA 可用
  # 3. 全依赖哈希锁文件：pip freeze > requirements-py312.lock；对锁文件内每个包 pip download --no-deps <包名>==<版本> 后
  #    用 certutil -hashfile <whl 文件> SHA256（Windows）/ sha256sum（Linux）逐个算哈希写入锁文件附表；
  #    本地与云端比对锁文件，所有包名、版本、SHA256 全部一致才可启动实验，任一不一致即停机报用户
  # 4. ComfyUI checkout 到 v0.30.2，commit dec5d9450a5290bcf63430409ea41018e67f41c3；再按 §4 锁定表 N1–N11 的完整 40 位 commit 逐个 checkout 并安装依赖
  ```
  **秋叶包快照执行方案（R1，可执行，PowerShell）：** 执行前在秋叶包根目录执行 `Get-ChildItem -Recurse -File | Select-Object FullName, Length, LastWriteTime | Export-Csv aki-v3.2-snapshot-before.csv -Encoding UTF8`，并对每个文件执行 `Get-FileHash -Algorithm SHA256` 写入 `aki-v3.2-snapshot-before-hashes.txt`；执行后重新快照为 `aki-v3.2-snapshot-after.csv` / `aki-v3.2-snapshot-after-hashes.txt`，逐项比对，**任何文件新增、修改、删除即判定“秋叶包被改动”，立即停机报用户**。诚实说明：秋叶官方从未公布 v3.2 的官方基线哈希列表，本方案的基线就是新电脑到货后首次做的这份快照，此后每次执行前后比对。另查秋叶启动器 exe 与 `python_embeded` 目录的修改时间、大小在执行前后一致，记入日志。
  **云端同步建 `/venv/py312`（Python 3.12.10 + Torch 2.13.0+cu130，驱动 ≥580；仅当云端统一降级并写入锁文件时退 Torch 2.10.0+cu128，本地按锁文件同步安装、不得单独降级，见 §12.3 补丁 2），保留 `/venv/main` 作回滚；云端执行步骤 0–7 见 §1.3（选机基线 → 停服务保回滚 → `uv python install 3.12.10` + `uv venv -p 3.12.10 /venv/py312` → 装 Torch → 装 ComfyUI 与节点 → InsightFace 生死关 → 改 Supervisor 指向 `/venv/py312/bin/python` → 冒烟冻结产出 `env-freeze-py312.txt` / `nodes-py312.txt` / `models-sha256.txt`）。跨端一致性由本地 L-1～L-9 复核，版本号一致不等于自动保证搬回无差异。**

* **本地回迁复核 L-1～L-9（R1，全文 §1.3 表原样搬入）：** L-1 独立 py312 环境与秋叶包快照（通过：独立 venv 可启动 ComfyUI；秋叶包执行前后快照逐项一致，启动器与 `python_embeded` 未改动；不过：快照不一致即停机报用户，不得继续）；L-2 模型文件（通过：按 §8 清单 + `models-sha256.txt` 逐项核对文件名、大小、SHA256；不过：SHA256 不符则重下单文件）；L-3 节点清单（通过：与云端 `nodes-py312.txt`（N1–N11 commit）逐项对照；不过：缺节点补装并重跑冒烟，装不上即停机报用户，仅 N8 允许用预先锁定的备选节点，见 §12.3 补丁 3）；L-4 工作流 JSON（通过：云端 `char_style_unify_sdxl_v8.json` 原样拖入本地独立环境，只改 Windows 模型路径，不改参数；不过：节点不认则核对节点版本，不私改工作流参数）；L-5 冒烟图（通过：本地独立环境跑 Animagine 纯文生图 Euler a、25 步、CFG 5、1216×832、batch 1；不过：失败则停下来抄日志报用户，不在本地升级 Python/Torch）；L-6 脸锁复核（通过：本地跑单人 FaceID 图，按 §7 打分与云端同组 10 张对比；不过：脸分掉 >10 分先查 L-7 与节点版本差）；L-7 InsightFace 本地状态（通过：在独立 py312 环境加载 `FaceAnalysis`（`buffalo_l` / `antelopev2`）测图 2/图 3 紧裁脸图，确认走 GPU；不过：认不出或异常则记录报用户，不现猜）；L-8 显存 / 卸载（通过：本地跑 1216×832 双人 D1，记录显存峰值与耗时；不过：OOM 按 §4 卸载梯子逐级加，以实际开关名为准，实测记录）；L-9 终图复现（通过：同 seed、同工作流、同提示词重出云端最优终图，按 §7 打分；不过：分差 >5 分先查参数/路径/版本差，仍不符记“本地复现失败”，云端图仍作交付候选）。执行时序：云端跑通且新电脑到货后执行，缺一项不算搬回成功。

* **节点锁定表 N1–N11（R5，完整 40 位哈希，起草时已核实，见 §0.4(a)）：** N1 ComfyUI-Manager `c9c5aef804c243cc104738c4bfbcf70788e62266`；N2 ComfyUI_IPAdapter_plus `a0f451a5113cf9becb0847b92884cb10cbdec0ef`；N3 comfyui_controlnet_aux `c2655d2970d810d8a3d71deed204cdf416b66132`；N4 ComfyUI_InstantID `72495e806bc2ab9c41581e15ccaa1bcf83c477e8`；N5 PuLID_ComfyUI `93e0c4c226b87b23c0009d671978bad0e77289ff`；N6 ComfyUI-Impact-Pack `d95fdd33b7cba61eda507405a2501da50ede5b79`（分支 `Main`）；N7 ComfyUI-KJNodes `a3e7a0ed74d89feaad635d11701a1901b74a0654`；N8 原生 BiRefNet 为主 / lldacing `5443a2aa16cfbd98bb2f7dcc8bdcb70439e08529` 为备（云端第 1 步冒烟核实原生节点，不可用则装备选，备选不可达则停机报用户）；N9 `insightface==0.7.3` 源码构建（sdist SHA256 已锁，见下）；N10 ControlNet Union SDXL 1.0 promax 模型文件（非 git commit）：HF LFS SHA256 `9fae2e50cb431bfcbe05822b59ec2228df545ef27f711dea8949e9f4ed9f7cdc`，文件 `diffusion_pytorch_model_promax.safetensors` 大小 2,513,342,408 字节；N11 kohya_ss v26.0.0 `45088f04af78e11cec5407ff4652ea3ed2c14422`，其内 `sd-scripts` 子模块 commit `6721028c79ee85a78b3a06dfd8954dae310a1cce`（云端第 0 步再核对一次，不一致即停；子模块初始化失败 → 停机报用户）。**ComfyUI 核心 commit 已锁：v0.30.2 `dec5d9450a5290bcf63430409ea41018e67f41c3`。**

* **InsightFace（R2，构建失败 = 任务直接终止）：** MediaPipe/YuNet 无 512 维 embedding，不存在 drop-in 替代品；移出未验证的 D-3 与临场诊断。源码构建 `insightface==0.7.3`（sdist SHA256 `f191f719612ebb37018f41936814500544cd0f86e6fcd676c023f354c668ddf7`，439,490 字节，PyPI URL https://files.pythonhosted.org/packages/0b/8d/0f4af90999ca96cf8cb846eb5ae27c5ef5b390f9c090dd19e4fa76364c13/insightface-0.7.3.tar.gz ），在 py312 环境内执行 `pip install --no-binary insightface insightface==0.7.3`。
  **模型包 URL 直接给出（R2，不写“见 §1.4”）：** `antelopev2.zip` = https://github.com/deepinsight/insightface/releases/download/v0.7/antelopev2.zip ，大小 360,662,982 字节；`buffalo_l.zip` = https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip ，大小 288,621,354 字节。官方 release 页未公布这两个 zip 的 SHA256（digest 字段为空），起草时无法编造；云端第 0 步下载后立即计算 SHA256 并冻结写入 `/workspace/models-sha256.txt`，同时核对解压后每个 onnx 文件名与清单一致、大小与 zip 尺寸一致；URL 不可达、尺寸不符或解压文件缺失即停。本地下载后必须与云端冻结的哈希比对一致才可使用，不一致立即停机。
  **Windows 本地构建依赖（R2，v8 新增）：** VS 2022 Build Tools（Microsoft C++ Build Tools，工作负载“使用 C++ 的桌面开发”，含 MSVC v143 编译器与 Windows 10/11 SDK）、CMake ≥3.26、CUDA Toolkit 13.0 开发包（与 cu130 配对；安装后记录实际版本，版本号以安装后为准，不编造）。安装后校验：`cl.exe` 可在命令行调用、`cmake --version` 输出版本号、`nvcc --version` 输出 CUDA 13.0；任一校验失败即停，不构建。Linux 云端另需 `cmake`、`g++` / `build-essential`、Python 头文件（`python3.12-dev`）；Python 依赖 `numpy==1.26.4`、`protobuf`、`cython`，先卸载 CPU 版 `onnxruntime` 再按 CUDA 配对装 `onnxruntime-gpu`（cu130 用 ≥1.27 的 CUDA 13 构建；cu128 用 `1.26.0`）。
  **三项硬验收（缺一不可）：** ① `python -c "import insightface; print(insightface.__version__)"` 输出 `0.7.3`；② `FaceAnalysis` 加载 `buffalo_l` 与 `antelopev2` 实际检出 `CUDAExecutionProvider`，并对图 2/图 3 紧裁脸图输出 512 维向量与置信度；③ B1/B2/B3 冒烟各 1 张走 GPU。**B1/B2/B3 冒烟验收标准（输入 / 预期输出 / 通过规则）：** 输入 = 图 2/图 3 紧裁脸图 + Animagine 底模 + 该路线默认权重（FaceID 0.7 / InstantID 0.8 / PuLID 0.7）；预期输出 = 对应节点加载成功、无报错、走 GPU、出 1 张 1216×832 单人图且脸框可检出；通过规则 = 三项同时满足（节点无报错、CUDA 可用、生成图脸框可检出且脸维 ≥50，冒烟只验通路、不验终线 80）；任一冒烟失败即任务直接终止。**构建失败则整个任务直接终止，不得带缺口开展实验，不得用 B0 冒充全栈。** 备选 `insightface==2.1` 仅作终止前的一次记录在案的尝试，API 兼容性待核实，未通过三项验收前不得写入定稿。

* **唯一二元决策表（R3，16 种组合全枚举，表与伪代码逐行等价）：** 四个二元条件 M（男脸 ≥80）、F（女脸 ≥80）、S（画风 ≥90）、Z（零串模 ≥8/10）。处置代号：A 提请用户确认为终线；B 优先迭代动态蒙版 / 双人隔离策略（最多 2 轮），不得进 Stage 2；C 进入 Stage 2（男、女 LoRA 都训 + FaceID）重测 10 张；D 停下来报用户；E 停下来报用户（画风缺口）。

  | # | M | F | S | Z | 处置 |
  | ----- | ----- | ----- | ----- | ----- | ----- |
  | 1 | 真 | 真 | 真 | 真 | **A** 提请用户确认为终线 |
  | 2 | 真 | 真 | 真 | 假 | **B** 优先迭代动态蒙版 / 双人隔离策略（最多 2 轮），2 轮后 Z 转真 → A，仍假 → D；不得进 Stage 2 |
  | 3 | 真 | 真 | 假 | 真 | **E** 停下来报用户（画风缺口） |
  | 4 | 真 | 真 | 假 | 假 | **B** 先迭代动态蒙版 / 双人隔离策略（最多 2 轮）；2 轮后 Z 转真且 S 转真 → A，Z 转真 S 仍假 → E（停下来报用户（画风缺口）），Z 仍假 → D；不得进 Stage 2 |
  | 5 | 真 | 假 | 真 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 6 | 真 | 假 | 真 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 7 | 真 | 假 | 假 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 8 | 真 | 假 | 假 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 9 | 假 | 真 | 真 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 10 | 假 | 真 | 真 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 11 | 假 | 真 | 假 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 12 | 假 | 真 | 假 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 13 | 假 | 假 | 真 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 14 | 假 | 假 | 真 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 15 | 假 | 假 | 假 | 真 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |
  | 16 | 假 | 假 | 假 | 假 | **C** 进入 Stage 2 重测 10 张；重测四条件全真 → A，否则 → D |

  **可执行决策伪代码（与上表逐行等价，§1.6 完整版原样贴入）：**
  ```
  # 前置条件（§1.4）：InsightFace 确定性构建失败 → 任务直接终止，不进入下表
  if insightface_build_failed:
      terminate_task_and_report_user()  # 不记"环境失败，未测"继续跑，不以 B0 冒充全栈
  # 四个二元条件取自阶段 1 最好那条路线的实测中位数 / 计数
  M = (male_face_median >= 80)
  F = (female_face_median >= 80)
  S = (style_median >= 90)
  Z = (zero_bleed_count >= 8)  # 10 张中零串模张数
  if M and F and S and Z:  # 第 1 行
      propose_user_confirm_final_line(80, 90)  # A
  elif M and F and S and not Z:  # 第 2 行
      iterate_mask_isolation(max_rounds=2)  # B，不得进 Stage 2
      if zero_bleed_count >= 8:
          propose_user_confirm_final_line(80, 90)  # A
      else:
          halt_and_report_user_full_log()  # D，不降线
  elif M and F and not S and Z:  # 第 3 行
      halt_and_report_user_style_gap(style_median)  # E，停机
  elif M and F and not S and not Z:  # 第 4 行
      iterate_mask_isolation(max_rounds=2)  # B，不得进 Stage 2
      if zero_bleed_count >= 8 and style_median >= 90:
          propose_user_confirm_final_line(80, 90)  # A
      elif zero_bleed_count >= 8:
          halt_and_report_user_style_gap(style_median)  # E，停机
      else:
          halt_and_report_user_full_log()  # D，不降线
  else:  # 第 5–16 行：not M or not F
      enter_stage2_lora_plus_faceid(train_male_lora=True, train_female_lora=True)  # C
      retest_10_images()
      if stage2_M and stage2_F and stage2_S and stage2_Z:
          propose_user_confirm_final_line(80, 90)  # A
      else:
          halt_and_report_user_full_log()  # D，不降线
  ```
  **等价性自查：** 第 1 行 → 第一分支；第 2 行 → 第二分支（含 2 轮后 Z 转真 → A、仍假 → D）；第 3 行 → 第三分支（E，停机）；第 4 行 → 第四分支（含 Z 转真且 S 转真 → A、Z 转真 S 仍假 → E（停机）、Z 仍假 → D）；第 5–16 行 → `else` 分支（任一脸假即进 Stage 2，重测四条件全真 → A，否则 → D）。16 行无一遗漏，无规则空白；迭代上限一律最多 2 轮（B）或 1 次 Stage 2 重测（C），无无限制消耗。**B 迭代配额：每轮 ≤10 张，从双人正式组 120 张中出，计入 676 张上限之内，不另加。**

* **六维评分可执行规则（R3）：** 维 1 脸 A（对图 2）、维 2 脸 B（对图 3）、维 3 头发、维 4 服装/配饰、维 5 画风（对图 1）、维 6 姿势自由度。**0–100 锚点：** 90–100 = 同一张脸 / 混入图 1 分不出；80–89 = 一眼认出，1–2 处小偏差；70–79 = 认得出但有明显偏差；50–69 = 靠服装头发才认出；30–49 = 仅 1–2 个特征对上；0–29 = 不是此人 / 换边 / 崩脸。**盲比流程：** 打分人 Muse，不看路线名/权重/seed/上轮分数，10 张打乱同会话打完；**中位数计算：** 每维取 10 张分数的中位数（第 5、6 名平均），并必填差值栏（离 80/90 差几分、差在哪维）。**串模一票否决：** 脸换边、头发串色、配饰错位、出现第三人，记 1 次串模且该图脸维直接记 0 分。机器分数（ArcFace / CLIP / DINOv2）仅作参考，永不作关口（AIFR 66.1% https://arxiv.org/html/2611.15764v2 ；CHARIS CLIP 0.20 / DINOv2 0.34 https://arxiv.org/pdf/2511.08087 ；CLIP 换脸不敏感 https://arxiv.org/html/2603.26078 ）。

* **双人 D1/D2（R4，含 D2 自身预校验与 D3 定义）：** OpenPose 硬约束 1.0（start 0.0，end 1.0），裸生成降格为非关口诊断，唯一关口预校验必须加载全量正式参数（同底模、同步数、同 CFG、同 seed、同 IPAdapter-Plus 0.6–0.7、同 FaceID 0.6–0.7、同风格分支 0.5、同 OpenPose 1.0、同动态蒙版），跑完 1 张全量采样后校验：(a) 确为 2 人；(b) 女头中心在画面中线 x=608 左侧、男头中心在中线右侧；(c) 两人身体 bbox 重叠面积 ≤10%（以较小 box 为分母）；(d) 无第三人；(e) 两张脸 bbox 未超出各自对应的动态蒙版，且两人动态蒙版重叠面积 ≤10%。D1 预校验失败不消耗 D1 的 10 张、直接跑 D2（10 张）；D1 通过则 D1/D2 各跑 10 张并行取优。D2 先构图冻结，再跑 **D2 自身预校验**（1 张，计入 676 张之内的 16 张预校验配额，不计入 D2 的 10 张正式组；校验 2 人、无第三人、左右位置、身体重叠 ≤10%、四类蒙版布尔差集后零重叠、脸框在蒙版内、`SetLatentNoiseMask` 锁定生效（蒙版外像素差 ≤1/255 抽查）），两轮不过则不消耗 D2 的 10 张、直接跑 D3；D1、D2 双双前置不成立 → 停机报用户。**D3 定义：并排备用（定格男、补画女），10 张。**
  **动态蒙版分部位外扩参数（写死，分母已定义）：头顶向上外扩量 = 脸框 bbox 高度 × 15%；脚底向下外扩量 = 踝关节至头顶可见高度 × 10%；左右外扩量 = max(肩宽, 髋宽) × 15%。** 绑定关键点：脸框（含鼻/眼/耳）、颈、左/右肩、左/右肘、左/右腕、左/右髋、左/右膝、左/右踝；两种姿势切换时重新提取 DWPose JSON 并重算多边形蒙版，均须重新通过唯一关口预校验。**D2 四类蒙版优先级脸部 > 头发 > 配饰 > 服装，做布尔差集（高优先级从低优先级中扣除，确保零重叠）；布尔差集补全规则：差集后若某类待重绘区域出现未覆盖像素（洞），以该类原始蒙版减去已扣区域的差集补回，优先级仍按脸部 > 头发 > 配饰 > 服装，补后重验零重叠，补后仍有洞 → 停机报用户；重绘顺序固定为服装 → 配饰 → 头发 → 脸部**；每次只重绘单人单类蒙版，蒙版外像素通过 **`SetLatentNoiseMask`（N7）** 全程锁定，另一人全程在蒙版外；最后统一跑一遍 FaceDetailer。**N7 绑定参数：** `SetLatentNoiseMask`（ComfyUI-KJNodes）输入 latent + mask；mask 先二值化（阈值 0.5），再接 FeatherMask 羽化 8 px（起点假设）；节点实际参数名云端第 1 步冒烟核实，参数名不符即停机报用户，不现编节点参数。**去噪起点扫表规则：** D2 每类蒙版去噪起点 0.4–0.5，扫 0.4 / 0.45 / 0.5 三档，以脸维中位数定最终值；扫表张数计入 §5.4 第 1 行 36 张扫表配额之内。双人方法来源：漫剧、Apatero、Latent Couple（见 §13）。

* **样本量与成本（R6，统一口径）：** Stage 1 拆解合计最多 676 张（扫表 36 + 单人 320 + A-control 40 + 预校验最多 16 + 双人 120 + 换女 80 + D4/D5 32 + R1/R2 32），多维口径为路线 × 底模臂 × 权重组合 × 姿势 × D1/D2 × 预校验 × R1/R2；Stage 2 若触发加 **40 张（单人 20 + 双人 10 + 换女 10）**；**全任务上限 676 + 40 = 716 张；15% 重跑与蒙版迭代 2 轮配额已含在 676 张之内（B 迭代每轮 ≤10 张，从双人正式组 120 张中出），超出 676 张即停机报用户，不得另加。** 环境/下载 1–1.5 小时、生成打分 2–3 工作日、训练 1.5–3 小时，费用预估 $5–$10（按上限 716 张计，预估区间，非成本承诺）。

* **Stage 2 训练量化标准（R7，全文 §6 原样搬入）：** 开工条件：(i) 触发 §5.1.6 换栈规则（Stage 1 男脸 <80 或 女脸 <80，即 §1.6 第 5–16 行）；或 (ii) Stage 1 已达标且用户确认进入阶段 2 固化角色资产。**男 LoRA（永久锁定资产）：** 图 3 男主角，训一次、长期复用，适用范围为全部场景与档期；男主角更换（用户已声明 99% 不变）时作废重训并报用户。**当前女 LoRA（按档期资产）：** 图 2 当前女主角，男/女任一在 Stage 1 未达 80 时同步训练；**女 LoRA 档期重训触发条件：每次更换女参考图时触发；周期：换女即重训，同一档期内不重复训；验收：重训后叠加 FaceID 重测 10 张，按 §1.6 四条件全真才算通过，否则停机报用户。** 训练集筛选：来源 Stage 1 最好路线，15–20 张/人（单 LoRA 最低 15 张；不足 15 张时按 §12.3 补丁 1 补充：优先从 676 张里筛，不够占 Stage 2 的 40 张，全任务 ≤716 张，凑不齐则该 LoRA 不开训、停机报用户）；入选图须同时满足脸维 ≥75（仅作训练集筛选阈值，不是交付关口）且零串模；角度覆盖至少 2 种动作/场景，每人正面 ≥5 张、四分之三侧脸 ≥5 张；**人工筛选四条标准（全满足才入库）：**(a) 脸五官无畸变（眼、鼻、口数量与位置正常）；(b) 发色与服装配饰与参考图一致、无串色；(c) 无第三人、无背景文字残留；(d) 与参考图同人（Muse 盲比认得出）。任一条不满足即剔除，不补分。训练：Kohya（N11，v26.0.0 自带 `sd-scripts` v0.11.1，先跑 1 次 LoRA smoke），rank 16–32，权重 0.6–0.8 起步；训完叠加 FaceID（0.7）重测 40 张（单人 20 + 双人 10 + 换女 10），按 §1.6 唯一二元决策表裁决。原始训练图不足时的处置：必须停机请用户补充，不得使用未授权网图。

* **80 分依据（诚实披露，v5/v6/v7 主张 14 已通过）：** 仅 Apatero 叠加栈 95%（https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ，写真单人、0–3 人眼量表）说明 Stage 2 值得验证；Apatero 动漫三层栈 80–90%（https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ）仅作方向性引用；双人无数字依据，待实测。

* **显存卸载兜底（R8，待验证假设，仅 OOM 启用）：** 触发阈值 OOM 或显存峰值 ≥15 GB；梯子 0→3 级（1 级 VAE 卸载、2 级 `--lowvram`、3 级 `--lowvram` + `--novram`）；各级省显存/降速/是否黑图均待云端实测，`--novram` 仍失败或黑图则停机报用户。

* **平台风险（R8）：** 成年人穿衣图与平台条款风险：未发现三底模、插件或 Vast.ai 因成年穿衣动漫图硬拦或封号的公开案例，但不保证不会触发审核；预案为随时备份生成图与工作流、输出不对外发布，遇提示即换主机或等本地新电脑跑。

**§12.1 与全文逐项核对表（起草后已由 Muse 对照全文打勾；遗漏一项不送审）：**

| 核对项 | 全文出处 | §12.1 是否已含 |
| ----- | ----- | ----- |
| Gate 3.4 用户书面决定原话 | §0.2 | ✓ 原样引用 |
| 本地 py312 部署命令 + Torch 跨端对齐 + 锁文件比对 | §1.3 | ✓ 命令原样贴入 |
| 秋叶包快照执行方案（命令 + 基线诚实说明） | §1.3 | ✓ 命令与说明原样贴入 |
| L-1～L-9 表（通过标准 + 不过怎么办） | §1.3 | ✓ 整张表贴入 |
| N1–N11 完整 40 位哈希 + N10 HF LFS SHA256 + sd-scripts 子模块 commit | §0.4(a) / §4 | ✓ 全部贴入 |
| InsightFace 模型包 URL + 大小（直接给出） | §1.4 | ✓ 两条 URL 直接给出 |
| Windows 本地构建依赖 + 校验方法 | §1.4 | ✓ 已贴入 |
| B1/B2/B3 冒烟验收标准（输入/预期/通过规则） | §1.4 | ✓ 已贴入 |
| 16 行决策表全枚举 | §1.6 | ✓ 16 行全贴 |
| 可执行伪代码全文 | §1.6 | ✓ 完整版原样贴入 |
| 第 4 行“停机”两个字 | §1.6（E 定义） | ✓ 已补回，与第 3 行同一代号 E |
| 六维评分锚点 + 盲比流程 + 中位数计算 + 串模否决 | §7 | ✓ 已贴入 |
| 蒙版外扩分母定义 | §1.2 | ✓ 已贴入 |
| D3 定义 | §5.3 | ✓ 已贴入 |
| D2 预校验配额归属（计入 676 内 16 张） | §1.2 / §5.3 | ✓ 已改写贴入 |
| 布尔差集补全规则 + N7 绑定参数 + 去噪扫表规则 | §1.2 | ✓ 已贴入 |
| 676 统一口径（15% 与 B 迭代已含在内，上限 716） | §5.4 | ✓ 已贴入 |
| Stage 2 训练量化标准（脸维 ≥75、≥15 张、角度、四条人工标准、男女 LoRA 触发/周期/验收） | §6 | ✓ 已贴入 |
| 1216×832 官方推荐尺寸来源 | §0.4(b) / §3.1 | ✓ 来源链接已贴入 |

### 12.2 关键论点清单（14 条，R8 已改写为待验证假设）

| # | 关键主张（v7 修正措辞） | v7 依据与核对要点 |
| ----- | ----- | ----- |
| 1 | Animagine 作为主底模候选（待验证假设，由四臂实测决定） | **1216×832 为 Animagine 官方 README §5 “Recommended Resolutions”横版 3:2 尺寸之一**（另有 1152×896、1344×768、1536×640；训练分辨率为 1024×1024），来源 https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/README.md ；是否最贴近图 1 由 §5.2 四臂同 seed 实测回答 |
| 2 | 人物 0.75 + 风格 0.5 作为扫表起点（待验证假设） | 无同场景调参依据，由 §5.1 主底模 36 张扫表实测确定起点 |
| 3 | Stage 1（每组 10 张、至少 2 种动作/场景）测量当前条件下的实测表现，Stage 2 再训双 LoRA；**总上限 676 张（Stage 1）+ 40 张（Stage 2，若触发）= 716 张；15% 重跑与蒙版迭代 2 轮配额已含在 676 张之内，超出即停** | 删去“真实天花板”表述；676 张加总 36+320+40+16+120+80+32+32，多维口径已拆清；v7“另预留 15%”与“最多 676 张”的自相矛盾已统一口径（R6） |
| 4 | 单图直训 LoRA 只作一次对照实验，不作主路线 | 缺乏多视角（v5 已通过） |
| 5 | OpenPose 1.0 硬约束 + 全参数唯一关口预校验 + 全身关键点动态蒙版作为 D1 待验证路线；D2 并行对照，D2 自带预校验 | 修复预校验冲突与 D1/D2 流程冲突（R4）；补全腕/颈关键点与分部位外扩参数，**分母已定义：头顶 = 脸框高度 × 15%、脚底 = 踝关节至头顶可见高度 × 10%、左右 = max(肩宽, 髋宽) × 15%**；D3 定义（定格男、补画女，10 张）已写入 §12.1；D2 预校验配额归属已改写为计入 676 之内的 16 张预校验配额；效果待实测 |
| 6 | D2 四类独立蒙版（服装→配饰→头发→脸部）作为串模隔离待验证路线 | 补全优先级脸部 > 头发 > 配饰 > 服装的布尔差集、重绘顺序与 `SetLatentNoiseMask`（N7）锁定（R4）；**布尔差集补全规则、N7 绑定参数（二值化阈值 0.5 + FeatherMask 羽化 8 px 起点假设，实际参数名云端第 1 步冒烟核实）、去噪起点扫表规则（0.4/0.45/0.5 三档，以脸维中位数定最终值）已写入 §12.1**；去噪 0.4–0.5 为起点假设，待实测 |
| 7 | Gate 3.4 不作废：本地独立搭建 Python 3.12 虚拟环境（绕过秋叶启动器，秋叶包原封不动，只作来源），云端同步建 `/venv/py312` 对齐 + N1–N11 commit 锁定 + L-1～L-9 本地复核 | 用户 2026-12-02 01:35 Vancouver 书面决定原话（R1）；**本地 py312 部署命令、Torch 跨端对齐规则、全依赖哈希锁文件比对、秋叶包快照执行命令、L-1～L-9 整张表已全部写入 §12.1**；ComfyUI 核心 commit `dec5d9450a5290bcf63430409ea41018e67f41c3` 已锁；**N1–N11 完整 40 位哈希、N10 HF LFS SHA256、sd-scripts 子模块 commit `6721028c79ee85a78b3a06dfd8954dae310a1cce` 起草时已核实（§0.4(a)），无未锁项** |
| 8 | InsightFace 无 drop-in 替代品；采用确定性源码构建 0.7.3 + 预下载校验模型包；构建失败 = 任务直接终止 | **antelopev2/buffalo_l 两条官方 URL + 大小已直接写入 §12.1，不写“见 §1.4”**；sdist SHA256 已在起草时核实锁定（R2）；模型包 SHA256 因官方未公布、云端第 0 步下载后立即计算冻结，分歧已如实写明，不编造哈希；**Windows 本地构建依赖（VS 2022 Build Tools、CMake、CUDA Toolkit 13.0）与 B1/B2/B3 冒烟验收标准（输入/预期/通过规则）已写入 §12.1**；不打 0 分，不宣称通过，不以 B0 冒充全栈 |
| 9 | 1216×832 交付 + R1/R2 同尺寸对照 | 用户锁死（v5 已通过） |
| 10 | 唯一二元决策表（脸 ≥80 且 画风 ≥90 且 零串模 ≥8/10，16 种组合全枚举，表与伪代码逐行等价）+ 六维盲比打分可执行 | 删除所有低于终线的决策关口，统一画风 90 与换栈触发条件；补全第 2、4 行（双脸达标、零串模不足 → 迭代蒙版/隔离，不得进 Stage 2）；**§1.6 完整版伪代码原样贴入 §12.1，第 4 行“停机”两个字已补回（Z 转真 S 仍假 → E（停下来报用户（画风缺口）），与第 3 行同一处置代号 E）；第 5–16 行已逐行枚举，不再归类；六维评分锚点、盲比流程、中位数计算、串模否决已写入 §12.1**（R3） |
| 11 | 显存卸载梯子（0→3 级）作为 OOM 待验证兜底预案 | 仅 OOM 启用，不编造省显存/降速数据，黑图或 `--novram` 失败即停机报用户（R8） |
| 12 | 成年人外观底线词全文只出现一行，平台条款按风险与预案处理 | 不宣称“无硬拦”；未见封号案例不等于零风险，预案为随时备份、不对外发布、遇提示换机或回本地（R8） |
| 13 | 未达 80 就换栈或停，不降线（用户授权） | 用户 2026-12-02 15:21 原话（v5/v6 已通过） |
| 14 | 仅 Stage 2 的 LoRA（男+女）+ FaceID 叠加栈有公开方向性依据指向 80，值得验证 | Apatero 95% 仅限写真单人（v5/v6 已通过）；男/女 LoRA 都训，覆盖双脸失败点；**训练集筛选量化标准（脸维 ≥75 入库、单 LoRA 最低 15 张、正面 ≥5 + 四分之三侧脸 ≥5、人工四条判定标准）与男 LoRA 永久锁定适用范围、女 LoRA 档期重训触发条件/周期/验收已全部写入 §12.1**（R7） |

## 12.3 Gate 1 通过后小修补（2026-12-02，Gate 1 v8 PASS 后补，不用再送 Gate 1）

本节是 Gate 1 第八次重审报告（`comfyui-task-01-gate1-review-v8.md`）§3 四项补全建议的执行记录。只做这四项小修补，不改方案方向、不改终线、不改 Gate 3.4、不另建 v9。正文与 §12.1 中与本节矛盾的原句已同步改掉，改了哪句见每条末尾的“同步改动”。

### 补丁 1 — 训练集不足 15 张时补充生成图的配额（对应 Gate 1 v8 反对 1，主张 3、14）

1. **优先从已生成的图里筛。** 单 LoRA 训练集不足 15 张合格图时，先从 Stage 1 已生成的 676 张实验图中按 §6 筛选标准（脸维 ≥75、零串模、角度覆盖、人工四条标准）重新筛选，筛出的图直接入库，不新生成。
2. **确需新生成时，占用 Stage 2 的 40 张配额。** 筛完仍不足 15 张，才允许新生成多角度补充图，补充图与 Stage 2 重测图**共用同一 40 张池子**（不是另加 40 张）：补充图用掉 N 张后，Stage 2 重测图只剩 40−N 张；重测因此不足 40 张时，按实际可用张数执行并在重测报告里写明缺口，不得另加张数补回。男、女两个 LoRA 的补充图共用这同一 40 张池子，先到先得，用完即止。
3. **硬上限不变。** 全任务总生成张数严格不得超过 **716 张**（676 + 40）。补充图计入 716，超出即停。
4. **凑不齐就停机。** 补充后仍凑不齐 15 张合格图，该 LoRA 不开训、**停机报用户**，不得无限制生成。
5. **与“请用户补原始图”不冲突。** §6 / §12.1 原句“原始训练图不足时的处置：必须停机请用户补充，不得使用未授权网图”指的是**用户另给的原始参考素材**（例如真正换女测试用的第二张女参考图），不是本补丁的生成补充图：生成补充图走本补丁的配额规则；用户原始素材仍须用户给，不得用未授权网图顶替。

**同步改动：** §6 第 1 条、§12.1 Stage 2 训练量化标准中的“不足 15 张时补充多角度生成图补到 15 张”两句，均改为“按 §12.3 补丁 1 补充”。

### 补丁 2 — Torch 跨端版本规则（对应 Gate 1 v8 反对 2，主张 7）

1. **唯一标准是云端锁文件。** Torch 版本以云端冻结的锁文件（`requirements-py312.lock`，云端第 7 步产出）为准，云端、本地均按锁文件安装同一版本。
2. **只有云端统一降级，本地才能同步降级。** 仅当云端宿主机驱动 <580、云端统一降级为 Torch 2.10.0+cu128 并把该版本写入锁文件时，本地才可同步安装锁文件里的 cu128 版本；该版本差异只与原计划 cu130 相比，记入执行日志作版本记录，**不构成跨端差异豁免**。
3. **本地不得单独降级。** 本地单独驱动不足、无法匹配云端锁文件版本时，**直接停机报用户**，不得单独降级、不得用“标注分歧”绕过。原“标注分歧”表述删除（歧义）。
4. 降级后 Stage 1 全部基线在该（云端已冻结的）环境重测。

**同步改动：** §1.3“降级备案（唯一允许）”整段、云端执行步骤 3、§12.1 装 Torch 注释行、§12.1 云端同步建 `/venv/py312` 句，四处原“驱动不足按降级备案装 cu128 并标注分歧”均改为本补丁规则。

### 补丁 3 — L-3 备用节点适用范围（对应 Gate 1 v8 反对 3，主张 7）

1. **仅 N8 允许用预先锁定的备选节点。** N8（BiRefNet 抠图）主节点为 ComfyUI 原生 BiRefNet，备选为 lldacing `5443a2aa16cfbd98bb2f7dcc8bdcb70439e08529`（完整 40 位哈希已锁，见 §4）；原生节点云端第 1 步冒烟不可用时才装备选，备选仓库不可达 → 停机报用户。
2. **其余节点一律无备选。** N1–N7、N9–N11 安装失败，**直接停机报用户**，不得临场使用任何未预先锁定哈希的备用节点，不得现找、现换、现装未审计节点。
3. **新增备选的唯一途径。** 若执行中确实需要新增备选节点，必须先锁完整 40 位哈希、更新本方案送审包（§12.1），再执行；未更新送审包的备选一律视为未锁定，不得使用。

**同步改动：** §1.3 L-3 行、§12.1 L-3 行，两处原“装不上则记录并用已核实备用节点”均改为本补丁规则。

### 补丁 4 — 预校验配额分配口径（对应 Gate 1 v8 §3 可选优化第 4 条，主张 5）

1. **预校验 16 张的构成与归属。** 预校验总配额硬上限 **16 张，计入 676 张之内，不另加**。构成：4 臂 × 2 姿势 × 2 张（每臂每姿势 D1 预校验 1 张 + D2 预校验 1 张），即 §5.4 第 4 行“最多 16 张”。D1、D2 各自“最多调 2 轮”是在该 16 张配额内调整重跑，重跑图同样计入 16 张；配额用完仍不过，即按 §1.2 原处置切路线（D1 不过切 D2、D2 两轮不过切 D3、双双不成立停机），不得另加。
2. **预校验不计入正式组。** 预校验的 16 张不计入 D1/D2 各 10 张的正式组，也不计入 Stage 2 的 40 张；正式组与重测组的张数口径不变。
3. **本地回迁复核图的口径（新增明确，原方案未写）。** 本地 L-1～L-9 复核生成的图**不计入 676/716**：676/716 是云端 GPU 生成张数的硬上限，本地复核在用户新电脑到货后、用本地显卡跑，费用与云端无关。本地复核图另计，最多 13 张（L-5 冒烟 1 张 + L-6 脸锁复核 10 张 + L-8 双人 D1 1 张 + L-9 终图复现 1 张），逐张记入本地执行日志，不混入云端 676/716 的账。

## 13. 来源

* Gate 1 评审报告：`comfyui-task-01-gate1-review.md`（v1）、`v2`、`v3`、`v4`、`comfyui-task-01-gate1-review-v5.md`（v5 KILL）、`comfyui-task-01-gate1-review-v6.md`（v6 KILL，R1–R8 来源）

* 验证备忘录：`comfyui-task-01-v5-verification.md`（InsightFace/MediaPipe/YuNet、Python 对齐、N1–N11 commit hash）

* 脸 80 依据核查：`comfyui-task-01-face80-evidence.md`

* 专项备忘与平行方案：`issue1`～`issue5`、`pony-parallel.md`、`wai-noobai-parallel.md`、`restrictions-adult.md`、`ruic-pose-atlas-reference.md`（仅参考，未进主方案）

* 秋叶 v3.2 三元组：https://developer.aliyun.com/article/1765587 ；B 站：https://space.bilibili.com/12566101 ；夸克：https://pan.quark.cn/s/64b808baa960

* 双人方法：漫剧 https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html ；Apatero https://www.apatero.com/blog/multi-character-scenes-two-locked-identities ；Latent Couple https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807

* 80 分依据：Apatero 叠加 95% https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ；Apatero 动漫三层栈 https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ；bootstrap https://locallyuncensored.com/blog/character-lora-training-local.html

* 环境与依赖：ComfyUI 系统要求 https://docs.comfy.org/installation/system_requirements ；Vast base-image https://github.com/vast-ai/base-image/blob/HEAD/README.md ；InsightFace PyPI https://pypi.org/project/insightface/ ；Gourieff #90 https://github.com/Gourieff/ComfyUI-ReActor/discussions/90 ；N1–N11 仓库 URL 见 §4 表；InsightFace 模型包 GitHub release v0.7 https://github.com/deepinsight/insightface/releases/tag/v0.7 ；ComfyUI v0.30.2 tag https://github.com/comfyanonymous/ComfyUI/releases/tag/v0.30.2

* 机器评分局限：AIFR https://arxiv.org/html/2611.15764v2 ；CHARIS https://arxiv.org/pdf/2511.08087 ；CLIP 多主体 https://arxiv.org/html/2603.26078

* v8 起草前核实：Animagine 官方 README §5 Recommended Resolutions https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/README.md ；N1–N11 完整哈希核实方法为 GitHub API `repos/{repo}/commits/{short}`、commit `.patch` 首行 `From <40 位>`、sd-scripts 子模块用 `git fetch` 指定 commit 后 `git ls-tree`（2026-12-02 起草时执行）；N10 文件哈希与大小来自 HF API `https://huggingface.co/api/models/xinsir/controlnet-union-sdxl-1.0/tree/main`（LFS oid 即 SHA256）
