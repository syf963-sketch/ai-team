# ComfyUI 任务 01 — 新执行方案 v6（Gate 1 v5 KILL 后第五次重启）

* 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」

* 日期：2026-12-02（温哥华 2026-12-01 晚）；本文件在 Gate 1 v5 重审 KILL 后整体重做生成

* 状态：**重启方案 v6，待 Gate 1 第六次重审。未通过、未租卡、未下载、未出图。今天只做文字方案。**

* 旧方案：`comfyui-task-01-final-plan.md`（v1，KILL 作废）；`comfyui-task-01-final-plan-v2.md`（v2，KILL 作废）；`comfyui-task-01-final-plan-v3.md`（v3，KILL 作废）；`comfyui-task-01-final-plan-v4.md`（v4，KILL 作废）；`comfyui-task-01-final-plan-v5.md`（v5，KILL 作废）。**五个旧文件都不改、不覆盖，只作对照。** 冲突时一律以 v6 为准。

* **Gemini 模型铁律（用户 2026-12-02 13:30 CST）：** 凡是 Gemini 网页版（Google AI Pro 订阅池）做的规划 / Gate 2 终审，必须手动选 **Gemini 4 Neon**（带 “New” 标志的最新模型），思考 High，绝不用 Auto、绝不用 Hydrogen。每次开新对话前先确认选择器上是 Neon。

* 用户仍欠的两样东西（本方案不编造，等用户给）：(1) 第一张新图的场景 / 动作 / 表情文字（测试一律先用图 4 宫殿大厅并排站立当占位场景）；(2) 第二张女参考图（真正换女测试用；目前没有，换女测试先用图 2 女的不同姿势当代理，只测流程，不冒充新女角色已定）。

## 0. 用户授权与 v6 改动日志（最高优先级）

### 0.1 用户授权原话

**用户 2026-12-02 15:21 CST 补完整授权，原话：“未达 80 就换栈或停，不降线。”**

本条授权为本方案最高优先级事实（已在 Gate 1 v5 评审主张 13 中获审稿人通过）：

1. **脸 80 / 画风 90 是唯一目标值，阶段 1 先测。** 测完之前，任何路线均不得宣称“能到 80”或“到不了 80”。

2. **未达 80 的决策边界写死，不留模糊空间：实测脸 <80，团队必须换栈或停。** 具体走 §5.1.6 换栈规则：阶段 1 全部技术栈都未达 80 时，先试阶段 2 的 LoRA+FaceID 叠加栈；再不行就停。**绝不降线**——无 70 分保底，无 75–79 / 70–74 分档，且**全文已删除所有单人/双人 ≥70 的继续或交付关口**（70–79 仅保留作打分锚点描述）。

3. **改终线的只有用户一个人，团队无权自己改。** 依据核查结论（`comfyui-task-01-face80-evidence.md`：无公开可复现依据证明“动漫厚涂 + 双人同框 + FaceID/InstantID/PuLID + SDXL/Illustrious”完整场景下脸能稳定 ≥80%）用户已知情，本方案以此为前提设计测量实验。

### 0.2 Gate 条件 3.4 废止声明（SUPERSEDED）

**团队已定决策（不再讨论）：原 Gate 1 v4 重做条件 3.4（“本地独立搭建 Python 3.12 环境”）已正式废止（SUPERSEDED）。**

* **废止理由：** (1) 用户明确要求使用已下载的官方秋叶整合包（v3.2，Python 3.13.11 + Torch 2.13.0+cu130 + ComfyUI v0.30.2），且用户基本只在手机上通过 Muse 交互、不会自行登录新电脑维护独立 Python 环境；(2) 绕过秋叶启动器另建独立 Python 3.12 venv 的方案会造成双环境漂移、与用户约束直接冲突，已被团队正式否决；(3) 对齐方向改为**留在 Python 3.13**：本地秋叶包原封不动，云端 Vast.ai 模板另建 `/venv/py313` 向本地对齐（详见 §1.3）。

### 0.3 v6 改动日志（相对 v5 的逐项修改与评审对应关系）

| \# | 改动内容（相对 v5） | 对应评审项 / 团队决策 |
| ----- | ----- | ----- |
| 1 | 正式声明 Gate 条件 3.4（本地独立 Python 3.12）已废止（SUPERSEDED），写明废止理由；不提出绕过秋叶启动器的独立 py312 venv；云端另建 `/venv/py313` 对齐本地秋叶 v3.2（Python 3.13.11 + Torch 2.13.0+cu130），补齐 provisioning 框架、依赖锁、SHA256 记录规范与 L-1～L-9 清单 | 反对 1 / P1 / 团队决策 (a) |
| 2 | 取消 v5 的 120 分钟临场诊断，改为**确定性离线/源码构建方案**：在云端 py313 venv 内源码构建 `insightface==0.7.3`，补齐前置依赖清单，预下载并校验 `antelopev2` 与 `buffalo_l`；将未验证的 D-3（权重直跑层）移出关键路径；因环境原因无法运行的路线一律记为“环境失败，未测”（永不打 0 分，永不宣称通过） | 反对 2 / P2 / 团队决策 (b) |
| 3 | 重写**唯一二元决策表 + 可执行伪代码**，修正 v5 三处自洽性错误：① 画风终线全文统一为 **≥90**（删掉 v5 §12.1 误写的 85）；② 统一换栈触发条件（消除“且/或”冲突）；③ **全文删除所有单人/双人 ≥70 的继续或交付关口**（70–79 仅作打分锚点描述） | 反对 3 / P3 |
| 4 | 修复 OpenPose 预校验与 D1/D2 流程冲突：① 裸生成降格为“非关口诊断（可选）”，唯一关口预校验必须加载正式工作流全量参数；② 写死 D1 预校验失败时不消耗 D1 的 10 张、直接跑 D2；D1 通过时再并行跑 D2 作对照 | 反对 2（主张 5）/ P4 |
| 5 | 补全动态蒙版关键点至**脸框、颈、肩、肘、腕、髋、膝、踝**，补全节点级绑定定义、外扩参数与两种姿势校验规则；补全 D2 四类蒙版（脸、发、服、配饰）的重叠处理、先后顺序与跨区域锁定规则 | 主张 5、6 / P5 |
| 6 | 补全 N1–N11 节点与核心锁：逐项列出仓库 URL 与 commit hash（照录验证备忘录）；附件中未查到的 N9 源码 commit、ComfyUI 核心具体 commit、kohya 自带 sd-scripts v0.11.1 子模块 commit 明确标为“待核实，云端第 0 步实测锁定” | 主张 7 / P6 |
| 7 | 重算阶段 1 / 阶段 2 样本量、耗时和费用：按路线 × 底模臂 × 权重组合 × 姿势 × D1/D2 × 预校验 × R1/R2 拆清口径，单列换姿势、换女测试、预校验、LoRA 训练、下载与失败重跑成本 | 主张 3 / P7 |
| 8 | 修正 Stage 2 LoRA 覆盖范围：**男、女两个 LoRA 都训**（男 LoRA 永久锁定，当前女 LoRA 按档期可换、换女时重训），覆盖男脸或女脸任一低于 80 的故障点；规定训练集筛选标准（参考相似度、角度多样性、人工筛选） | 反对 3 / P8 / 团队决策 (c) |
| 9 | 将全文（含 §12.2 主张 1、2、3、5、6、11、12）所有预测性措辞改为待验证假设与风险预案，将“真实天花板”改为“当前条件下的实测表现”，删去“更适合”“能兜住”“无硬拦”等绝对化表述 | 主张 1、2、3、5、6、11、12 / P9 |

## 1. v5 KILL 三条反对的正面回答（本章是全文的裁决章）

### 1.1 反对 3（对应 P3、P8）— 唯一二元决策表、删除 70 分关口、Stage 2 覆盖男女双脸

**立场（写死）：全文只保留一套终线——脸中位数 ≥80 且 画风中位数 ≥90（同时满足串模计数要求）；无 70 分保底，无 75–79 / 70–74 分档，无单人/双人 ≥70 进阶关口；未达 80 就换栈或停，不降线。**

* **依据核查的诚实结论（已在 v5 主张 14 通过，原样保留）：**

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
| M-2 B1（Plus + FaceID） | 同上；InsightFace 环境失败则记“环境失败，未测”（不打 0 分，不宣称通过） | 同上 |
| M-3 B2（Plus + InstantID） | 同上；环境失败记“环境失败，未测” | 同上 |
| M-4 B3（Plus + PuLID SDXL） | 同上；环境失败记“环境失败，未测” | 同上 |
| M-5 A-control（单图直训对照，只跑一次） | 每权重（0.6 / 0.8）每人 10 张（2 种动作/场景，各 5 张） | 同上，仅作对照 |

**唯一二元决策表（修正 v5 三处自洽性错误，全文所有章节统一按此表执行）：**

| 阶段 1 实测结果（最好那条路线：男脸中位数、女脸中位数、画风中位数、串模计数） | 团队结论 | 下一步（写死） |
| ----- | ----- | ----- |
| **男脸 ≥80 且 女脸 ≥80 且 画风 ≥90，且满足双人串模计数要求（零串模 ≥8/10）** | “目标值 80/90 已测到，提请用户确认为终线” | 提请用户确认为终线；用户确认后进入最终交付（§5.4）或按需进入阶段 2 固化资产 |
| **男脸 ≥80 且 女脸 ≥80，但 画风 <90** | “双脸已到线、画风未到线（实测 X 分，差 Y 分）” | **停下来，报用户**，由用户定：调风格分支 / 换底模对照臂 / 调整画风要求。团队不许自行降画风线 |
| **男脸 <80 或 女脸 <80（无论画风多少）** | “目标值 80 未测到（男脸 X1 / 女脸 X2，差值栏见附）” | **触发 §5.1.6 换栈规则：进入阶段 2（训练男 LoRA + 当前女 LoRA + 叠加 FaceID）重测 10 张；阶段 2 仍未达 80/90 → 停下来报用户。绝不降线，绝不设 70 分档位** |
| **InsightFace 确定性构建后仍无法运行 B2/B3/PuLID** | “阶段 1 测量不完整（B2/B3/PuLID 记为‘环境失败，未测’，永不打 0 分，永不宣称通过）” | 按 §1.4 停机报用户（三选一），不宣称通过，不以 B0/B1 冒充全栈天花板 |

**可执行决策伪代码（与上表 100% 等价，消除任何章节歧义）：**

```
if insightface_failed_for_B2_B3_PuLID:
    mark(B2, B3, PuLID, status="环境失败，未测")  # 永不打0分，永不宣称通过
    halt_and_report_user_options()
elif male_face >= 80 and female_face >= 80 and style >= 90 and zero_bleed >= 8/10:
    propose_user_confirm_final_line(80, 90)
elif male_face >= 80 and female_face >= 80 and style < 90:
    halt_and_report_user_style_gap(style)
else:  # male_face < 80 or female_face < 80
    enter_stage2_lora_plus_faceid(train_male_lora=True, train_female_lora=True)
    retest_10_images()
    if stage2_male_face >= 80 and stage2_female_face >= 80 and stage2_style >= 90 and stage2_zero_bleed >= 8/10:
        propose_user_confirm_final_line(80, 90)
    else:
        halt_and_report_user_full_log()  # 不降线
```

### 1.2 反对 2（对应 P4、P5）— 双人 D1/D2：OpenPose 硬约束、全参数唯一关口预校验、全身关键点与 D2 四类蒙版规则

**裁决（写死）：**

1. **OpenPose 硬约束不变：** 强度写死 **1.0**（非 0.6–0.8 区间），`start = 0.0`，`end = 1.0`。强度 1.0 下预校验不通过，**不许降强度**，直接切 D2。强度 1.0 可能带来姿势僵硬代价，由打分表第 6 维（姿势自由度）量化评估。

2. **修复预校验冲突（P4）：**

   * **非关口诊断（可选）：** 裸生成（仅 OpenPose + 区域提示词，不带 ID/风格权重）仅作为排查骨架是否畸形的**非关口诊断**，不计入正式关口，也不宣称“全量参数”。

   * **唯一关口预校验（强制）：** 必须加载与正式采样 **100% 一致的全量参数**（同底模、同步数、同 CFG、同 seed、同 IPAdapter-Plus 0.6–0.7、同 FaceID 0.6–0.7、同风格分支 0.5、同 OpenPose 1.0、同动态蒙版），跑完 1 张全量采样后校验：(a) 确为 2 人；(b) 女头中心在画面中线 $x = 608$ 左侧、男头中心在中线右侧；(c) 两人身体 bbox 重叠面积 $\le 10\%$（以较小 box 为分母）；(d) 无第三人；(e) 两张脸 bbox 未超出各自对应的动态蒙版，且两人动态蒙版重叠面积 $\le 10\%$。

   * **未通过出路：** 最多调两轮（调骨架 / 加粗左右位置提示词）；两轮仍不过，**D1 记为“前置条件不成立”，不消耗 D1 的 10 张正式采样配额，直接跑 D2（10 张）**。

3. **修复 D1/D2 并行流程冲突（P4）：**

   * 若 D1 唯一关口预校验**失败** → 跳过 D1 的 10 张，直接跑 D2（10 张），D2 为唯一双人路线。

   * 若 D1 唯一关口预校验**通过** → 跑 D1（10 张），**同时并行跑 D2（10 张）作对照**，两者均按 §7 六维表打分，取综合表现更优且满足串模要求者进入后续流程。

4. **补全动态蒙版关键点与节点定义（P5）：**

   * **绑定关键点（补全腕、颈）：** 以 DWPose 提取的每人全部关键点为锚点——**脸框（含鼻/眼/耳）、颈、左/右肩、左/右肘、左/右腕、左/右髋、左/右膝、左/右踝**，覆盖全身。

   * **节点级绑定与参数：** ① 用 `comfyui_controlnet_aux`（N3）的 DWPose 预处理器输出 `pose_fig4.png` 与 `pose_fig4.json`（关键点坐标）；② 将各人关键点集合输入蒙版生成节点（优先使用 `ComfyUI-KJNodes` N7 的几何/多边形蒙版辅助节点；若需自定义坐标转多边形节点，具体节点名**待核实**，云端第 1 步冒烟确认）；③ 外扩参数：头顶向上外扩至脸框上沿 +15%，脚底向下外扩至踝关节下沿 +10%，左右各按该人肩宽/髋宽最大值的 15% 外扩生成多边形区域蒙版；④ 接入 `IPAdapterRegional`（N2），每区提示词仅写对应人物。

   * **两种姿势下的校验规则：** 姿势 1（图 4 宫殿并排站立）与姿势 2（待用户给定或第二占位站姿）切换时，重新提取 DWPose JSON 并重算多边形蒙版，均须重新通过唯一关口预校验（重叠 $\le 10\%$、脸框在蒙版内）。若云端核实动态蒙版节点不可用，不现写代码，直接切 D2。

5. **补全 D2 四类独立蒙版的重叠、顺序与锁定规则（P5）：**

   * 第 1 遍：仅用区域提示词（不带脸 ID）出双人构图，冻结最优构图。

   * 第 2 遍：按实际像素位置划分四类独立蒙版，**重绘顺序固定为：服装 → 配饰 → 头发 → 脸部**（先大面积、后核心五官，防止发丝/衣领覆盖破坏脸部），每类蒙版去噪起点 0.4–0.5（待实测调优）：

     * (a) **服装蒙版**：圈定该人裙/袍/肩甲/腰带区域；

     * (b) **配饰蒙版**：圈定该人琵琶、金流苏等区域；

     * (c) **头发蒙版**：圈定该人发丝区域，与对面人物头发严格隔离；

     * (d) **脸部蒙版**：取 FaceDetailer bbox 向内缩 10%（仅留脸核心，不含发际线外缘）。

   * **重叠处理与跨区域锁定：** 四类蒙版按“脸部 > 头发 > 配饰 > 服装”的优先级做布尔差集（高优先级区域从低优先级蒙版中扣除，确保零重叠）；每次只重绘单人单类蒙版，蒙版外像素通过 `SetLatentNoiseMask`（N7）或原图像素合成全程锁定，另一人全程处于蒙版外。最后统一跑一遍 FaceDetailer。

### 1.3 反对 1（对应 P1、团队决策 (a)）— 本地云端 Python 对齐：留在 Python 3.13，Gate 3.4 已废止

**团队已定决策（写死，不再讨论）：**

1. **Gate 条件 3.4（本地独立 Python 3.12）已废止（SUPERSEDED）。** 理由见 §0.2：用户按下载的官方秋叶包运行，不会自行操作软件维护旁路环境；绕过秋叶启动器的独立 py312 venv 方案已被正式否决。

2. **基准版本 = 本地秋叶 ComfyUI-aki v3.2：** Python **3.13.11**、Torch **2.13.0+cu130**、ComfyUI **v0.30.2**（来源：阿里云开发者社区文章 https://developer.aliyun.com/article/1765587 ；文件 `ComfyUI-aki-v3.2.7z` 中的“.7”后缀未独立证实，全文只写 v3.2）。

3. **本地秋叶包原封不动：** 禁止修改、降级或替换秋叶包内 `python_embeded`，禁止在本地另建 py312 venv。

4. **云端 Vast.ai 模板另建 `/venv/py313` 向本地对齐（方案 B）：**

   * 保留模板自带的 `/venv/main`（Python 3.12 / Torch 2.10）作回滚，不删除、不覆盖。

   * **B-full（首选）：** 在 Vast 实例内用自带 `uv` 创建 `/venv/py313`（Python 3.13.11 + Torch 2.13.0+cu130），要求宿主机驱动 $\ge 580$（Vast 文档 cuda-13.x 门槛）。

   * **B-minimal（唯一允许的降级备案）：** 若宿主机驱动 $<580$ 导致 cu130 无法运行，退为 Python 3.13.11 + Torch 2.10.0+cu128，在运行记录中明确标注 Torch 分歧，且 Stage 1 全部基线在该环境重测。

   * **跨平台诚实声明：** 云端 Linux py313 与本地 Windows 秋叶包即使 Python/Torch 版本号一致，也不等于“自动保证搬回无差异”；跨端一致性必须由 §4.5 的 L-1～L-9 本地实测复核清单验证。

**云端 B 方案执行步骤（步骤 0–7，失败即停）：**
0. 选机与基线记录：执行 `nvidia-smi`（查驱动 $\ge 580$）、`/venv/main/bin/python --version`、`pip list | grep -E '^(torch|insightface|onnxruntime)'`，记录 `/workspace/ComfyUI` 的实际 commit，读取 `/opt/supervisor-scripts/comfyui.sh` 与 `/etc/supervisor/conf.d/comfyui.conf` 原文（本次未读到，**待核实**）。

1. 停服务并保留回滚：`supervisorctl stop comfyui`，备份 supervisor 配置与 `/venv/main` 的 `pip freeze`。

2. 建 py313 venv：`uv python install 3.13.11`（以实测 patch 为准）后 `uv venv -p 3.13.11 /venv/py313`，验收 `python --version` 为 3.13.11。

3. 装 Torch：B-full 执行 `pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130`；验收版本与 `torch.cuda.is_available()==True`。驱动 $<580$ 时走 B-minimal（Torch 2.10.0 cu128）并标注分歧。

4. 装 ComfyUI 与节点：复用 `/workspace/ComfyUI` 同一代码，剔除 `requirements.txt` 中的 torch pin 后安装依赖，再按 §4 锁定表 N1–N11 的 commit hash 逐个 checkout 并安装依赖。

5. InsightFace 确定性离线构建与 GPU 验收关：见 §1.4（生死关，不可跳过）。

6. 改 Supervisor 指向 `/venv/py313/bin/python`（仅改解释器路径，不改端口 `--port 18188` 等参数），重启并验收 `ps` 与端口响应。

7. 冒烟与冻结记录：跑核心冒烟 + 节点冒烟，产出 `/workspace/env-freeze-py313.txt`、`/workspace/nodes-py313.txt`、`/workspace/models-sha256.txt`（及 `/venv/main` 回滚记录），建议保存为 Vast 自定义模板。

**本地回迁复核清单（L-1～L-9，云端跑通且新电脑到货后执行，缺一项不算搬回成功）：**

| \# | 复核项 | 通过标准 | 不过怎么办 |
| ----- | ----- | ----- | ----- |
| L-1 | 秋叶包实际版本 | 解压核对 ComfyUI / Python / Torch 实际版本、启动器调用路径及私有补丁，与对齐表核对 | 以实际版本为准更新对齐表，启动器特有行为记为“本地特有” |
| L-2 | 模型文件 | 按 §8 清单 + `models-sha256.txt` 逐项核对文件名、大小、SHA256 | SHA256 不符则重下单文件 |
| L-3 | 节点清单 | 与云端 `nodes-py313.txt`（N1–N11 commit）逐项对照 | 缺节点补装并重跑冒烟；装不上则记录并用已核实备用节点 |
| L-4 | 工作流 JSON | 云端 `char_style_unify_sdxl_v6.json` 原样拖入本地，只改 Windows 模型路径，不改参数 | 节点不认则核对节点版本，不私改工作流参数 |
| L-5 | 冒烟图 | 本地跑 Animagine 纯文生图（Euler a、25 步、CFG 5、1216×832、batch 1） | 失败则停下来抄日志报用户，不在本地升级 Python/Torch |
| L-6 | 脸锁复核 | 本地跑单人 FaceID 图，按 §7 打分与云端同组 10 张对比 | 脸分掉 $>10$ 分先查 L-7 与节点版本差 |
| L-7 | InsightFace 本地状态 | 加载 `FaceAnalysis`（`buffalo_l` / `antelopev2`）测图 2/图 3 紧裁脸图，确认走 GPU | 认不出或异常则记录报用户，不现猜 |
| L-8 | 显存 / 卸载 | 本地跑 1216×832 双人 D1，记录显存峰值与耗时 | OOM 按 §4 卸载梯子逐级加（以秋叶启动器实际开关名为准，**待核实**） |
| L-9 | 终图复现 | 同 seed、同工作流、同提示词重出云端最优终图，按 §7 打分 | 分差 $>5$ 分先查参数/路径/版本差；仍不符记“本地复现失败”，云端图仍作交付候选 |

### 1.4 反对 2（对应 P2、团队决策 (b)）— InsightFace：无 drop-in 替代品 + 确定性离线构建方案

**团队已定决策（写死）：**

1. **不存在 drop-in 替代品（已核实）：** MediaPipe（BlazeFace：框 + 6 点）与 YuNet（框 + 5 点）只给检测框，**没有 512 维 embedding**；B2（FaceID）、B3（InstantID）、PuLID（SDXL）在现成 ComfyUI 节点层均硬编码调用 `insightface.app.FaceAnalysis`，无外部 embedding 注入口，且无公开项目把 MediaPipe/YuNet 接入这三条路线。AuraFace-v1 仍走 `FaceAnalysis` 且向量空间不同（未核实）；FaceNet 仅见于第三方 Flux 节点（未核实）；OpenCV SFace 为 128 维直接不匹配。

2. **移出未验证的 D-3：** v5 的“D-3 权重直跑层（研究性预案）”及“120 分钟临场诊断”**全部从关键路径删除**，不作为主链路兜底。

3. **确定性离线/源码构建方案（云端 `/venv/py313` 内执行）：**

   * **步骤 1 — 安装前置构建依赖清单：**

     * 系统级构建工具：`cmake`、C++ 编译器（`g++` / `build-essential`）、Python 头文件（`python3-dev` 或对应 py313 头文件包；具体 apt 包名以 Vast 实例系统为准，**待核实**）。

     * Python 依赖：`numpy`、`protobuf`、`cython`（具体兼容版本号以实例实测冻结为准，**待核实**）；先卸载 CPU 版 `onnxruntime`（避免与 GPU 版共存），再按 CUDA 配对安装 `onnxruntime-gpu`（cu130 用 $\ge 1.27$ 的 CUDA 13 构建；cu128 用 `1.26.0`）。

   * **步骤 2 — 源码构建 `insightface==0.7.3`：**

     * 官方 PyPI `insightface==0.7.3` 为 sdist-only（`insightface-0.7.3.tar.gz`，439.5 kB，2023-04-02；Linux py313 无公开预编译 wheel）。在 `/venv/py313` 内执行 `pip install --no-binary insightface insightface==0.7.3`（或从本地预下载的 sdist 离线包构建；GitHub 源码仓精确 commit **待核实**，构建后记录 `pip freeze` 与 wheel hash）。

     * *备选（仅当 0.7.3 源码构建失败时单独实验）：* PyPI `insightface==2.1`（2026-10-03，`insightface-2.1-py3-none-any.whl`，1.2 MB），但 2.1 与各 face 节点 API 兼容性**待核实**，未通过三项验收前不得写入定稿。

   * **步骤 3 — 预下载并校验两套模型包：**

     * 预下载 `antelopev2`（含 `scrfd_10g_bnkps.onnx`、`glintr100.onnx`、`2d106det.onnx`、`1k3d68.onnx`、`genderage.onnx`，供 InstantID / PuLID）与 `buffalo_l`（含 `det_10g.onnx`、`w600k_r50.onnx` 等，供 FaceID），分别放入 `/workspace/ComfyUI/models/insightface/models/antelopev2/` 与 `/workspace/ComfyUI/models/insightface/models/buffalo_l/`，避免自动下载放错子目录。

     * **模型官方 URL 与 SHA256：** 三个附件中未提供精确下载 URL 与 SHA256，此处标为**待核实**（云端第 0 步下载后立即计算并冻结写入 `/workspace/models-sha256.txt`）。

   * **步骤 4 — 三项硬验收与冒烟测试（缺一不可）：**

     1. `python -c "import insightface; print(insightface.__version__)"` 成功输出 `0.7.3`；

     2. `FaceAnalysis` 加载 `buffalo_l` 与 `antelopev2` 实际检出 `CUDAExecutionProvider`（防范 Gourieff #90 回落 CPU 的假成功），并对图 2/图 3 紧裁脸图输出 512 维向量与置信度；

     3. 跑通 B1（FaceID）、B2（InstantID）、B3（PuLID SDXL）各 1 张单人冒烟图，确认走 GPU。

4. **环境失败处理规则（写死，不改变任务方向）：**

   * 若上述确定性构建方案仍失败，**凡因环境原因无法运行的路线（B1 FaceID / B2 InstantID / B3 PuLID），一律记为“环境失败，未测”——永不打 0 分，也永不宣称通过。**

   * B0（Plus + Plus Face，不依赖 InsightFace）照常可测，但**不以 B0 冒充全栈天花板**；此时停机报用户三选一：(1) 仅出 B0 实测数据，B1–B3 标“环境失败，未测”，补测前不进阶段 2；(2) 换 Vast 实例/驱动重跑确定性构建；(3) 暂停云端，待本地新电脑到货后在本地秋叶包复核 L-7。不改变任务方向。

### 1.5 Muse 的直接决定（沿用 v5，供备查）

按用户 15:24 规矩（专业技术细节团队内部定）：

* **(a) N8 选用 ComfyUI 原生 BiRefNet 为主、`lldacing/ComfyUI_BiRefNet_ll`（`5443a2aa16cf`）为备：** 原 `gokayfem/ComfyUI-BiRefNet` 返回 HTTP 404 不存在，已纠正。

* **(b) N1 以 GitHub commit `c9c5aef804c2` 为准：** PyPI 4.5 与 GitHub pyproject 3.44 冲突，以 commit 为唯一复现基准。

* **(c) N11 接受 `kohya_ss` v26.0.0（`45088f04af78`）自带 `sd-scripts` v0.11.1：** 不独立锁定 `sd-scripts` 0.13.1，避免子模块混用。

## 2. 锁死项（全方案最高优先级，一个字不放宽）

| 锁死项 | 内容（v6，原样保留并吸收三项已定决策） |
| ----- | ----- |
| 图 1 | 风格基准，定死（厚涂动漫、中式奇幻、暖光宫殿、青金、细节密） |
| 图 2 女 | 人物素材，**可换插槽**。当前女 = 图 2（白发、琵琶、蓝白裙）。换女时只换女参考图 / 女提示词 / 当前女 LoRA（按档期重训），不动男分支、不动底模、不动风格分支 |
| 图 3 男 | 人物素材，**永久锁死，99% 几乎不变**。男 LoRA 为永久锁定资产，训一次、长期复用 |
| 图 4 | 结果对标，**只对标，绝不放进任何参考图节点**（唯一例外：提取纯线条 OpenPose 骨架，不含人物像素） |
| 交付尺寸 | **只许 1216×832 横图。** 原生 1216×832，不做 2 倍放大，不用 1024×1024 或 1536×1024 |
| 硬件 | RTX 5070 Ti 16G，内存 64G（云端租同型号跑通，再按 L-1～L-9 搬回本地） |
| 提示词底线 | 成年人外观底线词（见 §3.5）**全文只出现一行**，不加娃娃脸、少女等同义描述 |
| 底模铁律 | 主底模选定后不变，变化只在换 LoRA 或插件上，一次只换一个变量 |
| 终线与授权 | **脸 80 / 画风 90 是唯一目标值**，§0 顶部逐字写入“未达 80 就换栈或停，不降线”。**无 70 分保底，无 75–79 / 70–74 分档，全文删除所有 ≥70 决策关口** |
| Stage 1 样本量 | **每组 10 张样本、至少 2 个动作/场景** |
| 换栈规则 | **Stage 1 全部技术栈都未达 80 时，先试 Stage 2 的 LoRA+FaceID 栈（男、女 LoRA 都训），再不行就停。** Stage 2 是唯一换栈目标，Pony/WAI/NoobAI 是 Stage 1 平行臂，不是换栈后路 |
| OpenPose 与 D1/D2 | **OpenPose 是硬约束（强度 1.0，start 0.0，end 1.0，非 0.6–0.8 区间）**，带全参数唯一关口前置检查；D1 动态蒙版绑全身关键点（脸框、颈、肩、肘、腕、髋、膝、踝）；D2 隔离**面孔 + 头发 + 服装 + 配饰**四类蒙版 |
| Python 对齐 | **留在 Python 3.13**（本地秋叶包不动，云端建 `/venv/py313` 对齐 Python 3.13.11 + Torch 2.13.0+cu130）；Gate 3.4（本地独立 py312）已废止（SUPERSEDED） |
| 租卡顺序 | 文字先锁死 → 再租 GPU → 再下载。**今天只做文字，不租卡、不下载、不执行** |

## 3. 工作流（主路线）

### 3.1 底模（待验证假设，由 §5.2 实测裁决）

* **主底模候选：Animagine XL 4.0 Opt**（`animagine-xl-4.0-opt.safetensors`，6.94 GB，已核实，HF `cagliostrolab/animagine-xl-4.0`）。1216×832 为官方推荐原生尺寸；Euler a，25–28 步（28 起步），CFG 5。*（注：Animagine 是否最贴近图 1 为待验证假设，由四臂同 seed 实测决定。）*

* **平行臂 2：Pony Diffusion V6 XL**（约 6.9 GB，**待核实**）。Pony 方言，CLIP skip -2，CFG 7，25 步，Euler a。

* **平行臂 3：WAI-Illustrious v16**（`waiIllustriousSDXL_v160.safetensors`，约 6.5–6.8 GB，走 HF 镜像 `onelevelstudio/WAI`）。Euler a，25 步，CFG 6，CLIP skip 2。

* **平行臂 4（备用）：NoobAI-XL Eps-pred 1.1**（`NoobAI-XL-v1.1.safetensors`，7.11 GB，已核实 HF `Laxhar/noobai-XL-1.1`）。Euler a，28 步，CFG 5.5，CLIP skip 2。V-pred 1.0 不用。本任务不作商业用，其非商许可不构成障碍。

* **换主底模门槛：** 某臂单人脸维中位数和画风维中位数同时比 Animagine 最好那组高 10 分以上，才停下来报用户决定是否换主底模。

### 3.2 预处理

BiRefNet_toonout 抠图存透明 PNG；图 4 不进参考图节点；工作流另存为 `char_style_unify_sdxl_v6.json`（不覆盖旧版）。

### 3.3 生成链路（一次只开一个变量）

* 基础采样：1216×832 横图，batch 1；人物分支 IPAdapter-Plus 0.75（扫 0.65/0.75/0.85，起点假设待实测），风格分支图 1 单独 0.5（扫 0.4/0.5/0.6，起点假设待实测）。

* **ControlNet OpenPose（D1 硬约束前置）：** 强度 **1.0**，start 0.0，end 1.0；唯一关口预校验必须用全量正式参数（§1.2）；未通过不许降强度，不消耗 D1 的 10 张，直接切 D2。

* **FaceID / InstantID / PuLID：** 仅在 §1.4 确定性构建验收通过（走 GPU）时运行；环境失败一律记为“环境失败，未测”，不打 0 分，不宣称通过。

* **双人（D1 / D2 / D3）：** D1 用全身关键点动态蒙版 + `IPAdapterRegional`；D2 用四类独立蒙版（服装 → 配饰 → 头发 → 脸部）逐人重绘；D3 为并排备用（定格男、补画女）。

### 3.4 R1 / R2（交付路线对照，各 4 张）

沿用 v5 §3.4：R1 直出（FaceDetailer 一遍交付 1216×832）与 R2 同尺寸精修（低去噪 0.2–0.35），不做 2 倍放大，各 4 张。

### 3.5 提示词结构（成年人底线词全文只出现一行）

沿用 v5 §3.5 的 Animagine / Pony / WAI / NoobAI 提示词结构；**成年人外观底线词“18+”在全方案及提示词模板中严格只出现本行这一次**，不加娃娃脸、少女等同义描述；不加 `1girl`/`1boy`；左右顺序与蒙版顺序一致。

## 4. 云端环境与节点锁定表（按顺序执行，不许跳步）

* **云端平台与规格：** Vast.ai，RTX 5070 Ti 16G on-demand，可靠性 $\ge 98\%$，磁盘 200 GB，官方模板 `vastai/comfy`（自带 `/venv/main` py312 作回滚，另建 `/venv/py313` 作主环境，见 §1.3）。

* **ComfyUI 核心 commit 锁定（P6）：** 本地秋叶 v3.2 对应 ComfyUI `v0.30.2`（具体 GitHub commit hash 附件未载明，标为**待核实**，云端第 0 步记录实际 checkout commit 并冻结至 `/workspace/nodes-py313.txt`）。

**节点锁定表 N1–N11（P6，全部照录验证备忘录 commit hash，补全仓库 URL，附件未载明项标“待核实”）：**

| \# | 节点 / 包 | 仓库 URL | 锁定 commit / 制品（以此为准） | 版本号（仅标注） | 用途与安装说明 |
| ----- | ----- | ----- | ----- | ----- | ----- |
| N1 | ComfyUI-Manager | https://github.com/Comfy-Org/ComfyUI-Manager | **`c9c5aef804c2`** | PyPI 4.5 / pyproject 3.44 | 按 commit checkout（Muse 决定 (b)） |
| N2 | ComfyUI_IPAdapter_plus | https://github.com/cubiq/ComfyUI_IPAdapter_plus | **`a0f451a5113c`** | 2.0.0（maintenance-only） | Plus / FaceID / Regional；核对 `IPAdapterRegional` |
| N3 | comfyui_controlnet_aux | https://github.com/Fannovel16/comfyui_controlnet_aux | **`c2655d2970d8`** | 1.1.6 | DWPose / OpenPose 骨架提取 |
| N4 | ComfyUI_InstantID | https://github.com/cubiq/ComfyUI_InstantID | **`72495e806bc2`** | 1.0.0（SDXL 专用） | InstantID（B2），用 `antelopev2` |
| N5 | PuLID_ComfyUI | https://github.com/cubiq/PuLID_ComfyUI | **`93e0c4c226b8`** | 1.0.1（SDXL 专用） | PuLID SDXL（B3），用 `antelopev2`；Flux 版另包**待核实** |
| N6 | ComfyUI-Impact-Pack | https://github.com/ltdrdata/ComfyUI-Impact-Pack | **`d95fdd33b7cb`**（分支 `Main`） | 9.4 | FaceDetailer；需另装 Impact Subpack（若用 Ultralytics） |
| N7 | ComfyUI-KJNodes | https://github.com/kijai/ComfyUI-KJNodes | **`a3e7a0ed74d8`** | 1.5.6 | `SetLatentNoiseMask`、动态蒙版辅助 |
| N8 | BiRefNet（抠图） | 主：https://huggingface.co/Comfy-Org/BiRefNet/tree/main ；备：https://github.com/lldacing/ComfyUI_BiRefNet_ll | 主：ComfyUI 核心内置（2026-05 起）；备：**`5443a2aa16cf`** | 备：1.1.4 | 原生优先，不可用再装 lldacing（`gokayfem` 404 已删） |
| N9 | insightface（pip 包） | https://pypi.org/project/insightface/ | **源码构建 `insightface==0.7.3`**（`insightface-0.7.3.tar.gz`，439.5 kB；GitHub 源码 commit **待核实**，构建后锁 wheel hash） | 0.7.3（备选 2.1 兼容性**待核实**） | 按 §1.4 确定性构建方案安装并验 GPU |
| N10 | ControlNet Union SDXL 1.0（模型） | https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/tree/main | **`801a4a3`** | 1.0 | **只下 promax 版** `diffusion_pytorch_model_promax.safetensors`（2.51 GB）+ `config_promax.json` |
| N11 | Kohya ss GUI / sd-scripts | https://github.com/bmaltais/kohya_ss | **`45088f04af78`**（v26.0.0，自带 `sd-scripts` v0.11.1；子模块精确 commit **待核实**，云端安装后记录并跑 LoRA smoke） | v26.0.0 / sd-scripts v0.11.1 | Stage 2 训男/女 LoRA；不独立锁 0.13.1（Muse 决定 (c)） |

* **`PROVISIONING_SCRIPT` 与锁定文件：** 云端第 0 步产出可重跑的 `PROVISIONING_SCRIPT`（建 `/venv/py313` + 按 commit checkout N1–N11 + 源码构建 N9 + 下载模型），冒烟通过后冻结产出 `/workspace/env-freeze-py313.txt`、`/workspace/nodes-py313.txt`、`/workspace/models-sha256.txt`。

* **显存卸载兜底（待实测假设，仅 OOM 时启用）：** 触发阈值 OOM 或显存峰值 $\ge 15$ GB；梯子 0→3 级（1 级 VAE 卸载、2 级 `--lowvram`、3 级 `--lowvram` + `--novram`）；各级省显存/降速/是否黑图均**待云端实测**，若 `--novram` 仍失败或黑图则停机报用户。

### 4.5 本地回迁复核清单

见 §1.3 复核清单 **L-1～L-9**（云端跑通 + 新电脑到货后执行，今天不做）。

## 5. 云端执行顺序与样本量/成本重算（P7）

**对照铁律与校准：** 同提示词、同 seed、同底模、同 1216×832，盲比打分。开测前校准：图 2 对图 2 = 100，图 3 对图 3 = 100，图 4 打一遍作参照。

### 5.1 阶段 1：单人测量实验（每组 10 张、至少 2 种动作/场景）

* **B0（Plus + Plus Face，不依赖 InsightFace）**：每人 10 张（2 种动作/场景，各 5 张）。

* **B1（Plus + FaceID）**：每人 10 张；InsightFace 环境失败则记“环境失败，未测”。

* **B2（Plus + InstantID）**：每人 10 张；环境失败记“环境失败，未测”。

* **B3（Plus + PuLID SDXL）**：每人 10 张；环境失败记“环境失败，未测”。

* **A-control（单图直训对照，仅在主底模跑一次）**：权重 0.6 / 0.8 各 10 张 × 2 人 = 40 张。

* **权重扫表口径（P7 单列）：** 风格（0.4/0.5/0.6）× 人物（0.65/0.75/0.85）扫表仅在主底模 Animagine 的 B1（或 B0）上先做 1 轮小样本筛选（9 组 × 2 张 = 18 张/人，合计 36 张），定下最优起点权重后再跑全量 10 张正式组，不把扫表乘到全量 480 张上。

* **取消 70 分进阶线（P3）：** 阶段 1 不再设“≥70 进双人”的中间门槛；单人与双人测量完成后，统一按 §1.1 唯一二元决策表裁决。

#### 5.1.6 换栈规则（写死，与 §1.1 唯一二元决策表 100% 一致）

* **触发条件：** Stage 1 全部技术栈（四臂 × B0/B1/B2/B3 + A-control）的最好结果中，**男脸中位数 <80 或 女脸中位数 <80（无论画风多少）**。

* **换栈动作（唯一换栈目标）：** 进入 Stage 2，**训练男 LoRA（永久资产）+ 当前女 LoRA（按档期资产）**，叠加 FaceID 重测 10 张（2 种动作/场景，各 5 张），按 §7 六维表盲比打分。

* **结果裁决：** Stage 2 达到 **男脸 ≥80 且 女脸 ≥80 且 画风 ≥90 且 零串模 ≥8/10** → 提请用户确认为终线；仍未达标 → **停下来报用户**（汇报 Stage 1 与 Stage 2 全部实测数、差值栏及已试路线清单），**绝不降线**。

* **禁止项：** Pony/WAI/NoobAI 是 Stage 1 平行臂，不是换栈后路；不许换栈为“重跑零样本”或“降线交付”。

### 5.2 底模对照（M → P → W → N）

四臂（Animagine / Pony / WAI v16 / NoobAI Eps 1.1）单人各跑 B0–B3 × 2 人 × 10 张；换主底模门槛为双维同时高 10 分以上且报用户决定。

### 5.3 阶段 1 后半：双人（D1 / D2 / D3，姿势先锁死）

* **测试姿势：** 姿势 1 = 图 4 宫殿大厅并排站立（女左、男右）；姿势 2 = 换姿势重测用（待用户提供，未提供前用占位第二站姿）。

* **D1（OpenPose 1.0 硬约束 + 全身关键点动态蒙版 + `IPAdapterRegional`）：** 先跑唯一关口全参数预校验（1 张，最多调 2 轮）；通过则跑 10 张（2 种姿势各 5 张），**失败则不消耗 D1 的 10 张，直接跑 D2**。

* **D2（先构图、后锁脸，四类独立蒙版）：** 无论 D1 是否通过，均跑 10 张（2 种姿势各 5 张）；D1 通过时 D1/D2 并行对照取优，D1 失败时 D2 为唯一路线。

* **D1-S / D2-S（换女测试）：** 男分支、底模、风格、seed、骨架不动，仅换女分支，各 10 张（当前无第二张女图，先用图 2 不同姿势作流程代理）。

* **D3（备用，仅并排不重叠）：** 定格男、补画女，10 张。

* **D4（PuLID Flux II 对照）：** 4 张（Flux 版包**待核实**，核实不了则跳过并写明原因，OOM 即停）。

* **D5（Unblend 探索）：** 4 张（有时间才测）。

* **双人串模计数要求（P3，已删除 ≥70 关口）：** 10 张里至少 **8 张零串模**（脸未换边、发未串色、配饰未错位、无第三人）；换姿势与换女测试后零串模仍须 ≥8/10。双人最终脸分/画风分统一按 §1.1 唯一二元决策表（≥80 / ≥90）判定。

### 5.4 R1 / R2 实测与全量样本量/成本重算（P7）

**全量图数拆解表（不再用 712 张覆盖全部成本）：**

| 类别 | 计算口径 | 张数 |
| ----- | ----- | ----- |
| 1\. 权重扫表（主底模） | 9 组 × 2 张 × 2 人 | 36 张 |
| 2\. Stage 1 单人正式组 | 4 臂 × 4 路线（B0–B3）× 2 人 × 10 张（含 2 种动作/场景） | 320 张 |
| 3\. A-control 对照（主底模） | 2 权重 × 2 人 × 10 张 | 40 张 |
| 4\. D1 全参数预校验 | 4 臂 × 2 姿势 × 最多 2 轮 × 1 张 | 最多 16 张 |
| 5\. Stage 1 双人正式组 | 4 臂 ×（D1 10 + D2 10 + D3 10，含 2 种姿势） | 120 张（D1 失败时少 10 张/臂） |
| 6\. 换女测试（D1-S / D2-S） | 4 臂 ×（D1-S 10 + D2-S 10） | 80 张 |
| 7\. D4 / D5 对照探索 | 4 臂 ×（D4 4 + D5 4） | 32 张 |
| 8\. R1 / R2 交付对照 | 4 臂 ×（R1 4 + R2 4） | 32 张 |
| **Stage 1 合计** | **以上 1–8 项之和** | **最多 676 张** |
| 9\. Stage 2 重测（若触发换栈） | 男 LoRA + 女 LoRA 叠加 FaceID：单人 20 + 双人 10 + 换女 10 | 40 张 |
| 10\. 失败重跑冗余（预留 15%） | 约 100 张（预估，非承诺） | \~100 张 |

**耗时与费用单列（均为预估，非承诺，实际以云端实测为准）：**

* **环境搭建与模型下载：** 建 `/venv/py313` + 源码编译 `insightface==0.7.3` + 下载约 18–41 GB 模型，约 1.0–1.5 小时。

* **Stage 1 生成与打分：** 约 676 张（按单张 25 秒预估纯生成约 4.7 小时），加上换参数、盲比打分、备份，计划 **2–3 个工作日**（夜间 Stop 不计费）。

* **Stage 2 LoRA 训练（若触发）：** 训男 LoRA + 当前女 LoRA 两套，训练时间与显存**待核实**（预留 1.5–3 小时）。

* **费用预估：** 按约 \$0.24/小时（以 Vast 当天列表为准），纯生成 + 环境 + 训练约 **\$5–$10**（不含失败重跑上限；实际以实测为准）。

## 6. 阶段 2：角色 LoRA（P8 + 团队决策 (c)：男、女两个 LoRA 都训）

* **开工条件（与 §1.1 统一）：** (i) 触发 §5.1.6 换栈规则（Stage 1 男脸 <80 或 女脸 <80）；或 (ii) Stage 1 已达标且用户确认进入阶段 2 固化角色资产。

* **双 LoRA 资产策略（修正 v5 错误）：**

  * **男 LoRA（永久锁定资产）：** 对应图 3 男主角，男主角永不更换，训一次、长期复用。

  * **当前女 LoRA（按档期资产）：** 对应图 2 当前女主角，当男/女任一在 Stage 1 未达 80 时同步训练，确保女脸失败同样被覆盖；**女主角更换时，作废旧女 LoRA，按同一流程重训新女 LoRA**，绝不把女角色烤进男 LoRA 或固定工作流。

* **训练集筛选标准（P8，禁止直接用未筛选低分图）：**

  1. **来源与数量：** 从 Stage 1 表现最好的路线中筛选 15–20 张/人（若单一姿势不足，补充多角度生成图）；

  2. **参考相似度门槛：** 仅入选 Muse 六维打分中脸维得分最高的一批图（不得混入串模图、崩脸图）；

  3. **角度与场景多样性：** 必须覆盖至少 2 种动作/场景及正面/四分之三侧脸，防止单角度过拟合；

  4. **人工筛选：** 每张入库训练图须经 Muse 逐张目测核验（去重、去畸变、去串色）并记录清单后方可开训。

* **训练与重测设置：** Kohya（N11，v26.0.0 自带 `sd-scripts` v0.11.1，先跑 1 次 LoRA smoke），rank 16–32，权重 0.6–0.8 起步；训完叠加 FaceID（0.7）重测 **每组 10 张、至少 2 种动作/场景**，按 §1.1 唯一二元决策表裁决。阶段 2 仅以 Apatero 95%（写真单人）为值得验证的依据，动漫双人无公开依据，结果以实测为准。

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

* **0–100 锚点（70–79 仅作锚点描述，不作任何决策关口）：** 90–100 = 同一张脸 / 混入图 1 分不出；80–89 = 一眼认出，1–2 处小偏差；70–79 = 认得出但有明显偏差；50–69 = 靠服装头发才认出；30–49 = 仅 1–2 个特征对上；0–29 = 不是此人 / 换边 / 崩脸。

* **盲比纪律与算法：** 不看路线名/权重/seed/上轮分数，10 张打乱同会话打完；每维取 10 张中位数（第 5、6 名平均）并必填**差值栏**（离 80/90 差几分、差在哪维）。

* **串模一票否决：** 脸换边、头发串色、配饰错位、出现第三人，记 1 次串模且该图脸维直接记 0 分。

* **机器分数永不作关口的理由：** 原始 ArcFace 在妆容+动漫肖像上 TAR 仅 66.1%（AIFR，arXiv:2611.15764）；CLIP 与人类卡通评价相关性仅 0.20、DINOv2 仅 0.34、人类间 0.83（CHARIS，arXiv:2511.08087）；CLIP 对多主体身份崩塌不敏感（arXiv:2603.26078）。

### 7.3 唯一验收终线（P3）

**全文只保留一套终线：男脸中位数 ≥80 且 女脸中位数 ≥80 且 画风中位数 ≥90 且 双人零串模 ≥8/10。** 不再设单人/双人 ≥70 关口。每轮只给用户看最好 2–3 张。

### 7.4 第三人模糊兜底

沿用 v5 §7.4（仅边角背景可模糊，模糊后重打分；主体旁第三人必须重抽）。

## 8. 下载清单（MUST / LATER / DEFERRED）

沿用 v5 §8：

* **MUST-A（约 13–15 GB）+ MUST-B（约 5.2 GB）**，合计约 18–20 GB（四臂全加约 39–41 GB），含 `antelopev2` 与 `buffalo_l` 两套 InsightFace 模型包（下载后算 SHA256 记入 `/workspace/models-sha256.txt`）。

* **LATER：** 秋叶 v3.2 整合包 2.8 GB（只写 v3.2，不写未核实的 3.2.7 后缀），等新电脑到货后下。

* **DEFERRED（约 63.7 GB 不下）：** Minimax H3、SD1.5 ControlNet、旧版本、放大模型。

* **节点清单：** 按 §4 N1–N11 commit 锁定表安装。

## 9. 分工与巡查

沿用 v5 §9：Muse 协调与盲比打分；豆包 Pro（`doubao-seed-2-1-pro-260915`）负责 Gate 1 第六次重审（流式调用，单次读取超时 300 秒）；Gemini 4 Neon（思考 High）负责 Gate 2 终审（不兼任起草）；用户只做授权与终验。

## 10. 仍未核实 / 风险清单（P9，全部标为待验证假设或风险预案）

沿用 v5 §10 全部 34 项未核实/风险项，并按 P9 与 v6 改动补充/明确以下 4 项（35–38）：
35\. **底模、权重、D1/D2 效果均为待验证假设：** Animagine 是否最贴近图 1、人物 0.75/风格 0.5 是否最优、D1/D2 能否零串模、显存卸载 1–3 级是否黑图或 OOM，均无先验保证，全部以云端实测为准。
36. **成年人穿衣图与平台条款风险（P9）：** 未发现三底模、插件或 Vast.ai 因成年穿衣动漫图硬拦或封号的公开案例，但不保证不会触发审核；预案为随时备份生成图与工作流、输出不对外发布，遇提示即换主机或等本地新电脑跑。
37. **InsightFace 模型包 URL/SHA256、N9 源码 commit、ComfyUI 核心 commit、kohya 自带 sd-scripts v0.11.1 子模块 commit：** 三个附件均未提供精确值，标为**待核实**，云端第 0 步实测锁定。
38. **动态蒙版自定义节点名与秋叶启动器卸载开关名：** 附件未提供，标为**待核实**，云端第 1 步 / 本地 L-8 实测记录。

## 11. 未确认项（执行前逐项打勾）

Gate 1 第六次重审通过（不通过则停，不租卡、不下载）

Gate 2 终审（Gemini 4 Neon）通过

用户提供第一张新图场景/动作/表情文字与第二张女参考图

云端第 0 步核实宿主机驱动 $\ge 580$、记录 ComfyUI 核心 commit、N9 构建与 GPU 验收、模型 SHA256

云端第 1 步核实 `IPAdapterRegional`、动态蒙版节点、原生 BiRefNet、OpenPose 全参数预校验

D4 的 PuLID Flux II 独立包地址核实（核实不了则跳过并写明原因）

本地新电脑到货后完成 L-1～L-9 复核

## 12. Gate 1 第六次重审包（只送本节一页大纲 + 关键主张）

* 送审人：豆包 Pro（`doubao-seed-2-1-pro-260915`），流式调用，单次读取超时 300 秒。

### 12.1 送审的一页大纲

* **目标与锁死项：** 图 1 画风 + 图 2 女（可换插槽）+ 图 3 男（永久锁死）；图 4 只对标（仅允许提取纯线条 OpenPose 骨架）。硬件 RTX 5070 Ti 16G，交付尺寸锁死 **1216×832 横图**（不做放大）。成年人外观底线词全文只出现一行（见 §3.5，此处不重复该词）。

* **用户授权（最高优先级，v5 主张 13 已通过）：** 用户 2026-12-02 15:21 CST 原话：“**未达 80 就换栈或停，不降线。**”终线唯一：**男脸中位数 ≥80 且 女脸中位数 ≥80 且 画风中位数 ≥90 且 双人零串模 ≥8/10**。**全文删除所有 ≥70 决策关口与 75–79/70–74 分档**（70–79 仅作打分锚点描述）。

* **唯一二元决策表与换栈规则（P3、P8）：** 阶段 1 测量当前条件下的实测表现（每组 10 张、至少 2 种动作/场景）。① 男脸 ≥80 且 女脸 ≥80 且 画风 ≥90 且 零串模 ≥8/10 → 提请用户确认为终线；② 双脸 ≥80 但画风 <90 → 停下来报用户，由用户定；③ 男脸 <80 或 女脸 <80（无论画风多少）→ 进入 **Stage 2（男、女两个 LoRA 都训：男永久锁定，当前女按档期可换、换女时重训；训练集须经相似度、多角度与人工筛选 + FaceID）** 重测 10 张，仍未达 80/90 → 停机报用户，绝不降线。Pony/WAI/NoobAI 是 Stage 1 平行臂，不是换栈后路。

* **80 分依据（诚实披露，v5 主张 14 已通过）：** 仅 Apatero 叠加栈 95%（https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ，写真单人、0–3 人眼量表）说明 Stage 2 值得验证；Apatero 动漫三层栈 80–90%（https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ）仅作方向性引用；双人无数字依据，待实测。

* **Python 对齐（P1，团队已定决策，Gate 3.4 已废止 SUPERSEDED）：** 留在 Python 3.13。本地秋叶包 v3.2（Python 3.13.11 + Torch 2.13.0+cu130 + ComfyUI v0.30.2）原封不动，否决绕过秋叶启动器的独立 py312 方案。云端 Vast 模板另建 `/venv/py313` 对齐（B-full 首选，驱动 $<580$ 时退 B-minimal Torch 2.10 cu128 并标注分歧；保留 `/venv/main` 回滚），产出 `PROVISIONING_SCRIPT` 与三份锁文件，跨端一致性由本地 **L-1～L-9** 复核：L-1 秋叶包实际版本与启动器行为；L-2 模型 SHA256；L-3 节点清单对照 `nodes-py313.txt`；L-4 工作流 JSON 原样迁移仅改路径；L-5 纯文生图冒烟；L-6 单人 FaceID 脸锁复核；L-7 InsightFace 本地 GPU 状态；L-8 1216×832 双人显存/卸载；L-9 同 seed 终图复现（分差 $>5$ 分记复现失败）。

* **InsightFace（P2，团队已定决策）：** MediaPipe/YuNet 无 512 维 embedding，不存在 drop-in 替代品；移出未验证的 D-3 与 120 分钟临场诊断。改用**确定性离线/源码构建方案**：在 `/venv/py313` 装齐 `cmake`/C++ 编译器/`python3-dev`/`onnxruntime-gpu`（卸载 CPU 版），源码构建 `insightface==0.7.3`，预下载校验 `antelopev2` 与 `buffalo_l`（URL/SHA256 待云端第 0 步核实锁定），通过 `import` + `CUDAExecutionProvider` + B1/B2/B3 GPU 冒烟三项硬验收。凡因环境原因无法运行的路线一律记为“环境失败，未测”——永不打 0 分，永不宣称通过，不改变任务方向。

* **双人 D1/D2（P4、P5）：** OpenPose 硬约束 1.0（start 0.0，end 1.0），裸生成降格为非关口诊断，唯一关口预校验必须加载全量正式参数；D1 预校验失败不消耗 D1 的 10 张、直接跑 D2（10 张）；D1 通过则 D1/D2 各跑 10 张并行取优。D1 动态蒙版绑定脸框、颈、肩、肘、腕、髋、膝、踝全部关键点（DWPose JSON → 多边形外扩 15%/10% → `IPAdapterRegional`），两种姿势均重跑预校验。D2 隔离四类蒙版，按“服装 → 配饰 → 头发 → 脸部”顺序重绘，高优先级扣除低优先级保零重叠，蒙版外全程锁定。双人方法来源：漫剧（https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html ）、Apatero（https://www.apatero.com/blog/multi-character-scenes-two-locked-identities ）、Latent Couple（https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807 ）。

* **节点锁定表 N1–N11（P6）：** N1 `c9c5aef804c2`；N2 `a0f451a5113c`；N3 `c2655d2970d8`；N4 `72495e806bc2`；N5 `93e0c4c226b8`（SDXL 专用）；N6 `d95fdd33b7cb`（`Main`）；N7 `a3e7a0ed74d8`；N8 原生 BiRefNet 为主 / lldacing `5443a2aa16cf` 为备；N9 `insightface==0.7.3` 源码构建（GitHub commit 待核实）；N10 `801a4a3`（仅 promax 2.51 GB）；N11 `kohya_ss` v26.0.0 `45088f04af78`（自带 `sd-scripts` v0.11.1，子模块 commit 待核实）。ComfyUI 核心具体 commit 待核实并在云端第 0 步锁定。

* **样本量与成本（P7）：** Stage 1 拆解合计最多 676 张（扫表 36 + 单人 320 + A-control 40 + 预校验最多 16 + 双人 120 + 换女 80 + D4/D5 32 + R1/R2 32），Stage 2 若触发加 40 张，另预留 15% 重跑；环境/下载 1–1.5 小时、生成打分 2–3 工作日、训练 1.5–3 小时，费用预估 \$5–$10（非承诺）。

* **六维评分表（完整展开）：** 维 1 脸 A（对图 2）；维 2 脸 B（对图 3）；维 3 头发（发色/发长/串色）；维 4 服装/配饰（蓝白裙琵琶/白袍黑肩甲）；维 5 画风（对图 1）；维 6 姿势自由度。0–100 锚点、盲比纪律、10 张中位数 + 差值栏、串模一票否决（脸维记 0）。机器分数永不作关口（AIFR 66.1% https://arxiv.org/html/2611.15764v2 ；CHARIS CLIP 0.20 / DINOv2 0.34 https://arxiv.org/pdf/2511.08087 ；CLIP 换脸不敏感 https://arxiv.org/html/2603.26078 ）。

### 12.2 关键论点清单（14 条，P9 已改写为待验证假设）

| \# | 关键主张（v6 修正措辞） | v6 依据与核对要点 |
| ----- | ----- | ----- |
| 1 | Animagine 作为主底模候选（待验证假设，由四臂实测决定） | 1216×832 为原生尺寸；无公开基准，是否最贴近图 1 由 §5.2 四臂同 seed 实测回答 |
| 2 | 人物 0.75 + 风格 0.5 作为扫表起点（待验证假设） | 无同场景调参依据，由 §5.1 主底模 36 张扫表实测确定起点 |
| 3 | Stage 1（每组 10 张、至少 2 种动作/场景）测量当前条件下的实测表现，Stage 2 再训双 LoRA | 删去“真实天花板”表述；总图数拆解为最多 676 张 + 预校验/换女/训练/重跑单列（P7） |
| 4 | 单图直训 LoRA 只作一次对照实验，不作主路线 | 缺乏多视角（v5 已通过） |
| 5 | OpenPose 1.0 硬约束 + 全参数唯一关口预校验 + 全身关键点动态蒙版作为 D1 待验证路线；D2 并行对照 | 修复预校验 A 冲突与 D1/D2 流程冲突（P4）；补全腕/颈关键点与节点定义（P5）；效果待实测 |
| 6 | D2 四类独立蒙版（服装→配饰→头发→脸部）作为串模隔离待验证路线 | 补全零重叠差集、重绘顺序与跨区域锁定规则（P5）；去噪 0.4–0.5 为起点假设，待实测 |
| 7 | 留在 Python 3.13（Gate 3.4 已废止）：云端建 `/venv/py313` 对齐本地秋叶 v3.2 + N1–N11 commit 锁定 + L-1～L-9 本地复核 | 团队已定决策 (a)；补全 N1–N11 URL/commit，未核实项明确标注（P1、P6）；跨端一致性由 L-1～L-9 实测验证 |
| 8 | InsightFace 无 drop-in 替代品；采用确定性源码构建 0.7.3 + 预下载校验模型包；环境失败记“环境失败，未测” | 团队已定决策 (b)；移出未验证 D-3 与临场诊断（P2）；不打 0 分，不宣称通过，不以 B0 冒充全栈 |
| 9 | 1216×832 交付 + R1/R2 同尺寸对照 | 用户锁死（v5 已通过） |
| 10 | 唯一二元决策表（脸 ≥80 且 画风 ≥90 且 零串模 ≥8/10）+ 六维盲比打分可执行 | 删除所有 ≥70 关口，统一画风 90 与换栈触发条件，附可执行伪代码（P3） |
| 11 | 显存卸载梯子（0→3 级）作为 OOM 待验证兜底预案 | 仅 OOM 启用，不编造省显存/降速数据，黑图或 `--novram` 失败即停机报用户（P9） |
| 12 | 成年人外观底线词全文只出现一行，平台条款按风险与预案处理 | 不宣称“无硬拦”；未见封号案例不等于零风险，预案为随时备份、不对外发布、遇提示换机或回本地（P9） |
| 13 | 未达 80 就换栈或停，不降线（用户授权） | 用户 2026-12-02 15:21 原话（v5 已通过） |
| 14 | 仅 Stage 2 的 LoRA（男+女）+ FaceID 叠加栈有公开方向性依据指向 80，值得验证 | Apatero 95% 仅限写真单人（v5 已通过）；男/女 LoRA 都训，覆盖双脸失败点（P8、决策 (c)） |

## 13. 来源

* Gate 1 评审报告：`comfyui-task-01-gate1-review.md`（v1）、`v2`、`v3`、`v4`、`comfyui-task-01-gate1-review-v5.md`（v5 KILL，P1–P9 来源）

* 验证备忘录：`comfyui-task-01-v5-verification.md`（InsightFace/MediaPipe/YuNet、Python 对齐、N1–N11 commit hash）

* 脸 80 依据核查：`comfyui-task-01-face80-evidence.md`

* 专项备忘与平行方案：`issue1`～`issue5`、`pony-parallel.md`、`wai-noobai-parallel.md`、`restrictions-adult.md`

* 秋叶 v3.2 三元组：https://developer.aliyun.com/article/1765587 ；B 站：https://space.bilibili.com/12566101 ；夸克：https://pan.quark.cn/s/64b808baa960

* 双人方法：漫剧 https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html ；Apatero https://www.apatero.com/blog/multi-character-scenes-two-locked-identities ；Latent Couple https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807

* 80 分依据：Apatero 叠加 95% https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ；Apatero 动漫三层栈 https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ；bootstrap https://locallyuncensored.com/blog/character-lora-training-local.html

* 环境与依赖：ComfyUI 系统要求 https://docs.comfy.org/installation/system_requirements ；Vast base-image https://github.com/vast-ai/base-image/blob/HEAD/README.md ；InsightFace PyPI https://pypi.org/project/insightface/ ；Gourieff #90 https://github.com/Gourieff/ComfyUI-ReActor/discussions/90 ；N1–N11 仓库 URL 见 §4 表

* 机器评分局限：AIFR https://arxiv.org/html/2611.15764v2 ；CHARIS https://arxiv.org/pdf/2511.08087 ；CLIP 多主体 https://arxiv.org/html/2603.26078