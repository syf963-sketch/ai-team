# ComfyUI 任务 01 — 新执行方案 v5（Gate 1 v4 KILL 后第四次重启）

- 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」
- 日期：2026-12-02（温哥华 2026-12-01 晚）；本文件定稿 2026-12-02 15:21 CST 之后，Gate 1 v4 重审 KILL 后由 Muse 协调写成
- 状态：**重启方案 v5，待 Gate 1 第五次重审。未通过、未租卡、未下载、未出图。今天只做文字方案。**
- 旧方案：`comfyui-task-01-final-plan.md`（v1，2026-12-02 13:41 CST KILL，作废）；`comfyui-task-01-final-plan-v2.md`（v2，2026-12-02 14:42 CST KILL，作废）；`comfyui-task-01-final-plan-v3.md`（v3，2026-12-02 15:09 CST KILL，作废）；`comfyui-task-01-final-plan-v4.md`（v4，2026-12-02 15:20 CST KILL，作废）。**四个旧文件都不改、不覆盖，只拿来对照。** 本文件只在 v4 的基础上改，不重写全部未改动的部分——未改动处以 v4 为准，改动处以本文件为准，冲突时以 v5 为准。
- 起草说明：**本方案不是某个 AI 一个人拍脑门写的。** 它是 v4 被 KILL 的三条反对意见逐条正面回答后拼起来的，每条结论都注明来源备忘或来源链接。Gemini 网页版没有起草本方案，所以由 Gemini 做 Gate 2 终审不算自己审自己（与 v1/v2/v3/v4 时的情形相同）。
- **Gemini 模型铁律（用户 2026-12-02 13:30 CST）：** 凡是 Gemini 网页版（Google AI Pro 订阅池）做的规划 / Gate 2 终审，必须手动选 **Gemini 4 Neon**（带 “New” 标志的最新模型），思考 High，绝不用 Auto、绝不用 Hydrogen。每次开新对话前先确认选择器上是 Neon。
- 用户仍欠的两样东西（本方案不编造，等用户给）：(1) 第一张新图的场景 / 动作 / 表情文字（测试一律先用图 4 宫殿大厅并排站立当占位场景）；(2) 第二张女参考图（真正换女测试用；目前没有，换女测试先用图 2 女的不同姿势当代理，只测流程，不冒充新女角色已定）。

---

## 0. 用户授权（写在最前面，审稿人判的就是这句授权）

**用户 2026-12-02 15:21 CST 补完整授权，原话：“未达 80 就换栈或停，不降线。”**

这是本方案第 0 条、最高优先级的事实，不是团队的立场、不是团队的推测、不是团队给自己开的后门。它的完整含义写死如下，审稿人（豆包 Pro，Gate 1 第五次重审）要判的正是**这句授权本身合不合理、可不可执行**，而不是判团队的立场：

1. **脸 80 是目标值，阶段 1 先测。** 终验脸 80 / 画风 90 是用户定的目标数字，团队的任务是先实测、测出真实天花板，再把实测数报给用户。测完之前，任何人不得说“这条路线能到 80”或“到不了 80”。
2. **未达 80 的决策边界写死，不留模糊空间：实测脸 <80，团队必须换栈或停。** 具体走 §5.1.6 换栈规则：阶段 1 全部栈都到不了 80，先试阶段 2 LoRA+FaceID 叠加栈；再不行就停。**绝不降线**——不把终线改成 75、70 或任何更低的数字；**绝不加协商档位**——v4 的 70 分最低准入线、75–79 三选一、70–74 两选一，**本文件全部删除**，一个字不留。
3. **改终线的只有用户一个人，团队无权自己改。** 但用户 15:21 的这句话本身就是他亲口给出的决策边界：未达 80 就换栈或停。团队执行这句话，不再向用户追问“能不能降线”——用户已经回答了：不能。
4. **依据核查的结果用户已经知道了。** `comfyui-task-01-face80-evidence.md`（2026-12-02）已核实：没有任何一条公开、可复现的依据能证明“动漫厚涂 + 双人同框 + FaceID/InstantID/PuLID + SDXL/Illustrious”这个完整场景下脸能稳定到 ≥80%。用户是在听完这个结论之后，先拍板“80 是目标值，先测再定线”（15:11 CST），再补完整授权“未达 80 就换栈或停，不降线”（15:21 CST）。所以 v5 不再假装“已经有依据证明能到 80”，也不再把“找不到依据”藏起来——**找不到依据这个事实本身，就是本方案的前提，写在 §1.1 里，审稿人可以直接判它。**
5. **如果审稿人认为这句授权本身不可接受，他应该判的是“用户这句授权不可接受”，并写明理由，而不是判“团队偷换目标”。** 团队没有偷换任何东西：原始需求里的 80 是用户定的，改成目标值是用户定的，补完整决策边界也是用户定的，三次都是同一人、同一句话的来源。本方案把授权的原文、时间、上下文全部写在这里，就是为了让审稿人判授权本身。

**与 v4 相比，v5 改掉的七件大事（不要再按 v4 跑）：**
1. **授权从“模糊的目标值”改成“带决策边界的完整授权”。** v4 的“80 是目标值，先测再定线”被审稿人判为模糊不可执行；v5 的“未达 80 就换栈或停，不降线”是用户 15:21 CST 亲口补完整的边界，70 分底线和 75–79/70–74 档位全部删除，阶段 1 只出二元判定（脸 ≥80 / <80、画风 ≥90 / <90）。
2. **阶段 1 样本量从每组 4 张改成每组 10 张、至少 2 种动作/场景**（用户 15:22 CST 同意）。图数和租卡时间翻倍以上，成本写在 §5.1 末尾。
3. **换栈规则写死（§5.1.6，用户 15:24 CST 定，第一种）：** 阶段 1 全部栈都到不了 80，先试阶段 2 LoRA+FaceID 叠加栈；再不行就停。备选栈范围锁死：阶段 2 叠加栈是唯一换栈目标，Pony/WAI/NoobAI 是阶段 1 的平行臂，不是换栈后路。
4. **OpenPose 硬约束化：** 强度改成硬约束值 1.0（不再是 0.6–0.8 区间），start 0.0，end 1.0；预校验不通过不许降强度，直接切 D2。动态蒙版绑定关键点从肩/髋扩展到脸框、肩、肘、髋、膝、脚踝，覆盖全身、随关键点实时更新。预校验 A/B 必须用与正式采样完全一致的全量参数。D2 增加头发、服装、配饰三类独立隔离蒙版。
5. **InsightFace 预案按核实结果诚实重写（§1.4）：** MediaPipe/YuNet 不能替代 B2/B3/PuLID（只给检测框，不给 512 维 embedding，无公开项目跑通过）；InsightFace 全死时 B2/B3/PuLID 记为“环境失败，未测”，不记 0 分；预案只能是固定版本/预编译 wheel/降级 + 预下载校验 antelopev2 与 buffalo_l 两套模型包；权重直跑层仅作研究性预案，标注未验证。
6. **本地云端对齐改走 B 方案（§1.3）：** A（本地秋叶包内强制复刻 Python 3.12）经核实不可行，作废；改走 B（云端 Vast 模板另建 py313 venv，向本地秋叶 Python 3.13.11 + Torch 2.13.0+cu130 对齐），B-full 首选，B-minimal 作降级备案并标注 Torch 分歧。本地版本只写 v3.2，不写“v3.2.7”（后缀未核实）。
7. **节点 N1–N11 按 commit 哈希锁定（§4）：** N8 仓库地址错误修正（gokayfem 404 不存在，改用 ComfyUI 原生 BiRefNet 为主、lldacing 版为备用，Muse 直接决定）；N5 修正（cubiq/PuLID_ComfyUI 是 SDXL 专用，Flux 版另有包）；N1 以 GitHub commit c9c5aef804c2 为准（Muse 直接决定）；N11 接受 kohya_ss 自带 sd-scripts v0.11.1，不独立锁定 0.13.1（Muse 直接决定）。

---

## 1. v4 KILL 三条反对的正面回答（v5 新增，本章是全文的裁决章）

### 1.1 反对 1 — 脸 ≥80%：用户授权已补完整，二元判定，不降线

**立场（写死，不许再含糊）：脸 80 是用户授权的目标值，阶段 1 是测量实验，只出二元判定；未达 80 就换栈或停，不降线。**

- Gate 1 v4 反对 1 说 v4 的授权“模糊不可执行”，团队增设的 70 分底线和 75–79/70–74 档位属于越权。**v5 的回答是：用户 2026-12-02 15:21 CST 已经把授权补完整了，原话“未达 80 就换栈或停，不降线”，写在 §0。** 70 分底线和全部协商档位已从本文件删除。审稿人要判就判这句授权本身。
- **依据核查的诚实结论（v5 不藏、不绕，直接写进方案，与 v4 相同，审稿人已在主张 14 里认可这种写法）：**
  - **找不到足够依据。** 没有任何一条公开、可复现的依据能证明“动漫厚涂 + 双人同框 + FaceID/InstantID/PuLID + SDXL/Illustrious”完整场景下脸能稳定到 ≥80%。
  - **最接近的两条，各有明确缺口：**
    - (a) Apatero《LoRA + IPAdapter Stack：95% 一致性配方》（https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ，2026-06-02）：LoRA 单独 83–85%、IPAdapter FaceID v2 单独 88–90%、两者叠加 **95%**（每种条件各 20 张图、同一批提示词、三种取景、0–3 分人眼量表换算，约 12 个人物）。**缺口：写真单人，不是动漫双人；95% 靠的是叠加栈，不是 FaceID 单独；评分是人眼 0–3 量表换算，不是 ArcFace 余弦。** 这条只支撑**阶段 2（LoRA + FaceID 叠加）**有希望到 80，支撑不了阶段 1 零样本，更支撑不了双人。
    - (b) Apatero《动漫角色一致性完整指南》（https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ）：“训练好的 LoRA + 加权提示词 + IPAdapter/ControlNet 三层叠加，跨生成 **80–90%** 一致性。”**缺口：80–90% 没有测量方法、没有样本量、没有逐张数据，只是一句总述，不可复现；前提是 LoRA（15–30 张图训练），且作者明说 Animagine XL“更灵活，也就更容易偏离角色”；没有双人同框的数字。** 这条只能当**方向性引用**，不能当达标证明。
  - **以下数字明确不许写进 v5 当证明（审稿人一查场景就会打回，写了就是造假）：** aiofm《FaceID 教程》的“80–90% 的时候认得出”（写真人设、无测量）；aiofm《PuLID vs InstantID vs FaceID》的 InstantID 0.78（照片论文 ArcFace 基准，且 0.78 本来就不到 0.80）；AIFR 论文的 90.2%（arXiv:2611.15764，测的是人脸识别、不是生成，90.2% 靠的是一个不在本任务技术栈里的新恢复模块）。**AIFR 只能用来解释“为什么照片数字不能套动漫”（原始 ArcFace 在动漫肖像上只有 66.1%），不能用来证明生成能到 80。**
  - **双人部分没有任何数字依据。** Apatero 双人指南（https://www.apatero.com/blog/multi-character-scenes-two-locked-identities ）只讲方法（区域提示词 / 蒙版二遍），一个数字都没有；其余双人指南同样只有方法、没有分数。v5 大纲里双人只能写“方法有公开指南支撑，分数待实测”，不写“能稳定到 80”。

**阶段 1 测量实验的写法（只出数字 + 二元判定，不下协商结论）：**

| 阶段 1 要测什么（按顺序） | 怎么测 | 出什么数字 |
|---|---|---|
| M-0 InsightFace 能不能认出动漫脸 | 见 §1.4 D-0：加载 FaceAnalysis（`buffalo_l` / `antelopev2`），用图 2/图 3 紧裁脸图各测一次；Reelune 反证在先（“人脸检测类方法在插画上跑不起来”），测不通是大概率事件之一，不许假装一定能认出 | 认出 / 认不出 + 检测置信度，记进日志 |
| M-1 B0（Plus + Plus Face，不依赖 InsightFace）天花板 | 每人 10 张（5 张场景 A + 5 张场景 B，见 §5.1），同提示词、同 seed、同 1216×832，Muse 按 §7 的 6 维表盲比打分，取中位数 | 脸维中位数、画风维中位数、离 80 差几分 |
| M-2 B1（Plus + FaceID）天花板 | 同上，只在 InsightFace 可用时测 FaceID 部分 | 同上 |
| M-3 B2（Plus + InstantID）天花板 | 同上，只在 InsightFace 可用时测 | 同上 |
| M-4 B3（Plus + PuLID SDXL）天花板 | 同上，只在 InsightFace 可用时测 | 同上 |
| M-5 A-control（单图直训对照，只跑一次） | 同 v4，只为实证单图直训行不行，不作主路线；每权重 10 张（5 张场景 A + 5 张场景 B） | 同上，不改变测量结论 |

**测完之后怎么办（二元判定表，测完按表走，定线的人是用户，不是团队；协商档位已全部删除）：**

| 阶段 1 实测结果（最好那条路线，脸维中位数 + 画风维中位数） | 团队写什么结论 | 下一步（写死） |
|---|---|---|
| **脸 ≥80，且画风 ≥90** | “目标值 80/90 已测到，提请用户确认为终线” | 用户确认 80/90 为终线后，按原计划进双人（§5.3）和阶段 2（§6） |
| **脸 ≥80，但画风 <90** | “脸已到线、画风未到线，实测画风是 X 分，差 Y 分” | **停下来，报用户**，由用户定：调风格分支 / 换底模对照臂 / 接受实测画风。团队不许自己降画风线 |
| **脸 <80（无论画风多少）** | “目标值 80 未测到，实测天花板是 X 分，差 Y 分，差在 Z 维” | **走 §5.1.6 换栈规则：先试阶段 2 LoRA+FaceID 叠加栈；再不行就停。绝不降线，绝不加档位。** |
| **InsightFace 全部预案试完还不通** | “阶段 1 测量不完整（B2/B3 未测，D-0～D-3 已全部试过，日志见附），天花板是部分天花板” | 按 §1.4 D-4 走（停下来，报用户三选一）。**不许写“阶段 1 通过”，不许写“阶段 1 失败”** |

- **这张表本身就是给 Gate 1 第五次重审判的：** 审稿人不需要再问“天花板低于 80 怎么办”，表里已经写死了谁定、怎么定；他要判的是“这张表 + §0 的用户授权合不合理”，不是“方案有没有提前证明 80”。
- **阶段 2 的开工条件（写死）：** 只有三种情况能开阶段 2——(i) 阶段 1 测到脸 ≥80 且画风 ≥90，用户确认为终线；(ii) 阶段 1 全部栈脸 <80，按 §5.1.6 换栈规则进入阶段 2（试叠加栈）；(iii) 用户明确指示开阶段 2。**阶段 2 宣称有到 80 的路径，依据只有一条：Apatero 单人写真叠加 95%（§1.1 (a)）。** 动漫双人部分仍无依据——阶段 2 的结果本身就是验证，训完重测，测不到就停（按 §0 授权），回 §5.1.6，不许把“阶段 2 有希望到 80”写成“阶段 2 能到 80”。

### 1.2 反对 2 — 双人 D1：OpenPose 硬约束化、动态蒙版扩到全身关键点、D2 隔离扩到头发/服装/配饰

**裁决（写死）：v4 的三处漏洞都改，改完 D1 还是主路线，D2 是并列主路线。**

**改 1 — OpenPose 强度改成硬约束值 1.0，不再是 0.6–0.8 区间：**

- v4 的 OpenPose 强度是 0.7 起步、扫 0.6/0.7/0.8，审稿人指出“0.6–0.8 不是硬约束，全程低权重控制仍无法完全避免站位偏移、肢体交叉”——这个指出是对的，v5 采纳。**v5 的 OpenPose 参数写死：强度 1.0（硬约束），start 0.0，end 1.0（采样全程约束站位）。不扫 0.6/0.7/0.8，不设强度区间。**
- **预校验不通过不许降强度：** 强度 1.0 下预校验 A 或 B 不通过，出路只有三条（按顺序）：(1) 调骨架（换来源、重提 DWPose）；(2) 调区域提示词（左右位置词加粗，例如 `(standing on the left:1.2)`）；(3) 两轮还不过，**D1 记为“前置条件不成立”，直接走 D2，不要降强度重测、不要“先出几张看看运气”。** v4 重审报告 §4 2.3 写的“0.6–0.8 不通过再升到 1.0”已被本条取代——v5 从一开始就是 1.0，没有低权重可升。
- **硬约束的代价诚实写明：** 强度 1.0 可能把人物锁僵、表情放不开，这是 D1 的已知代价，不藏着。代价由打分表第 6 维（姿势自由度）量出来：如果 D1 在 1.0 下第 6 维中位数明显低于 D2，取分高的那条当双人主路线（见 §1.2 改 4），而不是把强度降回去。**降强度不是选项。**
- 骨架来源不变（见 v4 §1.2）：首选从图 4 提取 DWPose/OpenPose，存为 `pose_fig4.png`（骨架图）和 `pose_fig4.json`（关键点坐标）；备选构图草稿提取；再备选手画站位框。**不许从图 2 / 图 3 生成姿势**，不许用单人姿势拼成双人骨架。图 4 只提供姿势，不提供脸、头发、服装——骨架图里只有线条，没有人物像素，不违反“图 4 不进参考图节点”。
- ControlNet 用 **ControlNet Union SDXL 1.0**（`diffusion_pytorch_model_promax.safetensors`，2.51 GB，已核实，N10 只下 promax 版）或专用的 OpenPose ControlNet（二选一，云端第 1 步核对哪个在 Manager 里，记下来，不要现装现猜）。预处理器是 DWPose / OpenPose。

**改 2 — 预校验 A/B 必须用与正式采样完全一致的全量参数：**

- **预校验分两道，缺一道 D1 就不开采样：**
  - **预校验 A（裸生成站位校验）：** 先跑一张不带脸 ID 的 OpenPose 空跑图（只开 ControlNet OpenPose + 区域提示词，不带 IPAdapter/FaceID/PuLID），Muse 看图数三件事：(a) 是不是两个人；(b) 女是不是在左、男是不是在右；(c) 两个人身体有没有重叠、有没有第三个人。三件事全对才算通过。量化标准不变：女头中心必须在画面中线（x = 608）左侧、男头中心必须在中线右侧；两人身体 bounding box 的重叠面积不得超过较小那个 box 的 10%；头数 >2 直接不通过。
  - **预校验 B（正式权重站位校验）：** 预校验 A 通过后，**加载正式的 ID 权重（IPAdapter-Plus 0.6–0.7 + FaceID 0.6–0.7）与风格分支（图 1，0.5）**，再跑一张正式权重下的站位校验图（只跑 1 张，不计入 10 张正式测试），Muse 按同一套量化标准再数一遍（两人、女左男右、重叠 ≤10%、无第三个人），**并且**检查两张脸的 bounding box 有没有超出各自的动态蒙版范围（见改 3）。**预校验 B 通过，才算 D1 的前置条件全部成立，才能开 10 张正式采样。** 预校验 B 不过 → 按改 1 的三条出路走；两轮还不过，D1 记为“前置条件不成立”，不许开采样，直接走 D2。
- **全量参数写死（v4 审稿人 §4 2.1 的要求，逐字执行）：预校验 A 和 B 都必须用与正式采样完全一致的步数、CFG、随机种子、所有权重参数，跑完全量采样后再校验站位。禁止用短步数、降 CFG、改 seed 的“轻量预校验”代替全量预校验。** 预校验图本身不计入 10 张正式测试，但它的参数必须和正式测试一字不差，参数不同、校验作废。
- **预校验 A 和 B 都不通过的出路（按顺序）：** (1) 调骨架（换来源、重提 DWPose）；(2) 调区域提示词（左右位置词加粗）；(3) 两步都调完、重跑两轮还不过，**D1 记为“前置条件不成立”，直接走 D2，不要“先出几张看看运气”。**

**改 3 — D1 的动态蒙版绑定关键点从肩/髋扩展到全身：**

- v4 的 D1 动态蒙版只绑肩/髋关键点，审稿人指出“未覆盖脸、肘、膝等易错位节点，采样中姿态局部偏移时会直接导致 IPAdapter 区域错配”——这个指出是对的，v5 采纳。**v5 的 D1 蒙版写死：以 OpenPose 骨架的脸框、肩、肘、髋、膝、脚踝全部关键点为锚点，动态生成每人的区域蒙版。** 具体做法：取每人的脸框 + 左肩/右肩/左肘/右肘/左髋/右髋/左膝/右膝/左踝/右踝关键点，外扩一圈（头顶向上扩到头顶关键点、脚底向下扩到脚踝关键点、左右各扩关键点间距的 15%），生成该人的多边形蒙版，覆盖全身；蒙版随骨架动，骨架换姿势蒙版跟着换，不许用固定左右半幅当遮罩。**IPAdapterRegional 的每区提示词只写那个人，区域 = 该人的动态蒙版，不是固定左半/右半。**
- **动态蒙版的校验（写死）：** 预校验 B 里同时检查：两张脸的 bounding box 有没有超出各自的动态蒙版；两人动态蒙版的重叠面积有没有超过较小那个蒙版的 10%。**有一项超了，预校验 B 不通过，调骨架 / 蒙版外扩比例，重跑预校验 B。**
- **动态蒙版能不能生成，未核实：** v4 已诚实记录（§10-27），v5 不改这句。云端第 1 步核对时先跑一张动态蒙版的空跑图，蒙版生成不了或 Regional 不认，就走 D2（先构图、后锁脸），不要现改节点。
- **静态遮罩的去向：** 固定左右半幅遮罩从 D1 里删除，不再作主路线。**它只保留在 D3 里**（D3 是“定格男、补画女”，本来就是按半幅分的，那是 D3 自己的机制，不是 D1 的遮罩）。

**改 4 — D2 从“兜底”升为并列主路线，隔离扩到头发/服装/配饰：**

- **D2（先构图、后锁脸）与 D1 是并列主路线，不是 D1 的备胎。** 云端第一天双人测试的顺序写死：**先跑 D1（OpenPose 1.0 硬约束 + 动态蒙版 + Regional），再跑 D2（先构图、后逐人蒙版重绘），两条都跑 10 张、都按 §5.3 的双人关口打分，取分高的那条当双人主路线进阶段 2。** D1 前置不成立（骨架/预校验 A/B 不过）时，只跑 D2，D2 就是唯一主路线。
- D2 的做法（v5 改）：第 1 遍只用区域提示词（不带脸 ID）出双人构图，挑构图最对的一张冻结；第 2 遍按实际位置画**四类独立隔离蒙版**，逐人蒙版重绘（男只用男的 FaceID/InstantID，女只用当前女的 FaceID/InstantID），去噪 0.4–0.5，另一人全程被蒙版挡住；最后 FaceDetailer 一遍。**四类蒙版写死：(a) 脸部蒙版 = FaceDetailer bbox 向内缩 10%（只留脸核心，不含头发边缘）；(b) 头发蒙版 = 该人头发区域（按实际发丝范围画，不含对面头发）；(c) 服装蒙版 = 该人服装区域（裙/袍/肩甲/腰带各自圈定）；(d) 配饰蒙版 = 该人配饰区域（琵琶、金流苏等）。每类蒙版只绑定对应人物的特征参考，蒙版外区域在重绘时全程锁定，不许动。** 去噪 0.4–0.5 是起点，换姿势时重测，不要凭感觉调。换女时只重做女的那四类蒙版重绘，男的那四类不动。
- D3 的定位不变（备用，仅并排不重叠，定格男、补画女）。D4/D5 不变（D4 PuLID Flux II 对照只跑一次——但见 §4 N5 修正，Flux 版包未核实，跑之前先核实；D5 Unblend 探索 4 张）。

**四臂同理（Animagine / Pony / WAI / NoobAI 的 D1 都要这两道预校验 + 动态蒙版 + 硬约束 1.0）：**

| 臂 | OpenPose 前置 | 各臂只换什么 |
|---|---|---|
| Animagine（主） | 强度 **1.0 硬约束**，start 0.0，end **1.0**；预校验 A + B 都要过（全量参数） | CFG 5、CLIP skip 默认、Euler a 25–28 步 |
| Pony | 同上，强度 **1.0 硬约束**，end **1.0**；**注意：** OpenPose 节点与 Pony 的 CLIP skip -2 有没有冲突，**未核实**，云端第 1 步核对时记下，冲突就走 P-D2 | CFG 7、CLIP skip -2、Pony 方言 score 串、Euler a 25 步 |
| WAI v16 | 同上，强度 **1.0 硬约束**，end **1.0**；CLIP skip 2（见 WAI 文件 §1-A 冲突说明，先按 2 跑） | CFG 6、CLIP skip 2、Illustrious 方言、Euler a 25 步 |
| NoobAI Eps-pred 1.1 | 同上，强度 **1.0 硬约束**，end **1.0**；区域提示词可用自然语言句子写（NoobAI 的真优势），但骨架、预校验、动态蒙版标准不变 | CFG 5.5、CLIP skip 2、标签+自然语言混写、Euler a 28 步 |

- **来源补上（链接本身写进大纲，不只写名字）：** 漫剧双 IP-Adapter（IPAdapterRegional + 遮罩）：https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html ；Apatero 双人锁身份（区域提示 / 蒙版二遍 / 先构图后锁脸；“ControlNet definitively establishes where each figure appears”）：https://www.apatero.com/blog/multi-character-scenes-two-locked-identities ；Latent Couple / Latent Couple Pose（区域条件 LoRA + OpenPose ControlNet）：https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807 。**这三条来源证明的是“OpenPose + 区域提示 + 蒙版”这套组合是创作者实测过的，不证明“本任务的 D1 一定能过”——D1/D2 能不能过，由 §5.3 的 10 张实测回答。**

### 1.3 反对 3（一）— 本地云端对齐：A 作废，改走 B（云端另建 py313 venv 向本地对齐）

**先诚实承认三件事（不承认，后面全错）：**

1. **本地版本三元组属实，但只对应 v3.2，“v3.2.7”后缀未核实。** 阿里云开发者社区文章原文：“秋叶aaaki ComfyUI 2026年8月整合包v3.2正式发布！全面升级Python 3.13.11、PyTorch 2.13.0+cu130及ComfyUI v0.30.2……解压即用，无需环境配置。”（https://developer.aliyun.com/article/1765587 ）因此 Python 3.13.11 / Torch 2.13.0+cu130 / ComfyUI v0.30.2 属实（对应 v3.2）。但文件 `ComfyUI-aki-v3.2.7z` 里的“.7”后缀，读到的资料里没有独立佐证，**写“未核实”，v5 全文只写 v3.2，不写 3.2.7**，等用户确认文件版本后补写。秋叶 B 站空间（https://space.bilibili.com/12566101）与 Quark 盘（https://pan.quark.cn/s/64b808baa960）本次未成功打开原文核对，也列为未核实。
2. **A（本地秋叶包内强制复刻 Python 3.12）经核实不可行，作废。** 原因有三条，都有依据：(a) 秋叶启动器只调用包内 `python_embeded\python.exe` 及其 pip，本地另装 Python 3.12 对启动器毫无作用；(b) 包内换版本等于重建整个环境（`Lib\site-packages` 里所有编译扩展都是按 cp313 编译的），且没有任何秋叶官方说明或第三方实测讲过这条路跑通过；(c) 旁路另建 py312 venv 等于绕过秋叶启动器和 `python_embeded`，与用户“用秋叶包本身”的要求直接冲突，且用户已确认基本只在手机上用 Muse、不会自己登录操作软件——这条路在操作上不可持续。Gate 1 v4 重审报告 §4 3.4 条要求的“本地必须独立搭建与云端完全一致的 Python 3.12 环境”**本文件不执行**，因为核实证明它不可行；替代方案是 B（见下）。
3. **Vast 官方 ComfyUI 模板只含核心程序，未预装本方案所需的第三方节点。** v5 不再写“原样跑通”，改成“模板 + 另建 py313 venv + Manager 现装节点清单 + 安装脚本”（见 §4）。

**对齐规则（写死，v5 采用 B，A 已作废）：**

1. 基准版本 = 本地秋叶 ComfyUI-aki **v3.2**：Python 3.13.11、Torch 2.13.0+cu130、ComfyUI v0.30.2（“v3.2.7”后缀待用户确认文件版本后补写，核实中未独立证实，暂不写入）。
2. 本地禁止任何环境手术：不得替换、降级或重建秋叶包的 `python_embeded`，不得在本地另建 Python 3.12 环境跑任务；本地秋叶包只负责按原样启动、出图对照。
3. 云端 Vast.ai 官方 ComfyUI 模板必须新建独立 venv `/venv/py313`（Python 3.13.11、Torch 2.13.0+cu130），跑同一 ComfyUI commit、同一套 custom_nodes（N1–N11）、同一批模型；模板自带的 `/venv/main`（Python 3.12 / Torch 2.10）原样保留作回滚，不得删除、不得覆盖；Supervisor 启动命令仅把解释器路径改为 `/venv/py313/bin/python`。
4. 前置验证关（Gate 1 的一部分）：InsightFace 0.7.3 必须在云端 py313 上装通，且 `FaceAnalysis` 实际检出 `CUDAExecutionProvider`、ReActor/FaceID smoke test 走 GPU；未通过则停在 Gate 1，不得降级、替换或绕过。
5. 唯一允许的降级是 B-minimal：若宿主机驱动 <580 导致 Torch cu130 无法运行，云端可退为 Python 3.13.11 + Torch 2.10 cu128，但须在 v5 运行记录中明确标注 Torch 分歧（云 2.10 cu128 / 本地 2.13.0 cu130），且 Stage 1 全部基线在该环境上重测，不得沿用 v2 分数。
6. 冻结记录：每次云端运行须记录 `python --version`、完整 `pip freeze`、ComfyUI commit、custom_nodes 清单；两边版本号不一致时，任何跨边数值比较须标注版本分歧为已知因素。

**B 的具体步骤（在 Vast.ai 官方 ComfyUI 模板实例上执行；每步都要留验收输出，任何一步失败即停，不跳步）：**

0. **选机与基线记录。** 租实例后先执行 `nvidia-smi`（记录驱动版本；B-full 的 cu130 要求驱动支持 CUDA 13，Vast 文档称 cuda-13.x 镜像需驱动 ≥580——低于此则 B-full 不可直接上，改走 B-minimal）、`/venv/main/bin/python --version`（应为 3.12）、`pip list | grep -E '^(torch|insightface|onnxruntime)'`，并把 `/workspace/ComfyUI` 的 ComfyUI commit 与 custom_nodes 清单（N1–N11）原样记录。另打开 `/opt/supervisor-scripts/comfyui.sh` 与 `/etc/supervisor/conf.d/comfyui.conf` 核对启动命令原文（本次未读到，不得按想象改文件）。
1. **停掉模板自带的 ComfyUI，保留回滚。** `supervisorctl stop comfyui`；备份上述两个 supervisor 文件与 `/venv/main` 的 `pip freeze`。**`/venv/main` 全程不动**，作为回滚环境。
2. **新建 py313 venv。** 用镜像自带的 uv 创建（Vast 自己的 Dockerfile 就用 `uv venv -p 3.12` 建过第二个 venv，这是官方镜像内“另建一个不同 Python 小版本的 venv”的直接先例，B 的做法与之同构，只是把 `-p 3.12` 换成 `-p 3.13`）：`uv python install 3.13.11`（如 uv 在该实例上不能精确取到 3.13.11，以实测输出为准，记录实际 patch 版本）后 `uv venv -p 3.13.11 /venv/py313`；验收 `/venv/py313/bin/python --version` 输出 3.13.11。
3. **装 Torch（B-full 优先）。** 在新 venv 内 `pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130`；验收 `python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"` 应为 2.13.0+cu130 / 13.0 / True。**若 cu130 失败或驱动 <580**：改走 B-minimal，`pip install torch==2.10.0 … --index-url https://download.pytorch.org/whl/cu128`，并在运行记录里明确标注“Torch 未对齐（云 2.10 cu128 / 本地 2.13.0 cu130）”，Stage 1 基线必须在该环境上重测，不得沿用 v2 的数值。
4. **装同一套 ComfyUI 与节点。** 复用 `/workspace/ComfyUI` 的代码（与模板同步来的同一份，不另克隆不同版本；如需克隆，按 Dockerfile 的做法以同一 `COMFYUI_REF` checkout），在新 venv 内按 Dockerfile 的做法安装 `requirements.txt`（先剔除其中 torch 系 pin，避免冲掉第 3 步的 Torch），再逐个安装 N1–N11 custom_nodes 及其 `requirements.txt`；逐个记录 `import` / 节点加载是否成功。
5. **InsightFace 验证关（B 的生死关，不可跳过、不可偷换）。** 先装构建工具（cmake、C++ 编译器，具体 apt 包名以实例实际为准）；在新 venv 内尝试从源码装 `insightface==0.7.3`；再按 CUDA 配对装 onnxruntime-gpu（cu130 用 ≥1.27 的 CUDA 13 构建；cu128 用 1.26.0），卸载掉 CPU 版 onnxruntime 避免共存；验收三项缺一不可：① `python -c "import insightface; print(insightface.__version__)"` 成功；② `FaceAnalysis` 实际可用 provider 含 `CUDAExecutionProvider`；③ 一个 ReActor/FaceID smoke workflow 能跑通且走 GPU（不是 CPU 慢跑）。**若 0.7.3 源码构建失败**：可另起一次实验装 insightface 2.1（py3-none-any wheel），但须单独验证各 face 节点 API 兼容性，通过前不得把 2.1 写进 v5 定稿；**若两条路都失败，B 在此节点上失败，停在 Gate 1，如实上报，不得改用 MediaPipe/YuNet 冒充 InsightFace 跑分**（那是另一个待验证事项，不在本核实范围内）。
6. **改 Supervisor 指向新 venv 并重启。** 把第 0 步核对过的启动脚本里的解释器路径由 `/venv/main/bin/python` 改为 `/venv/py313/bin/python`（只改解释器路径，不改端口/参数；模板默认 ComfyUI 参数为 `--disable-auto-launch --enable-cors-header --port 18188`），`supervisorctl reread && supervisorctl update && supervisorctl restart comfyui`，验收 `supervisorctl status` 与 18188 端口响应、`ps` 确认进程确为 py313。
7. **冒烟与冻结记录。** 先跑 Q1 单人 B1 一张图冒烟（不是批量），通过后再做 Stage 1；最后冻结记录：`python --version`、`pip freeze`（torch / insightface / onnxruntime / 各节点版本）、ComfyUI commit、custom_nodes 清单，存入运行记录。建议把跑通的这套做成 Vast 自定义模板保存（模板文档原文：“Templates can't be changed directly, but you can easily make your own version! … save it as your own template.”），避免每次重租都重建。

**B 的风险清单（写死，执行时逐项核对）：**
1. **InsightFace 0.7.3 在 Linux py313 上无公开预编译轮子**，须源码构建；构建可能因 onnx 构建依赖 cmake 而失败，或装上后 onnxruntime-gpu 与 CUDA 配对错误导致 ReActor 回落 CPU（Gourieff Discussion #90 的 Windows 前例：py313 + onnxruntime 1.22.1/1.22.0 下 ReActor 能跑但不用 CUDA、改走 CPU 且慢得多）。这是 B 唯一可能导致整体失败的点。Linux 是否同样出现**未核实**；B 的验证关必须包含“`FaceAnalysis` 实际检出 CUDAExecutionProvider 且 ReActor/FaceID smoke test 走 GPU”，不能只以 `import insightface` 成功为准。
2. **cu130 的驱动门槛**：宿主机驱动 <580 时 B-full 不成立，只能退 B-minimal，Torch 仍分歧。
3. **Supervisor 启动脚本原文未读**：若其启动逻辑不止一行 python 命令（如含 wrapper、环境变量、API wrapper 联动），第 6 步须按原文调整，不可硬套。
4. **Provisioning 时序**：若用 `PROVISIONING_SCRIPT` 在首次启动时建 venv，须确认它在 ComfyUI 服务启动前/后执行，否则会出现“建好了但服务仍跑旧 venv”或端口冲突；稳妥做法是先停服务再建（第 1 步）。
5. **节点逐个兼容**：ComfyUI 官方只保证本体对 3.13“very well supported”，N1–N11 每个节点在 py313 下须逐个验收，某个节点缺 cp313 轮子时不得全局降级。
6. **数值可比性**：Torch 2.13 vs 2.10 即使都跑通，生成数值也可能有细微差异；Stage 1 基线必须在 B 环境上重测，不得把 v2（py312/Torch 2.10）云端跑过的分数直接当作 B 环境的分数。
7. **时间与费用**：全新 venv + Torch + 全部节点是一次性重装（数 GB 下载 + 编译），发生在按小时计费的 GPU 实例上；做成自定义模板保存是一次性止血办法，未做之前每次重租都重复花这笔钱。
8. **操作面优势（也是选 B 的理由之一）**：云端全程是 Muse 可控的 root 容器操作；本地 A 则要求用户本人在新电脑上动手术，而用户已确认基本只在手机上用 Muse、不会自己登录操作软件——B 不依赖用户动手。

**对齐表（云端 vs 本地，逐项对照，v5 采用 B 之后重写）：**

| 项 | 云端（Vast.ai，租卡当天实测为准） | 本地（秋叶 v3.2，新电脑到货后复核为准） | 对齐方法 |
|---|---|---|---|
| Python | **3.13.11**（`/venv/py313/bin/python`，B-full/B-minimal 同；模板自带的 `/venv/main` 是 3.12，只作回滚） | **3.13.11**（秋叶包快照 v3.2，已核实；“v3.2.7”后缀未核实） | **版本相同。** 云端向本地对齐，不再是 v4 的“云 3.12 / 本地 3.13 功能对齐” |
| Torch / CUDA | Torch **2.13.0+cu130**（B-full）；B-minimal 时 2.10.0+cu128（须标注分歧） | Torch **2.13.0+cu130**（秋叶包快照 v3.2） | B-full 时版本相同；B-minimal 时标注分歧、Stage 1 基线重测 |
| ComfyUI 核心 | 与本地同一 commit（复用 `/workspace/ComfyUI` 的代码，不另克隆不同版本） | **v0.30.2**（秋叶包快照 v3.2） | 租卡当天记下云端实际 commit；差一个小版本以内算“对齐”，差两个大版本以上要报用户 |
| 操作系统 | Linux Docker（Vast 官方模板） | Windows（秋叶包是 Windows 包，.exe 启动器） | **云端不搬.exe，本地不搬 Docker。** 两边只共享三样东西：节点清单、工作流 JSON、模型文件。路径不同是正常的（云端 `/workspace/ComfyUI/models/…` vs 本地 `D:\AI_Tools\ComfyUI-AKI\ComfyUI\models\…`），复核时按 §4.5 的路径对照表逐项对，不要凭记忆填 |
| 节点 | N1–N11 按 §4 锁定表（commit 哈希为准）逐个装进 py313 venv，逐个记录加载是否成功 | 秋叶包预装的节点版本（新电脑到货后在包内核对，记下来） | **锁定方法见 §4。** 两边节点版本不一致时，先看“工作流能不能跑”，能跑就不追版本号；不能跑时，按“云端版本”还是“本地版本”二选一，不要两个版本混装 |
| 模型文件 | MUST-A + MUST-B，约 18–20 GB（见 §8） | 同一批文件，按 §8 清单重下（LATER 组 L1 秋叶包 2.8G 除外，那是包本体） | **按 SHA256 / 文件大小逐项核对**，不要只看文件名。下载后 `ls -lh` + SHA256 记进日志（WAI 文件已记 SHA256，见 WAI 文件 §1-A） |
| InsightFace | 云端按 §1.4 完整测试预案走 + §1.3 第 5 步验证关（0.7.3 源码构建，CUDAExecutionProvider 实测） | 本地秋叶包内 InsightFace 是哪个版本，**未核实**，新电脑到货后核对 | 本地复核时重测一次 FaceAnalysis 能不能认出图 2/图 3 的脸；认不出就走本地的 Plus 退路，不要现装现猜 |
| 秋叶启动器私有补丁 | 云端没有（Linux Docker 模板无秋叶启动器） | 秋叶包启动器内部署的私有补丁 / 独立 Python 环境，**未核实** | 本地复核时（L-1）把启动器实际行为记下来：它调的是哪个 Python、装了哪些私有补丁；与云端对不上的地方记为“本地特有”，不要硬说“云端也有” |
| 系统级依赖 | 云端 Docker 镜像自带（`build-essential`、`cmake` 等，以租卡当天实测为准）；源码编译 InsightFace 0.7.3 需要的系统依赖，第 0 步先核对，没有就 `apt-get install` 装上、记进锁定文件 | Windows 秋叶包自带运行库（以新电脑到货后实测为准） | 本地不编译，用 Gourieff 的 cp313 win_amd64 轮子（第三方轮子，非官方 PyPI 发布） |

**依赖锁定怎么做（写死，不是“记下来就行”）：**

1. **云端第 1 步结束时，必须产出三份锁定文件，存进 `/workspace`，当天备份时一起带走：** (a) `/workspace/env-freeze-py313.txt`（`/venv/py313/bin/python -m pip freeze` 的完整输出，不要只抄几个包）；(b) `/workspace/nodes-py313.txt`（ComfyUI-Manager 里每个已装节点的名称 + 版本 + commit hash，能导出的导出，不能导出的截图/列表）；(c) `/workspace/models-sha256.txt`（§8 每个 MUST 文件的文件名 + 大小 + SHA256，下载时逐项算，不要事后补）。
2. **`/venv/main`（py312 / Torch 2.10）原样保留作回滚，同样产出三份回滚记录**（`/workspace/env-freeze-py312-rollback.txt`、`/workspace/nodes-py312-rollback.txt`），但模型 SHA256 与 py313 环境共用同一批文件，不用重算。
3. **版本写死的规则：** 锁定文件里**写死**的是：Python 大版本（3.13 两边）、Torch 大版本（2.13 B-full / 2.10 B-minimal 须标注）、ComfyUI 核心版本（实测值）、IPAdapter-Plus / FaceID / InstantID / PuLID / ControlNet Union / FaceDetailer / BiRefNet 这七个关键节点的版本（实测值）。**只写范围、不写死**的是：`onnxruntime-gpu`（随 InsightFace 版本走）、`pip` / `setuptools` 这类工具包、以及任何“Manager 自动装最新版”的节点——这些只记实测值，不锁死，下次租卡以实测为准。
4. **工作流锁定：** 每张保留图的工作流 JSON 随 PNG 元数据一起备份；工作流文件名加版本号（v5 用 `char_style_unify_sdxl_v5.json`，不要覆盖 v4 的 `char_style_unify_sdxl_v4.json`）。**工作流 JSON 就是跨环境迁移的合同**——云端跑通的那份 JSON，原样拿到本地，本地复核时只改模型路径，不改节点参数。

**云端跑通后回本地要复核哪几项（复核清单 L-1～L-9，逐项打勾，缺一项就不算“搬回本地成功”）：**

| # | 复核项 | 通过标准 | 不过怎么办 |
|---|---|---|---|
| L-1 | 秋叶包实际版本 | 解压后核对 ComfyUI / Python / Torch 实际版本，记下来；与 §1.3 对齐表对照；同时记下秋叶启动器调的是哪个 Python、有没有私有补丁 | 实际版本与更新文字不符（例如不是 3.13.11）→ 以实际版本为准，更新对齐表，不要硬凑；启动器行为与云端对不上的地方记为“本地特有” |
| L-2 | 模型文件 | 按 §8 清单 + `models-sha256.txt` 逐项核对文件名、大小、SHA256，缺的按清单重下 | SHA256 对不上 → 重下那一个文件，不要全批重下 |
| L-3 | 节点清单 | 秋叶包内节点与云端 `nodes-py313.txt` 逐项对照，缺的装、多的记下来 | 缺的节点在 Manager 里装不上 → 先记下来，用替代节点顶，不要现猜；装完重跑冒烟 |
| L-4 | 工作流 JSON | 云端那份 `char_style_unify_sdxl_v5.json` 原样拖进本地 ComfyUI，只改模型路径（Windows 路径），不改节点参数 | 节点缺失 / 参数不认 → 按云端版本装节点，重跑；还不行就回云端环境复核，不要在本地现改工作流 |
| L-5 | 冒烟图 | 本地跑一张 Animagine 纯文生图冒烟（同 v4 §4 第 1 步 1-3：Euler a、25 步、CFG 5、1216×832、batch 1，不带 IPAdapter/FaceID/ControlNet） | 冒烟图出不来 → 停下来，抄日志、截图，报用户；不要在本地就地升级 Python/Torch |
| L-6 | 脸锁复核 | 本地跑一张带 FaceID 的单人图（同云端 B1），Muse 按 §7 打分，与云端同一组 10 张并排比 | 脸分掉 10 分以上 → 先看 InsightFace 状态（L-7），再看节点版本差，不要直接判“本地不行” |
| L-7 | InsightFace 本地状态 | 本地加载 FaceAnalysis（`buffalo_l` / `antelopev2`），用图 2/图 3 紧裁脸图各测一次 | 认不出 → 走本地 Plus 退路（B1），不要现装现猜；认得出但 FaceID 节点不认 → 记下来，报用户 |
| L-8 | 显存 / 卸载 | 本地跑一张 1216×832 双人 D1（带 OpenPose + Regional），记显存峰值和耗时，与云端同一组并排比 | OOM → 按 §4 卸载梯子一级一级加；秋叶启动器里的卸载开关叫什么，**未核实**，以启动器实际选项为准，不要把云端的参数名直接抄到本地启动器上 |
| L-9 | 终图复现 | 本地按同一 seed、同一工作流、同一提示词，重出一张云端最好的终图，Muse 按 §7 打分 | 分差超过 5 分 → 先看 seed / 权重 / 路径有没有抄错，再看节点版本差；还对不上就记为“本地复现失败”，云端那张仍是交付候选，不要硬说本地那张也过了 |

- **复核不过的通用出路（按顺序）：** (1) 先对锁定文件（L-1～L-3），缺什么补什么；(2) 再跑冒烟（L-5），冒烟不过不要进脸锁；(3) 冒烟过了、脸锁不过（L-6/L-7），走 Plus 退路，不要现改工作流；(4) 三步都走完还不过，**停下来报用户**，由用户决定是“云端继续跑、本地只当备份”还是“本地重装秋叶包再复核”。**不许在本地就地升级 Python/Torch、不许自建 Docker 镜像去套本地 Windows 包。**
- **时间点写死：** 本地复核只在“云端跑通 + 本地新电脑到货”之后做，**今天不做、明天租卡时不做**。今天只做文字方案，不租卡、不下载、不执行。

### 1.4 反对 3（二）— InsightFace 预案：诚实写“不能替代”，不写假合规

**先说结论（写死）：审稿人 §4 3.1 的字面要求——“补全替代依赖方案（MediaPipe / YuNet + InstantID / PuLID 适配规则，确保不依赖 InsightFace 仍可完整运行）”——技术上做不到。v5 不假装做到，改写诚实的替代处理：B0/B1-Plus 不依赖 InsightFace 可以跑；B2/B3/PuLID 硬依赖 InsightFace，InsightFace 全死时记为“环境失败，未测”，不记 0 分、不记通过、不冒充测过；预案只有三条真实的路（固定版本 / 预编译 wheel / 降级 + 预下载校验两套模型包），再加一条研究性预案（权重直跑层），标注未验证。**

**为什么 MediaPipe / YuNet 不能替代（核实结论，写进 v5，不许改口）：**

检测 ≠ 识别。MediaPipe 的 BlazeFace 只给检测框 + 6 个关键点 + 置信度，YuNet 只给检测框 + 5 个关键点 + 置信度，**都不给 512 维人脸 embedding**。而 B2 FaceID 要的是 `normed_embedding`，B3 InstantID 要的是 `embedding` + 5 点关键点，PuLID 要的是 `face.embedding` 再拼 EVA-CLIP。三个节点在 ComfyUI 里都是把 InsightFace 的 `FaceAnalysis(name="antelopev2"|"buffalo_l").get()` 写死在代码里的，没有任何一个现成节点留了“从外部传 embedding 进来”的口子。模型层确实有注入点（diffusers 的 InstantID 有 `image_embeds=`，IPAdapter-FaceID 有 `faceid_embeds=`，PuLID 有 `image_embedding=`），但**没有现成的 ComfyUI 节点暴露它们**——要把 MediaPipe/YuNet 的检测结果喂进 InstantID/PuLID/FaceID，得自己写节点、自己对齐关键点顺序、自己验证向量空间，这件事没有任何公开项目做过，**未核实**，v5 不写“能跑通”，只写“这是研究性预案，跑通前不算数”。

**三条替代路径的核实结果（写死，执行时照表走）：**

| 路径 | 能不能替代 B2/B3/PuLID | 核实结论 |
|---|---|---|
| MediaPipe BlazeFace（检测框 + 6 点） | 不能 | 只给检测，不给 512 维 embedding；没有现成节点能把它的输出喂进 InstantID/PuLID/FaceID；关键点顺序（左眼/右眼/鼻/嘴角）与 InsightFace 的 5 点顺序是否一致，**未核实** |
| YuNet（检测框 + 5 点） | 不能 | 同上；YuNet 的 5 点与 InsightFace 的 5 点是否左右一致，**未核实**；没有现成节点能把它的输出喂进 InstantID/PuLID/FaceID |
| AuraFace-v1（`glintr100.onnx`，ResNet100 ArcFace，512 维） | 不能直接替代，须验证 | 它确实产 512 维向量，但调用方式仍是 `insightface.app.FaceAnalysis(name="auraface")`——还是走 InsightFace 的壳；它的向量与 antelopev2/buffalo_l 的向量是不是同一训练空间、能不能直接喂给 FaceID/InstantID/PuLID，**未核实**；且它本身也依赖 insightface 库，InsightFace 全死时它也跑不起来 |
| FaceNet（512 维） | 不能直接替代，须验证 | 只在第三方 PuLID-Flux 节点里出现过，SDXL 的 PuLID 节点能不能接 FaceNet 向量，**未核实** |
| OpenCV SFace（128 维） | 不能 | 维度直接对不上（要 512 维，给 128 维），连拼都拼不进去 |

**B0/B1-Plus 不依赖 InsightFace，可以跑（已核实）：**

- B0（纯文生图）和 B1（IPAdapter-Plus 0.75）都不调用 InsightFace，InsightFace 全死时这两条路线照常跑、照常打分、照常进阶段 2 的比较。**这不是“缩减测试范围”，这是“不依赖死掉的那个依赖的路线继续跑”**——v4 审稿人 §4 3.1 要求的“不主动缩减测试范围”，v5 的回答是：B0/B1 跑满 10 张，B2/B3/PuLID 记为“环境失败，未测”，不记 0 分、不记通过、不冒充测过，**测试范围没有被偷偷缩小，缩小的地方写得明明白白。**

**InsightFace 完整测试预案 D-0～D-4（写死，总时限 120 分钟，超时即停，不许超时继续试）：**

| 步骤 | 做法 | 时限 | 通过标准 | 不通过怎么办 |
|---|---|---|---|---|
| **D-0 诊断** | 先装 insightface **2.1**（PyPI 最新，2026-10-03，py3-none-any wheel，Python ≥3.10，已核实存在），再装 onnxruntime-gpu（按 CUDA 配对：cu130 用 ≥1.27 的 CUDA 13 构建；cu128 用 1.26.0），卸载 CPU 版 onnxruntime 避免共存；跑 `FaceAnalysis` 加载 `buffalo_l` / `antelopev2`，用图 2/图 3 紧裁脸图各测一次 | 30 分钟 | `import insightface` 成功 + FaceAnalysis 实际检出 `CUDAExecutionProvider` + 两张脸都能认出 + ReActor/FaceID smoke test 走 GPU | 任一项不过 → D-1 |
| **D-1 换模型包** | 预下载并校验 **antelopev2 与 buffalo_l 两套模型包**（两套都要下，不要只下一套；下载后按 SHA256 / 文件大小逐项核对，不要只看文件名）；换另一套模型包重跑 D-0 的三项验收 | 20 分钟 | 同 D-0 三项 | 任一项不过 → D-2 |
| **D-2 源码构建 0.7.3** | 从源码构建 insightface **0.7.3**（PyPI 0.7.3 是 sdist-only，**Linux py313 上无公开预编译轮子**，社区 Linux 轮子只到 cp312——这是核实结论，不是猜测）；构建前先装 cmake、C++ 编译器（具体 apt 包名以实例实际为准）；构建后重跑 D-0 的三项验收 | 40 分钟 | 同 D-0 三项 | 任一项不过 → D-3 |
| **D-3 权重直跑层（研究性预案，未验证）** | onnxruntime 直接加载 `glintr100.onnx`（AuraFace-v1 的权重文件），自己写对齐/推理代码，绕过 insightface 库本身；**这一步只是“试试能不能跑通”，不是“已经跑通的方案”**，跑通前不写进定稿、不计入正式测试 | 30 分钟 | 能产出 512 维向量 + 能喂给 FaceID/InstantID/PuLID 且 smoke test 走 GPU | 跑不通 → D-4 |
| **D-4 停下来报用户** | D-0～D-3 全走完、120 分钟用完，InsightFace 还是全死 → **停下来，报用户**，给用户三个选择（见下），不要自己决定、不要偷偷降标准、不要用 MediaPipe/YuNet 冒充测过 | — | — | 用户三选一（见下） |

**D-4 给用户的三个选择（写死，执行时照抄，不要自己改措辞）：**

1. **只测 B0/B1-Plus，B2/B3/PuLID 记为“环境失败，未测”**——阶段 1 先出 B0/B1 的 10 张实测结果，B2/B3/PuLID 等 InsightFace 修好再补测，补测前不进阶段 2；
2. **换云端环境重测**——换一台 Vast 实例（或换一个模板），从 D-0 重新走一遍，120 分钟重新计时；
3. **停下来，等本地新电脑到货后在本地秋叶包里测 InsightFace**——云端先停，本地复核时按 L-7 重测。

**三个选择都不选“降标准”**：B2/B3/PuLID 在 InsightFace 全死时**不记 0 分、不记通过、不冒充测过**，只记“环境失败，未测”。**0 分是“测了、脸分低”，“未测”是“环境死了、没测成”——这两个不能混，混了就是造假。**

**InsightFace 版本的两条路（写死，不要混用）：**

- **首选 insightface 2.1**（PyPI 最新，2026-10-03，py3-none-any wheel，Python ≥3.10，已核实存在；但它与各 face 节点的 API 兼容性**未核实**，D-0 就是验证它的地方）。
- **备选 insightface 0.7.3**（各 face 节点写死的版本，兼容性最好，但 Linux py313 上无公开预编译轮子，须源码构建；构建失败时不许降级到更老的 0.7.2/0.7.1——那些版本在 py313 上同样没有预编译轮子，降级解决不了问题）。
- **两条路都失败 → D-4，不要现装现猜，不要用 MediaPipe/YuNet 冒充。**

**ReActor 回落 CPU 的风险（写死，D-0 必须测）：**

- Gourieff Discussion #90 的 Windows 前例：py313 + onnxruntime 1.22.1/1.22.0 下，ReActor 能跑但不用 CUDA、改走 CPU 且慢得多。Linux 是否同样出现**未核实**。因此 D-0 的验收必须包含“`FaceAnalysis` 实际检出 `CUDAExecutionProvider` 且 ReActor/FaceID smoke test 走 GPU”，**不能只以 `import insightface` 成功为准**——import 成功不等于走 GPU，走 CPU 的“成功”是假成功。

### 1.5 Muse 的直接决定（三点，按用户 15:24 立规矩：专业决策团队内部定，不问用户）

以下三点是核实员无法代定的技术细节，按用户 15:24 立的规矩——“专业决策团队内部定，不问用户”——由 **Muse 直接决定**，写进 v5，注明是 Muse 的决定 + 理由。用户事后可以在流程表日志里看到，不用他再点头。

**决定 (a) — N8 选用 ComfyUI 原生 BiRefNet 为主，lldacing 版作备用。**

- **决定：** N8 的主路线是 **ComfyUI 原生 BiRefNet**（核心自 2026-05 已内置，`Comfy-Org/BiRefNet`，不用另装节点）；备用是 **lldacing/ComfyUI_BiRefNet_ll**（commit `5443a2aa16cf`，版本 1.1.4）。
- **理由：** (1) v4 写的 `gokayfem/ComfyUI-BiRefNet` 仓库**不存在**（2026-12-02 核实，HTTP 404），v4 的 N8 地址是错的，必须纠正，不能留着错地址进执行；(2) 原生 BiRefNet 是 ComfyUI 核心自带的，不用另装节点、不用另锁版本，出错面最小；(3) lldacing 版是核实过的现存仓库（commit 已锁），作备用够用；(4) viperyl 版（`484c90b74c52`，1.0.0）也存在，但 lldacing 版更新（1.1.4），优先用 lldacing。
- **执行：** 云端第 1 步核对时，先确认原生 BiRefNet 在 ComfyUI 核心里能不能直接调用（核心自 2026-05 已内置，理论上能直接用）；能用就用原生，不用装 lldacing；原生不能用（例如模板的 ComfyUI 版本太老）再装 lldacing 版，装完记下实际版本。**`huchenlei/ComfyUI-BiRefNet` 也不存在，不要装。**

**决定 (b) — N1 以 GitHub commit `c9c5aef804c2` 为准。**

- **决定：** N1 ComfyUI-Manager 的锁定值是 **GitHub commit `c9c5aef804c2`**（2026-11-30），不是 PyPI 版本号 4.5，也不是 GitHub pyproject 里的 3.44。
- **理由：** (1) 三个来源的版本号互相打架——PyPI 说 4.5（2026-11-30），GitHub pyproject 说 3.44，Registry 又是另一个数，**版本号本身不可信**；(2) commit hash 是唯一能精确复现的值，云端和本地都按同一个 commit 装，结果才一样；(3) `c9c5aef804c2` 是核实当天（2026-12-02）GitHub 主分支的最新 commit，时间最新、来源最直接。
- **执行：** 云端装 Manager 时按 commit `c9c5aef804c2` checkout（不要 `pip install comfyui-manager` 装最新版，也不要按 PyPI 4.5 装）；本地复核时（L-3）按同一个 commit 核对。

**决定 (c) — N11 接受 kohya_ss 自带 sd-scripts v0.11.1，不独立锁定 0.13.1，避免子模块混用。**

- **决定：** N11 的 LoRA 训练工具用 **kohya_ss v26.0.0**（commit `45088f04af78`），**接受它自带的 sd-scripts v0.11.1**，不独立锁定 standalone sd-scripts 0.13.1。
- **理由：** (1) kohya_ss v26.0.0 内置的 sd-scripts 是 v0.11.1，standalone 的 sd-scripts 0.13.1（commit `88ff6b5391e8`，2026-11-23）比它新两个版本，**两者不同步**；(2) 独立锁定 0.13.1 会造成“kohya_ss 调 v0.11.1、用户另装 0.13.1”两个版本混用，训练时可能互相覆盖、出莫名其妙的错；(3) 阶段 2 的 LoRA 训练用 kohya_ss 自带的 v0.11.1 已经够用（Q1 备忘的训练参数 rank 16–32、权重 0.6–0.8 都是按 kohya_ss 的默认流程写的），没必要为了“最新”冒混用的险。
- **执行：** 云端装 kohya_ss v26.0.0 后，**不要**再单独 `pip install sd-scripts==0.13.1`；训练时用 kohya_ss 自带的 v0.11.1，记下实际版本。standalone 0.13.1 只在“kohya_ss 自带的 v0.11.1 训练失败、且失败原因明确指向 sd-scripts 版本”时才考虑，考虑前先报用户，不要自己换。

---

## 2. 锁死项（全方案最高优先级，不要再问用户）

本节沿用 v4 §2，只改五处：(1) 终线改成 **“脸 80 / 画风 90 是目标值，阶段 1 先实测，未达 80 就换栈或停，不降线”**（见 §0、§1.1）；(2) 阶段 1 样本量改成 **每组 10 张、至少 2 种动作/场景**（见 §5.1）；(3) 双人 D1 改成：**ControlNet OpenPose 强度是硬约束值 1.0（不再是 0.6–0.8 区间），`end` = 1.0，没有骨架 + 预校验 A/B（全量参数）通过，D1 不开采样；预校验不通过不许降强度，直接走 D2**（见 §1.2）；**D1 的动态蒙版绑定脸框、肩、肘、髋、膝、脚踝全部关键点，覆盖全身**（见 §1.2 改 3）；(4) D2 的隔离扩到**脸部 + 头发 + 服装 + 配饰四类独立蒙版**（见 §1.2 改 4）；(5) 换栈规则写死：**阶段 1 全部栈都到不了 80，先试阶段 2 LoRA+FaceID 叠加栈；再不行就停。阶段 2 叠加栈是唯一换栈目标，Pony/WAI/NoobAI 是阶段 1 的平行臂，不是换栈后路**（见 §5.1.6）。其余锁死项（图 1 风格定死、男永久锁死、女可换插槽、图 4 只对标、交付尺寸只用 1216×832 横版、硬件 RTX 5070 Ti 16G、提示词“18+”只写一行一次、主底模定后不变、文字先锁死再租 GPU 再下载、今天只做文字）全部沿用 v4，不再重复抄。

| 锁死项 | 内容（v5） |
|---|---|
| 图 1 | 风格基准，定死。厚涂动漫、中式奇幻、暖光宫殿、青金、细节密。新图必须和图 1 同一系列 |
| 图 2 女 | 人物素材，**可换插槽**。当前女 = 图 2（白发、琵琶、蓝白裙）。换女时只换女参考图 / 女提示词 / 女 LoRA 文件，不动男分支、不动底模、不动风格分支。女角色绝不烤进永久 LoRA / 固定工作流 |
| 图 3 男 | 人物素材，**永久锁死，99% 几乎不变**。男分支在一张工作流里只用一套固定身份条件；阶段 2 只训男 LoRA，训一次、长期复用 |
| 图 4 | 结果对标，**只对标，绝不放进任何参考图节点**。测试姿势用它的构图（宫殿大厅并排站立，女左、男右）。**例外只有一处：** 图 4 的姿势可以提取成 OpenPose 骨架（§1.2），骨架图里只有线条、没有人物像素，不算“参考图节点” |
| 交付尺寸 | **只用一个规格：1216×832 横版。** 不要 1024×1024，不要 2048 或更高，不要 1536×1024。锁死的是交付尺寸，不是原生尺寸——原生就是 1216×832，放大那一步不做 |
| 硬件 | RTX 5070 Ti 16G，内存 64G（本地新电脑同型号）。云端租同型号卡跑通，再按 §1.3 / §4.5 复核清单搬回本地 |
| 提示词底线 | **“18+”只写一行一次**，不加娃娃脸、少女等同义描述。红线：未成年相关、非自愿真人肖像、明确色情内容——本任务三条都不沾 |
| 底模铁律 | 主底模选定后就不变，变化只在换 LoRA 或换插件上，一次只换一个变量 |
| 终线（v5 改） | 脸 **80 / 画风 90 是目标值**，阶段 1 先实测天花板；**未达 80 就换栈或停，不降线**（用户 2026-12-02 15:21 CST 完整授权，见 §0、§1.1）。70 分底线与 75–79 / 70–74 档位已全部删除，不存在“接受实测数作终线”的选项 |
| 阶段 1 样本量（v5 改） | **每组 10 张、至少 2 种动作/场景**（用户 2026-12-02 15:22 CST 同意）。图数和租卡时间翻倍以上，成本见 §5.1 |
| D1 前置（v5 改） | **ControlNet OpenPose 强度是硬约束值 1.0（不再是 0.6–0.8 区间），start 0.0，end 1.0。** 没有骨架 + 预校验 A/B（全量参数）通过，D1 不开采样；预校验不通过不许降强度，直接走 D2（见 §1.2）。D1 的动态蒙版绑定**脸框、肩、肘、髋、膝、脚踝全部关键点**，覆盖全身，固定左右半幅遮罩已从 D1 删除 |
| D2 定位（v5 改） | **D2 是并列主路线，不是兜底。** D1 和 D2 都跑 10 张、都打分，取分高的进阶段 2（见 §1.2 改 4、§5.3）。**D2 的隔离扩到四类独立蒙版：脸部 + 头发 + 服装 + 配饰，蒙版外区域全程锁定** |
| 换栈规则（v5 新增） | **阶段 1 全部栈都到不了 80，先试阶段 2 LoRA+FaceID 叠加栈；再不行就停。** 阶段 2 叠加栈是**唯一**换栈目标；Pony/WAI/NoobAI 是阶段 1 的平行臂，不是换栈后路（见 §5.1.6） |
| 租卡顺序 | 文字先锁死 → 再租 GPU → 再下载。**今天只做文字，不下载、不租卡、不执行。** |

**Q1 备忘里一处已被作废的写法（不要再按它跑）：** Q1 §6 写“单人 1024×1024 安全默认、双人再用 1216×832”。那是写在尺寸锁死（14:13 CST）之前的，**已被锁死作废**。v5 全程 1216×832，包括单人测试。

---

## 3. 工作流（主路线）

### 3.1 底模

本节沿用 v4 §3.1（Animagine 主、Pony 第二套完整平行方案、WAI 先测、NoobAI 备用、换主门槛 10 分线、LoRA 血统警告）。无改动。

- **主底模：Animagine XL 4.0 Opt**（`animagine-xl-4.0-opt.safetensors`，6.94 GB，已核实，HF `cagliostrolab/animagine-xl-4.0`）。1216×832 是它官方推荐分辨率表里的原生尺寸；Euler a，25–28 步（28 起步），CFG 5；质量词放最后。
- **第二套完整平行方案：Pony Diffusion V6 XL**（约 6.9 GB，未核实，以实际下载页为准）。同场景、同 seed、同 IPAdapter 权重起步，提示词翻成 Pony 方言（score 串放最前 + `source_anime` + `rating_safe`，CLIP skip 2，CFG 7，25 步，Euler a）。换主门槛：脸维和画风维中位数同时比 Animagine 最好那组高 10 分以上，才汇报换不换，不擅自换。详见 `comfyui-task-01-pony-parallel.md`。
- **第三套平行臂：WAI-Illustrious v16**（`waiIllustriousSDXL_v160.safetensors`，约 6.5–6.8 GB，已核实 Civitai JSON，SHA256 见 WAI 文件 §1-A）。Euler a，25 步起步，CFG 6，CLIP skip 2（见 WAI 文件 §1-A 冲突说明，先按 2 跑），VAE 已内置。下载走 HF 镜像 `onelevelstudio/WAI`，不要走 Civitai.com。详见 `comfyui-task-01-wai-noobai-parallel.md`。
- **第四套平行臂（备用）：NoobAI-XL Eps-pred 1.1**（`NoobAI-XL-v1.1.safetensors`，7.11 GB，已核实 HF `Laxhar/noobai-XL-1.1`）。Euler a，28 步起步，CFG 5.5，CLIP skip 2，VAE 已内置，标签+自然语言混写。**V-pred 1.0 不用**，只留一个 4 张空跑探索位。许可：禁商业化且衍生 LoRA 必须开源——用户 2026-12-02 14:47 CST 已明确：本任务图片不作商业用，该限制不构成障碍，不要再拿它当理由拦 NoobAI。详见 `comfyui-task-01-wai-noobai-parallel.md`。
- **换主底模的门槛（写死，四臂共用）：** 某臂单人脸维中位数和画风维中位数同时比 Animagine 最好那组高 10 分以上，才记为“明显更好”——那时也不要直接换，先停下来向用户汇报，由用户决定（换的代价是男 LoRA 重训 + 提示词方言全套换 + 双人重测）。只高一维、或高不到 10 分，记为“差不多”，主底模不变。

### 3.2 预处理（生成之前，先把图处理干净）

沿用 v4 §3.2（BiRefNet_toonout 抠图、PNG 带透明、图 4 不进参考图节点、模板文生图另存为 `char_style_unify_sdxl_v5.json`）。文件名改成 v5，不要覆盖 v4 的 `char_style_unify_sdxl_v4.json`。

### 3.3 生成链路（一次只开一个变量，按顺序加分支）

沿用 v4 §3.3 的表格（加载器、底图、采样、人物分支 0.75、风格分支 0.5、FaceID 0.7、FaceDetailer、修脸、输出）。ControlNet 和双人那两行改成：

| 步骤 | 内容（v5） |
|---|---|
| ControlNet（D1 强制前置，不是可选） | **OpenPose 强度是硬约束值 1.0（v5 改，v4 是 0.7 起步扫 0.6/0.7/0.8），start 0.0，end 1.0。强度 1.0 下预校验不通过，不许降强度，直接走 D2（见 §1.2 改 1）。** 骨架来源见 §1.2（首选从图 4 提取 DWPose/OpenPose，备选构图草稿提取，再备选手画站位框）。**两道预校验都要通过才开采样：** 预校验 A（裸生成站位校验）+ 预校验 B（加载正式 ID/风格权重后的站位校验），**两道都必须用与正式采样完全一致的全量参数（步数、CFG、随机种子、所有权重），跑完全量采样后再校验站位，禁止短步数、降 CFG、改 seed 的轻量预校验**。预校验标准见 §1.2（两人、女左男右、身体重叠 ≤10%、无第三个人，+ 脸框不超出动态蒙版）。Union Canny / Depth 0.7 只在需要锁线条/深度时用，不替代 OpenPose。姿势图不得从图 2/图 3 生成；没有姿势参考就走 D2，不要现猜 |
| FaceID 加强 | FaceID Plus V2，每人一条，**0.7**，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；**只在 InsightFace 认出动漫脸时用，认不出就按 §1.4 完整测试预案走（D-0～D-3 全部试完还不通才停下来报用户）；InsightFace 全死时 B2/B3/PuLID 记为“环境失败，未测”，不记 0 分、不冒充测过（见 §1.4）** |
| 双人 | 见 §5.3 D1/D2/D3。**D1 必须先过 OpenPose 两道预校验（§1.2，全量参数），再上动态蒙版（绑定脸框、肩、肘、髋、膝、脚踝全部关键点，覆盖全身）+ IPAdapterRegional；D2 是并列主路线，隔离扩到脸部 + 头发 + 服装 + 配饰四类独立蒙版，D1 和 D2 都跑 10 张、都打分，取分高的进阶段 2；随机站位不测** |

### 3.4 R1 / R2（交付路线，两个都测，不二选一）

沿用 v4 §3.4（R1 直出、R2 同尺寸精修、放大模型不在 MUST 清单里）。无改动。**R1/R2 各 4 张不变——它们是交付路线比较，不是阶段 1 测量路线，不跟着 10 张走（见 §5.4）。**

### 3.5 提示词结构（锁定，18+ 只写一次）

沿用 v4 §3.5（Animagine 版正向/负向全文、“18+”只出现一次、不加 `1girl`/`1boy`、左右顺序与遮罩/PuLID 顺序一致、Pony 对照用 Pony 方言重写同一场景先逐项对表）。加一句：WAI/NoobAI 两臂的提示词按各自文件 §2.2/§2.3 翻译，翻译完同样先逐项对表再出图；NoobAI 官方负向里的 `nsfw` 是负向里的过滤词，原样保留，不算在“18+”那一行里（见 WAI 文件 §2.1 说明）。

---

## 4. 云端环境（Q3，租卡后按顺序，不许跳步）

沿用 v4 §4（Vast.ai、RTX 5070 Ti on-demand、可靠性 ≥98%、200GB、官方 ComfyUI 模板 `vastai/comfy`、端口 8188、注册/充值要用户本人在场、Stop/Destroy 区别、显存卸载梯子）。**本节按下面改：模板只含核心程序，第三方节点按 commit 哈希锁定表现装；Python 对齐改走 B（云端另建 py313 venv，向本地秋叶 Python 3.13.11 + Torch 2.13.0+cu130 对齐），A 已作废（见 §1.3）。**

**第 0 步（租卡当天先实测，不要凭典型 tag 猜）——v5 改：按 B 方案走，先建 py313 venv，再装节点。**

- 租卡后先核对四样：(1) 模板实际 tag（Vast 控制台版本下拉里挑最接近 v0.30.2 的 tag，记下实际版本号，不要把典型 tag `vastai/comfy:v0.27.0-cuda-13.2-py312` 当成明天的 tag）；(2) Python / Torch / ComfyUI 实际版本（`python --version`、`pip show torch`、ComfyUI 版本页，记下来）；(3) 系统依赖（`build-essential`、`cmake`、`python3-dev` 有没有，没有就 `apt-get install` 装上、记进锁定文件——源码编译 InsightFace 0.7.3 要用，见 §1.4 D-2）；(4) **宿主机驱动版本（`nvidia-smi`）**——B-full 的 cu130 要求驱动支持 CUDA 13，Vast 文档称 cuda-13.x 镜像需驱动 ≥580，低于此则 B-full 不成立，改走 B-minimal（见 §1.3）。
- **先停模板自带的 ComfyUI，保留回滚（B 第 1 步）：** `supervisorctl stop comfyui`；备份 `/opt/supervisor-scripts/comfyui.sh` 与 `/etc/supervisor/conf.d/comfyui.conf`（本次核实未读到这两个文件原文，租卡当天先读原文再改，只改解释器路径，不改端口/参数）；备份 `/venv/main` 的 `pip freeze`。**`/venv/main`（Python 3.12 / Torch 2.10）全程不动，作为回滚环境。**
- **新建 py313 venv（B 第 2–3 步）：** 用镜像自带的 uv 创建：`uv python install 3.13.11`（如 uv 在该实例上不能精确取到 3.13.11，以实测输出为准，记录实际 patch 版本）后 `uv venv -p 3.13.11 /venv/py313`；验收 `/venv/py313/bin/python --version` 输出 3.13.11。装 Torch：B-full 优先，`pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130`，验收 `torch.__version__` 应为 2.13.0+cu130 且 `torch.cuda.is_available()` 为 True；**若 cu130 失败或驱动 <580，改走 B-minimal**（Python 3.13.11 + Torch 2.10.0 cu128），并在运行记录里明确标注“Torch 未对齐（云 2.10 cu128 / 本地 2.13.0 cu130）”，Stage 1 基线必须在该环境上重测，不得沿用 v2 的数值。
- **复用同一套 ComfyUI 与节点（B 第 4 步）：** 复用 `/workspace/ComfyUI` 的代码（与模板同步来的同一份，不另克隆不同版本；如需克隆，按 Dockerfile 的做法以同一 `COMFYUI_REF` checkout），在新 venv 内按 Dockerfile 的做法安装 `requirements.txt`（先剔除其中 torch 系 pin，避免冲掉上一步的 Torch），再逐个安装下面节点锁定表的 N1–N11 及其 `requirements.txt`；逐个记录 `import` / 节点加载是否成功。

**节点锁定表 N1–N11（v5 新增，全部以 commit 哈希锁定，版本号仅作标注）：**

核实日期 2026-12-02。锁定规则写死：**以 GitHub commit 哈希为准，版本号只作标注**——大多数节点没有 GitHub Release，pyproject / Registry / PyPI 的版本号互相打架，版本号本身不可信。云端装节点时按 commit checkout（不要 `pip install` 装最新版，也不要按 PyPI 版本号装）；本地复核时（L-3）按同一个 commit 核对。

| # | 节点 / 包 | 锁定 commit（以此为准） | 版本号（仅标注） | 用途 | 怎么装（租卡当天） |
|---|---|---|---|---|---|
| N1 | ComfyUI-Manager（`ltdrdata/ComfyUI-Manager`） | **`c9c5aef804c2`**（2026-11-30，主分支最新） | PyPI 4.5 / GitHub pyproject 3.44（两者打架，以 commit 为准） | 装节点、看版本 | 按 commit checkout；模板自带则核对版本，不符就重装到该 commit。**Muse 的决定 (b)：以 GitHub commit `c9c5aef804c2` 为准，理由见 §1.5** |
| N2 | ComfyUI_IPAdapter_plus（`cubiq/ComfyUI_IPAdapter_plus`） | **`a0f451a5113c`** | 2.0.0（2025-04-14 之后只做维护） | IPAdapter-Plus / FaceID / Plus Face / Regional | 按 commit checkout；装完核对 `IPAdapterRegional` 在不在，不在就走 D2/D3，不要现装现猜 |
| N3 | comfyui_controlnet_aux（`Fannovel16/comfyui_controlnet_aux`） | **`c2655d2970d8`** | 1.1.6 | DWPose / OpenPose 预处理器（提骨架） | 按 commit checkout |
| N4 | ComfyUI_InstantID（`cubiq/ComfyUI_InstantID`） | **`72495e806bc2`** | 1.0.0（**SDXL 专用**，用 antelopev2） | InstantID（B2） | 按 commit checkout；需要 InsightFace，见 §1.4 |
| N5 | PuLID_ComfyUI（`cubiq/PuLID_ComfyUI`） | **`93e0c4c226b8`** | 1.0.1（**SDXL 专用**） | PuLID SDXL（B3） | 按 commit checkout；需要 InsightFace，见 §1.4。**v4 的写法“PuLID SDXL + PuLID Flux II”已纠正：这个包是 SDXL 专用的，Flux 版是另一个独立包（未核实），D4 的 Flux 臂跑之前先核实那个包的地址和版本，核实不了就 D4 记为“包未核实，跳过并写明原因”，不要悄悄不跑、也不要拿 SDXL 包硬跑 Flux** |
| N6 | ComfyUI-Impact-Pack（`ltdrdata/ComfyUI-Impact-Pack`） | **`d95fdd33b7cb`**（分支 `Main`） | 9.4 | FaceDetailer（修脸） | 按 commit checkout |
| N7 | ComfyUI-KJNodes（`kijai/ComfyUI-KJNodes`） | **`a3e7a0ed74d8`** | 1.5.6 | SetLatentNoiseMask（D3）、动态蒙版辅助 | 按 commit checkout |
| N8 | BiRefNet（抠图） | **主：ComfyUI 原生 BiRefNet（核心自 2026-05 已内置，`Comfy-Org/BiRefNet`，不用另装节点）；备：`lldacing/ComfyUI_BiRefNet_ll` commit `5443a2aa16cf`** | 备用 lldacing 版 1.1.4；viperyl 版 `484c90b74c52`（1.0.0）也存在 | BiRefNet_toonout 抠图（预处理） | **先确认原生 BiRefNet 在 ComfyUI 核心里能不能直接调用，能用就用原生，不用装 lldacing；原生不能用再装 lldacing 版。** **v4 写的 `gokayfem/ComfyUI-BiRefNet` 仓库不存在（2026-12-02 核实，HTTP 404），v4 的 N8 地址是错的，v5 已纠正；`huchenlei/ComfyUI-BiRefNet` 也不存在，不要装。Muse 的决定 (a)：原生为主、lldacing 为备，理由见 §1.5** |
| N9 | insightface（pip 包） | **PyPI 最新 2.1**（2026-10-03，py3-none-any wheel，Python ≥3.10）+ 备选 **0.7.3**（sdist-only，源码构建） | 2.1 / 0.7.3 | FaceAnalysis（`buffalo_l` / `antelopev2`），FaceID/InstantID/PuLID 的依赖 | **先试 2.1（D-0），face 节点不认 2.1 的 API 再降级 0.7.3（D-2）**；`onnxruntime` 换成 `onnxruntime-gpu`（不要两个一起装；cu130 用 ≥1.27 的 CUDA 13 构建，cu128 用 1.26.0）；**2.1 与各 face 节点的 API 兼容性未核实，D-0 就是验证它的地方**；见 §1.4 |
| N10 | ControlNet Union SDXL 1.0 模型（xinsir） | **`801a4a3`** | 1.0 | OpenPose ControlNet | **只下 promax 版** `diffusion_pytorch_model_promax.safetensors`（2.51 GB）+ `config_promax.json`，**不要**常规版和 promax 版两个都下；或专用的 OpenPose ControlNet，二选一，云端第 1 步核对哪个在 Manager 里 |
| N11 | Kohya ss GUI / sd-scripts（阶段 2 才用） | **N11a kohya_ss v26.0.0 commit `45088f04af78`（自带 sd-scripts v0.11.1）** | kohya_ss v26.0.0；standalone sd-scripts 0.13.1 commit `88ff6b5391e8`（2026-11-23）**不独立锁定** | 训男 LoRA | 阶段 1 通过后再装，不要提前装。**接受 kohya_ss 自带的 sd-scripts v0.11.1，不独立锁定 0.13.1，避免子模块混用（Muse 的决定 (c)，理由见 §1.5）**；standalone 0.13.1 只在“自带 v0.11.1 训练失败、且失败原因明确指向 sd-scripts 版本”时才考虑，考虑前先报用户 |

- **安装脚本（v5 改，commit 哈希写进脚本）：** 云端第 0 步结束时，把上面这张表写成一份 `PROVISIONING_SCRIPT`（bash 脚本，存进 `/workspace`，当天备份时一起带走），内容是：模板自带的 Python 路径、新 venv `/venv/py313` 的创建命令（B 第 2–3 步）、上面 N1–N11 的安装命令（**按 commit checkout + `pip install -r requirements.txt`，不要 `pip install` 最新版**）、模型下载命令（§8 清单）、以及装完后的核对命令（`pip freeze`、`ls custom_nodes/`、各节点 commit 核对）。**下次租同一套环境时，直接跑这份脚本，不要重新手工点一遍；脚本跑完重跑冒烟，冒烟不过不要进脸锁。** 脚本里锁死的是 commit 哈希，版本号只作标注。
- **“原样跑通”这个说法 v5 删除。** 正确的说法是：“Vast 官方模板只提供 ComfyUI 核心 + Python 3.12 环境，另建 py313 venv 向本地对齐，第三方节点按 commit 哈希锁定表现装，装完跑冒烟，冒烟通过才算‘主链路可跑’。”

**第 1 步（冒烟，约 15 分钟）——v5 改：冒烟分两步，先核心、再节点；冒烟跑在 py313 venv 上。**

- 冒烟 1（核心）：一张 Animagine 纯文生图（Euler a、25 步、CFG 5、1216×832、batch 1，不带 IPAdapter/FaceID/ControlNet）。出图 = 核心可用。
- 冒烟 2（节点）：同一张图，加 IPAdapter-Plus（风格分支图 1，0.5）+ ControlNet OpenPose（骨架从图 4 提取，强度 **1.0**，start 0.0，end 1.0），出图 = 节点可用。冒烟 2 不过 → 先对节点锁定表（N1–N11 哪个没装好、commit 对不对），不要直接进 §5。
- **改 Supervisor 指向新 venv 并重启（B 第 6 步）：** 把第 0 步核对过的启动脚本里的解释器路径由 `/venv/main/bin/python` 改为 `/venv/py313/bin/python`（只改解释器路径，不改端口/参数；模板默认 ComfyUI 参数为 `--disable-auto-launch --enable-cors-header --port 18188`），`supervisorctl reread && supervisorctl update && supervisorctl restart comfyui`，验收 `supervisorctl status` 与 18188 端口响应、`ps` 确认进程确为 py313。
- 冒烟通过后产出三份锁定文件（见 §1.3）：`/workspace/env-freeze-py313.txt`、`/workspace/nodes-py313.txt`、`/workspace/models-sha256.txt`。**不产出就不算“环境通过”。** `/venv/main`（py312 / Torch 2.10）同样产出两份回滚记录（`/workspace/env-freeze-py312-rollback.txt`、`/workspace/nodes-py312-rollback.txt`），模型 SHA256 与 py313 环境共用同一批文件，不用重算。

**第 2 步（约 30 分钟，InsightFace 只测不死磕，总上限 120 分钟）——v5 改成 §1.4 的完整测试预案：**
- 按 D-0 → D-1 → D-2 → D-3 的顺序走：先装 2.1 诊断（30 分钟），再换模型包 antelopev2/buffalo_l（20 分钟），再源码构建 0.7.3（40 分钟——**Linux py313 上无公开预编译轮子，须源码构建**），再权重直跑层研究性预案（30 分钟，**未验证**）。**全部试完还不通才进 D-4（停下来，报用户三选一）。不许在 D-0 一步不过就把 B2/B3 标记“未测”；InsightFace 全死时 B2/B3/PuLID 记为“环境失败，未测”，不记 0 分。**
- **InsightFace 验证关（B 的生死关，不可跳过、不可偷换，见 §1.3 第 5 步）：** 验收三项缺一不可——① `import insightface` 成功；② `FaceAnalysis` 实际检出 `CUDAExecutionProvider`；③ ReActor/FaceID smoke test 走 GPU（不是 CPU 慢跑）。**只以 `import insightface` 成功为准是假成功**（Gourieff #90 的 CPU 回落前例）。

**第 3 步（B 已替代 v4 的第 3 步）——v5 改：不再是“只有某节点明确要求 3.13 时才开 py313”，py313 从一开始就是主环境。**
- py313 venv 从第 0 步就建，B-full 优先、B-minimal 备案（见 §1.3）。**`/venv/main`（py312 / Torch 2.10）只作回滚，不作主环境。** 冒烟 1–2、InsightFace 验证关、Stage 1 全部跑在 py313 上；py313 跑不通才回滚到 `/venv/main`，回滚后重跑冒烟、重记 `pip freeze`，并在运行记录里明确标注“已回滚到 py312 / Torch 2.10，与本地版本分歧”。
- 跑通且以后还要反复租同一套环境时，才存成 Vast My Templates + `PROVISIONING_SCRIPT`。

**显存卸载兜底（只在报 OOM 时才开，不是主路线）——沿用 v4（触发规则 + 梯子 0→3 级 + 兜底预案）。无改动。**

### 4.5 本地回迁复核清单（v4 新增，云端跑通后、新电脑到货后才做，今天不做）

见 §1.3 复核清单 L-1～L-9（秋叶包实际版本、模型 SHA256、节点清单、工作流 JSON、冒烟图、脸锁复核、InsightFace 本地状态、显存/卸载、终图复现）。**复核不过的通用出路按 §1.3 写死：** 先对锁定文件，再跑冒烟，冒烟过了脸锁不过走 Plus 退路，三步都走完还不过就停下来报用户，由用户决定是“云端继续跑、本地只当备份”还是“本地重装秋叶包再复核”。**不许在本地就地升级 Python/Torch、不许自建 Docker 镜像去套本地 Windows 包。** 锁定文件在 v5 里改成 py313 版：`env-freeze-py313.txt` / `nodes-py313.txt` / `models-sha256.txt`（L-1 记录实际秋叶包版本；L-3 对照 `nodes-py313.txt`）。

---

## 5. 明天云端第一天执行顺序（测试分组，一天内按顺序，不许跳步）

**对照铁律（全部测试共用）：** 同提示词、同 seed、同底模、同分辨率 1216×832，各组各出 **10 张**（v5 改，v4 是 4 张），放在一起盲比，不要分开几天比。打分表、锚点、关口一律用 §7 的（Muse 目测 6 维，取中位数，盲比；机器数只记录）。
**校准（开测之前先做，不计入任何路线）：** 图 2 自己对自己 = 100；图 3 自己对自己 = 100；图 4 按同一张表打一遍，记下它的 6 维分（它是“别人家模型能做到什么程度”的参照，不是及格线）。尺度漂了先停下来重对锚点，不要带着漂了的尺子打路线。

### 5.1 阶段 1：单人测量实验（先 A 女、后 B 男，每人先跑完再换人）

**v5 定位改写：阶段 1 是测量实验，只出数字，不下终线结论；样本量改成每组 10 张、至少 2 种动作/场景（用户 2026-12-02 15:22 CST 同意）。** 每条路线各出 10 张（分 2 种动作/场景，每种 5 张），同提示词、同 seed、同底模、同 1216×832，Muse 按 §7 的 6 维表盲比打分，取中位数。测完才知道：最好那条路线的脸维中位数是多少、离 80 差几分、差在哪一维、换姿势掉不掉。**定线是测完之后用户做的事，见 §1.1 二元决策表；未达 80 就换栈或停，不降线。**

| 组 | 路线 | 具体设置 | 张数（v5 改） |
|---|---|---|---|
| B0（不依赖 InsightFace） | IPAdapter-Plus + Plus Face | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；Plus Face 0.7（脸裁剪图），只用 CLIP 图像编码器，不用 InsightFace；风格分支图 1 单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内 | 每人 **10 张**（2 种动作/场景，每种 5 张） |
| B1（原方案升级） | IPAdapter-Plus + FaceID | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；FaceID Plus V2 0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；风格分支图 1 单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内。**只在 InsightFace 可用时测 FaceID 部分；不通时按 §1.4 完整测试预案走（D-0～D-3 全部试完还不通才停下来报用户）；InsightFace 全死时 FaceID 部分记为“环境失败，未测”，不记 0 分** | 每人 **10 张**（2 种动作/场景，每种 5 张） |
| B2（加测，最紧脸锁） | IPAdapter-Plus + InstantID | Plus 同 B1；InstantID adapter 0.8，ControlNet 0.5；只用于特写/正脸，姿势锁死是已知代价，换姿势时降权或不用。**只在 InsightFace 可用时测；不通时按 §1.4 走；全死时记为“环境失败，未测”，不记 0 分** | 每人 **10 张**（2 种动作/场景，每种 5 张） |
| B3（加测，风格最干净） | IPAdapter-Plus + PuLID SDXL | Plus 同 B1；PuLID v1.1，method fidelity，weight 0.8，start 0.0，end 1.0。**只在 InsightFace 可用时测；不通时按 §1.4 走；全死时记为“环境失败，未测”，不记 0 分** | 每人 **10 张**（2 种动作/场景，每种 5 张） |
| A-control（对照，只跑一次） | 单图直训 LoRA | 图 2/图 3 各 1 张原图，先 BiRefNet 去背景、升到 2K，再裁 7–9 张，标注同 §6，重复 5，epoch 10，rank 16，步数约 350–450 步（故意欠训）；生成权重 0.6 和 0.8 各测 **10 张**（2 种动作/场景，每种 5 张），同提示词、同 seed 与 B1 对照。**预期是过拟合，如果意外地好，那才是推翻本方案的证据——以实测为准，不以预期为准。** 时间未核实，不要当成承诺 | 每人 **10 张 × 2 个权重** |

**阶段 1 的图数与成本（v5 新增，写明翻倍）：**

- **单人图数（每臂）：** B0–B3 4 条路线 × 每人 10 张 × 2 人 = 80 张；A-control 2 个权重 × 每人 10 张 × 2 人 = 40 张；**每臂单人合计 120 张**（v4 是 48 张，**2.5 倍**）。
- **四臂单人合计：480 张**（v4 是 192 张）。
- **双人图数（每臂，见 §5.3）：** D1/D2/D3/D1-S/D2-S 5 组 × 10 张 = 50 张；**四臂双人合计 200 张**（v4 是 80 张）。D4/D5 各 4 张不变，四臂合计 32 张。
- **阶段 1 总图数：712 张**（v4 是 304 张，**约 2.3 倍**）。
- **时间成本（预估，未实测，云端实测后填表）：** 按每张纯生成约 25 秒算，712 张纯生成约 5 小时；加上换权重、换姿势、打分、备份的时间，**计划 2 个工作日的实例时间，而不是 v4 的 1 天**。租卡费用按约 $0.24/小时算，纯生成约 $3.8–$5.8（2 天按 Stop 过夜、不连续跑计）；**以上是预估，不是承诺——实际单张耗时以云端实测为准，实测后填表。**
- **打分成本也翻倍：** Muse 按 §7 的 6 维表逐张盲比打分，712 张的打分工作量约是 v4 的 2.3 倍；打分时仍按盲比纪律（不看路线名、不看权重、不看 seed、不看上一轮分数），不要为了省时间跳过盲比。

**阶段 1 的测量结论怎么写（v5 改，按 §1.1 二元决策表）：** 测完按 §1.1 写结论：最好那条路线的脸维中位数 ≥80 → 提请用户确认为终线；<80 → 换栈或停（见 §5.1.6），**不降线、不设 75–79 / 70–74 档位**。**InsightFace 全部预案试完还不通时，结论必须写“阶段 1 测量不完整（B2/B3/PuLID 未测，D-0～D-3 已全部试过，日志见附），天花板是部分天花板”，不许写“阶段 1 通过”，不许写“阶段 1 失败”——写“不完整 + 已试过的预案 + 用户选了哪一条”。**

**阶段 1 进双人的条件（二者都要，v5 改成 10 张口径）：** 单人 10 张里至少 **5 张**脸目测 ≥70%、画风 ≥85%，且换一个姿势/表情提示词后脸不崩（不是只会摆原图那一个姿势）。达不到，就停在阶段 1 修权重/换脸锁，不要进双人、不要进阶段 2。修完重测一轮，最多重测两轮；两轮还不过，停下来向用户汇报，不要烧第三轮。

#### 5.1.6 换栈规则（v5 新增，用户 2026-12-02 15:24 CST 定，第一种）

**触发条件（写死）：** 阶段 1 全部栈（B0/B1/B2/B3 四条路线 × 四臂，含 A-control 对照）都到不了 80——即最好那条路线的脸维中位数 <80，**且**画风维中位数 <90（两条都要看，只看脸不看画风不算触发）。

**换栈顺序（写死，只有一条路，不许自己加）：**

1. **先试阶段 2 LoRA+FaceID 叠加栈。** 用阶段 1 生成的 15–20 张图（最好那条路线出的图）训男 LoRA（Kohya，rank 16–32，权重 0.6–0.8，见 §6），再叠加 FaceID（0.7）重测 10 张（2 种动作/场景，每种 5 张），按 §7 的 6 维表盲比打分，取中位数。
2. **阶段 2 叠加栈测到 ≥80（且画风 ≥90）→ 提请用户确认为终线，进双人（§5.3）和交付（§5.4）。**
3. **阶段 2 叠加栈也到不了 80 → 停。** 停下来，报用户，汇报内容写死三样：阶段 1 最好那条路线的实测数（脸维中位数、画风维中位数、离 80 差几分、差在哪一维）、阶段 2 叠加栈的实测数（同上）、以及“已试过的全部路线清单”（四臂 × 四路线 × A-control，一个不少）。**停下来之后，由用户决定下一步（补参考图、换任务方向、还是接受实测数），团队不许自己决定、不许自己降线、不许自己换别的栈接着试。**

**备选栈范围（写死，不许扩大）：**

- **阶段 2 LoRA+FaceID 叠加栈是唯一的换栈目标。** 它是唯一有公开依据指向 80 的路线（Apatero 单人写真叠加 95%，见 §1.1 (a)；动漫双人部分仍无依据，阶段 2 的结果本身就是验证）。
- **Pony/WAI/NoobAI 不是换栈后路。** 它们是阶段 1 的平行臂（见 §5.2），已经在阶段 1 里和 Animagine 同场测过了；阶段 1 全部栈到不了 80，说明“换个底模再测一遍零样本”这条路已经走完了，**再把 Pony/WAI/NoobAI 当“换栈目标”重新测一遍，只是重复同一套已经失败的方法**——v5 不许这么做。
- **不许换的栈（写死）：** 不许换成“再测一轮零样本”（B0/B1/B2/B3 换个权重再跑一遍）、不许换成“换个底模再测零样本”（Pony/WAI/NoobAI 已经测过了）、不许换成“降线交付”（70/75–79 档位已删除）。

**为什么选第一种（Muse 的推荐理由，用户 2026-12-02 15:24 CST 已确认“就按你说的，选第一种”，写进 v5 备查）：** (1) 阶段 2 叠加栈是唯一有公开依据指向 80 的路线（Apatero 95%，v4 重审主张 14 已通过）；(2) 再跑更多零样本臂只是重复同一套已经失败的方法；(3) 阶段 2 是最便宜的聚焦尝试（只训男 LoRA 一次、长期复用），比换底模重测全部四臂便宜得多。

### 5.2 底模对照（单人出结果后，同一天接着跑；双人只在锁死的主底模上测）

沿用 v4 §5.2（Pony 第二套完整平行方案、WAI 先测、NoobAI 备用、顺序 M→P→W→N、主底模锁定条件）。详见各自平行文件，本节只列顺序，**张数改成 10 张**：

| 顺序 | 组 | 底模 | 内容 |
|---|---|---|---|
| 1 | M1/M2/M3 | Animagine | §5.1 阶段 1 单人（B0/B1/B2/B3），先女后男，各 **10 张**（2 种动作/场景，每种 5 张） |
| 2 | P1/P2/P3 | Pony | pony-parallel §3.2 单人，先女后男，各 **10 张**（P1 → P2 → P3，不设门槛） |
| 3 | W1/W2/W3 | WAI v16 | wai-noobai-parallel §3.2 单人，先女后男，各 **10 张** |
| 4 | N1/N2/N3 | NoobAI Eps 1.1 | wai-noobai-parallel §3.3 单人，先女后男，各 **10 张**；N 臂单人可以移到第二天早上，不要压缩每组 10 张 |
| 5 | 双人 | 四臂 | 见 §5.3，各臂 D1/D2/D3 全跑，姿势同样锁死，OpenPose 两道预校验（全量参数）+ 动态蒙版（全身关键点）四臂同理 |

**主底模锁定：** Animagine 留任的条件是 §7 单人档（脸 ≥70、画风 ≥85）至少有一组达到（10 张口径：至少 5 张脸 ≥70%）；某臂同时高 10 分以上才汇报换不换（§3.1）；WAI 的旧升格条件已被 wai-noobai-parallel §0 的决定取代（测试门槛取消，换主门槛仍是 10 分线）。锁死后进 5.3 双人，**以后换 LoRA/插件时底模不动**。

### 5.3 阶段 1 后半：双人（前提：单人已通过；姿势先锁死，不随机）

**测试姿势（先锁死）：** 图 4 宫殿大厅并排站立，女左、男右，身体不重叠。用户第一张新图的场景/动作/表情还没给，在用户给之前，测试一律用这个姿势。

**D1 的前置条件（两道预校验，见 §1.2）：** 开 D1 采样之前，必须先有 OpenPose 骨架（首选从图 4 提取 DWPose/OpenPose，备选构图草稿提取，再备选手画站位框）+ 预校验 A（裸生成站位校验）通过 + 预校验 B（加载正式 ID/风格权重后的站位校验）通过，**两道都必须用与正式采样完全一致的全量参数**。**预校验 A 或 B 不过，D1 不开采样，直接走 D2；强度 1.0 下预校验不通过，不许降强度。** 四臂的 D1 都同样处理。

| 组 | 路线 | 具体设置 | 张数（v5 改） |
|---|---|---|---|
| D1（并列主路线之一） | ControlNet OpenPose（强制前置，强度 **1.0 硬约束**，end 1.0）+ 动态蒙版 + IPAdapterRegional，姿势锁死 | **OpenPose 强度是硬约束值 1.0（v5 改，不再是 0.6–0.8 区间），start 0.0，end 1.0；预校验 A + B 都要过（见 §1.2，全量参数）；动态蒙版：以 OpenPose 脸框、肩、肘、髋、膝、脚踝全部关键点为锚点，覆盖全身，外扩生成每人多边形蒙版，蒙版随骨架动；** Plus 各 0.6–0.7，FaceID 各 0.6–0.7（只在认出脸时用）；风格分支图 1 单独 0.5；基底提示词只写共享场景，每区提示词只写那个人，区域 = 该人的动态蒙版，不是固定左半/右半。**男分支锁死**：男参考图、男提示词、男权重固定，换女时原样不动；**女分支是插槽**：当前女 = 图 2，换女只换女参考图 + 女提示词，权重按新女重测。`IPAdapterRegional` 在云端 Manager 里有没有、是哪个版本，第 1 步核对时一并记下，没有就走 D2/D3，不要现装现猜 | **10 张**（2 种动作/场景，每种 5 张） |
| D1-S（换女测试，D1 通过后同一天跑） | 同 D1，只换女 | 男分支、底模、风格分支、seed、姿势、**OpenPose 骨架**全部不动，只换女参考图 + 女提示词，出 **10 张**（2 种动作/场景，每种 5 张）。**目前没有第二张女图**：先用图 2 女的不同姿势/服装当代理，测“换人流程通不通”，不把代理结果当成“新女角色已锁定”。真正换女时，用户需另给一张新女参考图，再按同一流程重测 10 张 | **10 张** |
| D2（并列主路线之一，v5 升格） | 先构图、后锁脸（四类独立蒙版） | 第 1 遍：只用区域提示词（不带脸 ID）出双人构图，挑构图最对的一张冻结；第 2 遍：按实际位置画**四类独立隔离蒙版**（见 §1.2 改 4），逐人蒙版重绘：**男只用男的 FaceID/InstantID（后期只用男 LoRA），女只用当前女的 FaceID/InstantID**，去噪 0.4–0.5，另一人全程被蒙版挡住；最后 FaceDetailer 一遍。**四类蒙版写死：(a) 脸部蒙版 = FaceDetailer bbox 向内缩 10%（只留脸核心，不含头发边缘）；(b) 头发蒙版 = 该人头发区域（按实际发丝范围画，不含对面头发）；(c) 服装蒙版 = 该人服装区域（裙/袍/肩甲/腰带各自圈定）；(d) 配饰蒙版 = 该人配饰区域（琵琶、金流苏等）。每类蒙版只绑定对应人物的特征参考，蒙版外区域在重绘时全程锁定，不许动。** 换女时只重做女的那四类蒙版重绘，男的那四类不动。**D1 和 D2 都跑 10 张、都按双人关口打分，取分高的那条当双人主路线进阶段 2；D1 前置不成立时，只跑 D2，D2 就是唯一主路线** | **10 张**（2 种动作/场景，每种 5 张） |
| D2-S（换女测试，D2 通过后同一天跑） | 同 D2，只换女 | 构图和男脸重绘结果不动，只换女参考图，重做女脸蒙版重绘，出 **10 张**（2 种动作/场景，每种 5 张）。代理规则同 D1-S | **10 张** |
| D3（备用，仅并排不重叠） | 单人定格、再补画另一人 | **定格男、补画女**：用阶段 1 最好的**男**单人图原像素放右半幅，左半幅空地只用当前女的分支 `SetLatentNoiseMask` 重绘（去噪 1.0，右半幅在蒙版外）；负向加 `2girls, multiple girls, crowd, duplicate`，左半幅只留一个身体的宽度，防女翻倍。换女时男那半幅原封不动，只重画左半幅。**D3 里保留固定半幅分法，那是 D3 自己的机制，不是 D1 的遮罩** | **10 张**（2 种动作/场景，每种 5 张） |
| D4（对照，只跑一次） | PuLID Flux II 双分支 | 先测显存：Flux FP8 + 两个 Apply PuLID Flux，OOM 就停；能跑再出 4 张：左 = 提示词第一个人，右 = 第二个人，各 0.6–0.8，FluxGuidance 2.5–3.5，Euler 20 步，CFG 1.0，1024 级。显存说法冲突（12G vs 18G vs 24–40GB），按“可能 OOM”处理。**v5 新增：D4 的 Flux 版 PuLID 包未核实（cubiq/PuLID_ComfyUI 是 SDXL 专用的，Flux 版是另一个独立包），跑之前先核实那个包的地址和版本，核实不了就 D4 记为“包未核实，跳过并写明原因”，不要悄悄不跑、也不要拿 SDXL 包硬跑 Flux** | 4 张（不变） |
| D5（探索，有时间才测） | Unblend 自动分人 | 只测 4 张：`[CHAR1]` 女、`[CHAR2]` 男各 35–45 token、等长；不把结果当成参考图脸的证据，只看它“文字身份分不分得开” | 4 张（不变） |

**双人通过关口（进下一阶段的条件，全部都要，v5 改成 10 张口径）：** (a) 10 张里至少 **8 张零串模**（脸没换边、头发没串色、配饰没跑错脸、无多余人）；(b) 每人脸在至少 **5/10 张**里 ≥70%，且两人同张里的脸同时 ≥70% 至少 **2 张**；(c) 画风 ≥85%（双人这关先按 85%，不是终验收的 90%）；(d) 换一个并排姿势后，串模率不升到 2/10 以上（即零串模仍 ≥8/10）；**(e) 换女关口：D1-S / D2-S 换女测试后，男角色脸仍 ≥70%（至少 5/10 张）且零串模 ≥8/10，否则不算过。**
**达不到怎么办：** D1 前置不成立（骨架/预校验 A/B 不过）→ 不开 D1 采样，直接走 D2；D1 不过 → 同一天跑 D2；D2 不过 → 跑 D3（仅并排）；D1+D2+D3 都不过 → 停下来，向用户汇报，**不要进阶段 2 的 LoRA 训练**（LoRA 只会把双人串模的错误固化下来），也不要开 D4 当主路线。D4 显存 OOM 或画风不像图 1，就记为“Flux 对照失败”，不追加下载、不换底模。换女测试不过（男脸掉或串模）→ 停下来汇报，不要进男 LoRA 训练，也不要把女角色临时烤进男分支里凑合。
**双人分数的诚实写法（v5 保留）：** 双人 D1/D2 的依据目前只有方法论指南（Apatero 双人指南、Latent Couple 等），**没有任何 ≥80 的数字**。v5 大纲里双人只能写“方法有公开指南支撑，分数待阶段 1/阶段 2 实测”，不能写“能稳定到 80”。双人能不能到 80，由 §5.3 的 10 张实测 + 阶段 2 的重测回答。

### 5.4 R1 / R2 实测（主底模上，不乘底模数）

沿用 v4 §5.4（同提示词、同 seed，各 4 张；R1 直接交付，R2 低去噪 0.2–0.35 精修一遍；时间精确数云端实测后填表，不编）。**R1/R2 各 4 张不变——它们是交付路线比较，不是阶段 1 测量路线，不跟着 10 张走。** R1/R2 在四臂上都测，分底模记（见各平行文件 §4/§5），不要混成一个数。

---

## 6. 阶段 2：角色 LoRA（只有单人 + 双人都通过、且用户定了线才开）

沿用 v4 §6（数据集 bootstrap、标注、训练设置 Kohya rank 16–32、男/女分开处理、只训男 LoRA 是长期资产、女按场景训、使用方法权重 0.6 起步、训练时间/显存未核实）。开工条件改成：**阶段 2 的开工条件加两个——(i) 阶段 1 的测量结论必须是“≥80，用户已确认为终线”，或 (ii) 阶段 1 全部栈都到不了 80、按 §5.1.6 换栈规则进阶段 2 再冲。** 阶段 1 结论是“未达 80 且不走换栈规则”时，**不进阶段 2**，不要硬训。**阶段 2 宣称有到 80 的路径，依据只有一条：Apatero 单人写真叠加 95%（§1.1 (a)）。** 动漫双人部分仍无依据——阶段 2 的结果本身就是验证，训完重测 10 张（2 种动作/场景，每种 5 张），测不到就按 §5.1.6 第 3 条停下来报用户。**不许把“阶段 2 有希望到 80”写成“阶段 2 能到 80”。**

---

## 7. 验收线（三线三档，怎么量才算证明）

### 7.1 三线

沿用 v4 §7.1（Muse 目测 6 维主线、机器分数辅线永不作关口、用户一票否决）。无改动。

### 7.2 打分表（云端第一天开测之前就要锁死，不许现编）

沿用 v4 §7.2 全文（盲比纪律、6 维表、0–100 锚点、分怎么算、打分人校准、机器分数永不作关口的理由），**只改一处：每维的中位数和“过关张数”都按 10 张算**（10 个数从小到大排，取第 5 和第 6 个数的平均作中位数；“过关张数”= 该维 ≥ 阈值的图有几张，10 张口径）。其余全文不变，不再重复抄——Gate 1 v5 的大纲里同样贴全表（见 §12.1）。

### 7.3 三档关口（全部都要，缺一条就不算过）

沿用 v4 §7.3 的三档表（单人档脸 ≥70 / 画风 ≥85、双人档与 Q2 §5 逐字对齐、终图档脸 80 / 画风 90、用户降标规则、每轮只给用户看最好 2–3 张、不过怎么办最多重测两轮）。**数字的地位改成（v5 改，二元决策，不设档位）：**

- **单人档、双人档的数字是“进下一阶段的线”，不是“终线”。** 单人脸 ≥70、画风 ≥85 是“值得继续测”的线，不是“已经到 80”的线。**单人档的张数口径改成 10 张：10 张里至少 5 张脸 ≥70%、画风 ≥85%。双人档的张数口径改成 10 张：见 §5.3 关口 (a)–(e)。**
- **终图档的脸 80 / 画风 90 是“用户授权的目标值”，不是“已验证终线”，也不是“团队自定的暂定线”。** 阶段 1 实测之前，它的前缀永远是“目标值”；阶段 1 实测之后，按 §1.1 二元决策表走：**≥80 提请用户确认为终线；<80 换栈或停，不降线。70 分底线与 75–79 / 70–74 档位已全部删除，不存在“接受实测数作终线”的选项。改终线的只有用户，团队不许自己改；用户也已明确不降线（见 §0）。**
- **差值栏必须填（v4 已有，v5 再强调）：** 脸中位数离目标值 80 还差几分、画风离目标值 90 还差几分、差在哪一维。**差值栏只记、不判**，但没有差值栏的打分日志不算数。

### 7.4 第三人模糊兜底

沿用 v4 §7.4（能模糊的 / 不能模糊必须重抽的 / 按顺序试 / 模糊后重新打分）。无改动。

---

## 8. 下载清单（分 MUST / LATER / DEFERRED）

沿用 v4 §8（MUST-A 约 13–15 GB、MUST-B 约 5.2 GB、合计约 18–20 GB；四臂都加时约 39–41 GB；LATER 确定项只有秋叶整合包 2.8 GB（v4 写的文件名带“.7”后缀，该后缀未核实，见下条）；DEFERRED 约 63.7 GB 不下；节点清单）。**改两处：**

- **LATER 项的写法改成：秋叶 v3.2 整合包 2.8 GB（只写 v3.2，不写 3.2.7——“v3.2.7”后缀未核实，见 §1.3）。** 等新电脑到货、用户确认文件版本后补写。
- **节点安装清单（v5 改，见 §4 节点锁定表 N1–N11）：** 节点不是模型文件，不在 MUST-A/B 的 GB 数里；节点按 §4 的表（**commit 哈希锁定**）+ `PROVISIONING_SCRIPT` 装，装完记进 `/workspace/nodes-py313.txt`。**N8 的地址已纠正（`gokayfem/ComfyUI-BiRefNet` 不存在，改用 ComfyUI 原生 BiRefNet 为主、lldacing 版为备）；N5 已纠正（cubiq/PuLID_ComfyUI 是 SDXL 专用的，Flux 版另有包，D4 跑之前先核实）。**

---

## 9. 分工与巡查（谁干什么，谁不干什么）

沿用 v4 §9（Muse 看图打分、豆包 Pro Gate 1 首审、Gemini Neon Gate 2 终审、Grok 不安排重活、豆包/DeepSeek 免费执行层、WorkBuddy、用户只下指令做验收、出图循环、每天流程）。豆包 Pro 那一行改成：**审 v5 §12 的 1 页大纲 + 关键论点清单（第五次重审），先设法证伪，列 3 个最强反对意见，逐条核对关键主张 vs 来源；核心主张失败 = KILL，不打补丁。** Gate 2 不由豆包 Pro 兼任。

---

## 10. 仍未核实 / 风险清单（不要当成已定，Gate 1 重点盯）

v4 的 28 项全部保留，再加 6 项（29–34）：

29. **N8 仓库地址错误已纠正，但原生 BiRefNet 在模板 ComfyUI 版本里能不能直接调用，未核实。** v4 写的 `gokayfem/ComfyUI-BiRefNet` 不存在（2026-12-02 核实，HTTP 404）；v5 改用 ComfyUI 原生 BiRefNet 为主（核心自 2026-05 已内置）、lldacing 版为备。云端第 1 步核对时先确认原生能不能直接调用，能用就用原生，不能用再装 lldacing，不要现猜。
30. **D4 的 PuLID Flux II 包未核实。** cubiq/PuLID_ComfyUI 是 SDXL 专用的，Flux 版是另一个独立包，地址和版本未核实。D4 跑之前先核实，核实不了就 D4 记为“包未核实，跳过并写明原因”，不要悄悄不跑、也不要拿 SDXL 包硬跑 Flux。
31. **insightface 2.1 与各 face 节点的 API 兼容性未核实。** PyPI 2.1（2026-10-03）本身存在已核实，但它与 FaceID/InstantID/PuLID 各节点的 API 兼容性未核实；D-0 就是验证它的地方，通过前不得把 2.1 写进定稿。
32. **B-full 的驱动门槛未实测。** cu130 要求宿主机驱动 ≥580（Vast 文档称 cuda-13.x 镜像需驱动 ≥580），租卡当天 `nvidia-smi` 实测为准；低于此只能走 B-minimal，Torch 仍分歧，Stage 1 基线重测。
33. **InsightFace 0.7.3 在 Linux py313 上无公开预编译轮子，须源码构建。** PyPI 0.7.3 是 sdist-only，社区 Linux 轮子只到 cp312；构建可能因 onnx 构建依赖 cmake 而失败，或装上后 onnxruntime-gpu 与 CUDA 配对错误导致 ReActor 回落 CPU（Gourieff #90 前例）。Linux 是否同样出现未核实；B 的验证关必须包含“`FaceAnalysis` 实际检出 CUDAExecutionProvider 且 ReActor/FaceID smoke test 走 GPU”。
34. **“v3.2.7”后缀未核实。** 本地版本三元组 Python 3.13.11 / Torch 2.13.0+cu130 / ComfyUI v0.30.2 属实（对应 v3.2，阿里云开发者社区文章），但文件 `ComfyUI-aki-v3.2.7z` 里的“.7”后缀没有独立佐证；**v5 全文只写 v3.2，不写 3.2.7**，等用户确认文件版本后补写。秋叶 B 站空间与 Quark 盘本次未成功打开原文核对，也列为未核实。

---

## 11. 未确认项（执行前必须逐项打勾）

- [] Gate 1 第五次重审通过（见 §12；不通过就按 KILL 规则停，不要租卡、不要下载）
- [] Gate 2 终审（Gemini Neon）通过
- [] 用户给第一张图的场景/动作/表情文字（本文件不编造，测试先用图 4 宫殿大厅占位）
- [] 用户给第二张女参考图（真正换女测试用；没有就只做代理测试）
- [] InsightFace AntelopeV2 能否认出图 2、图 3 的动漫脸（云端第一天按 §1.4 完整测试预案走；全部试完还不通才停下来报用户；全死时 B2/B3/PuLID 记为“环境失败，未测”）
- [] `IPAdapterRegional` 在云端有没有、是哪个版本（云端第一天核对）
- [] OpenPose 骨架能不能从图 4 提取、预校验 A/B（全量参数）能不能通过、动态蒙版（全身关键点）能不能生成（云端第一天 D1 之前测；不过走 D2；强度 1.0 下不通过不许降强度）
- [] Vast.ai 当天 5070 Ti 列表价格与可靠性（租时以当时列表为准）
- [] 许可：Flux dev 非商业、Pony 改版 Fair AI、InstantID 仅研究用途、InsightFace 非商业、NoobAI 禁商业化且衍生 LoRA 必须开源——商用前再核对，本次个人测试先注明（用户已明确：本任务图片不作商业用，NoobAI 的限制不构成障碍）
- [] 本地复核清单 L-1～L-9（见 §1.3 / §4.5，新电脑到货后才做，今天不做）
- [] 节点锁定表 N1–N11 的 commit 哈希（见 §4；云端第 0 步按表装，装完核对 commit）
- [] D4 的 PuLID Flux II 包地址和版本（见 §10-30；核实不了就 D4 跳过并写明原因）

---

## 12. Gate 1 第五次重审包（下一棒直接送审，不要自己跑 Gate 1）

**送审说明（给下一棒 Muse / 调度员，不要改）：**
- 送审人：**豆包 Pro**（`doubao-seed-2-1-pro-260915`，火山方舟 API，账号 [已脱敏]）。GLM-5.3-Flash 仍未开通，继续由豆包 Pro 顶替 Gate 1（用户 2026-12-02 13:28 CST 已批准换人）。
- **调用方式：流式调用，超时放宽到 300 秒。** 上次 Gate 1 的教训：第 1–2 次用 helper `chat.py`（60 秒超时）两次失败，第 3 次改用流式、300 秒超时，247 秒才成功；v2 重审流式 253.9 秒成功；v3 重审流式 332.7 秒成功；v4 重审流式 306.5 秒成功。**不要再用 60 秒 / 120 秒的 helper 跑长审稿**，不要把超时当成“模型不可用”。注意：300 秒是单次读取超时，不是总时长上限（v3 总耗时 332.7 秒仍成功）。
- 送审范围：**只送下面这 1 页大纲 + 关键论点清单（Gate 1 规则：只审大纲 / 关键主张，不审全文细节，不看像素图）。** 不要把本文件全文原样塞进去。**大纲里必须展开 v4 审稿人说“全文有、大纲没有”的三样（来源链接、L-1～L-9 复核清单、6 维打分表），再加 v5 新增的两样：节点锁定表（N1–N11 commit 哈希）、换栈规则全文。**
- 审稿人独立性：豆包 Pro 不是起草人（起草是 Muse 协调 + Q1–Q5 团队讨论），可以放手挑错。审稿方式按对抗性审核规则：**先设法证伪，列 3 个最强反对意见，逐条核对关键主张 vs 来源；核心主张失败 = KILL 整份方案，不打补丁；通过 = 放行去 Gate 2（Gemini Neon）。**
- Gate 2 不由豆包 Pro 兼任。

### 12.1 送审的一页大纲（审的是这些主张）

- 目标：图 1 画风（厚涂动漫、中式奇幻、暖光宫殿）+ 图 2 女（白发、琵琶、蓝白裙）+ 图 3 男（黑白长发、白袍黑肩甲）统一出图；图 4 只对标，不进任何参考图节点（**例外只有一处：图 4 的姿势可以提取成 OpenPose 骨架，骨架图里只有线条、没有人物像素**）。硬件 RTX 5070 Ti 16G，先租同型号云卡跑通，再按对齐表搬回本地同型号新电脑。交付尺寸锁死 1216×832 横版。
- **脸 80 的定位（v5 核心，用户授权，审稿人判的就是这句授权）：用户 2026-12-02 15:21 CST 拍板，原话“未达 80 就换栈或停，不降线。”终验脸 80 / 画风 90 是用户授权的目标值，不是团队自定的暂定线、不是不可协商的硬约束；阶段 1 是测量实验（先测 InsightFace 能不能认出图 2/图 3 的动漫脸，再测 Plus / FaceID / InstantID / PuLID 各自的天花板，每条路线 10 张、2 种动作/场景、6 维打分，取中位数），测完把实测数报给用户。70 分底线与 75–79 / 70–74 档位已全部删除，不存在“接受实测数作终线”的选项。**
- **二元决策表（v5 改，测完按表走，定线的人是用户，不是团队）：最好那条路线的脸维中位数 ≥80（且画风 ≥85）→ “目标值 80 已测到，提请用户确认为终线”，用户确认后按原计划进双人和阶段 2；<80 → “目标值 80 未测到”，按 §5.1.6 换栈规则走：先试阶段 2 LoRA+FaceID 叠加栈，测到 ≥80 提请用户确认为终线；阶段 2 也到不了 80 → 停下来，报用户（实测数 + 已试过的全部路线清单），由用户决定下一步，团队不许自己决定、不许自己降线。**
- **换栈规则全文（v5 新增，用户 2026-12-02 15:24 CST 定，第一种）：触发条件——阶段 1 全部栈（B0/B1/B2/B3 四条路线 × 四臂，含 A-control 对照）都到不了 80（最好那条路线的脸维中位数 <80，且画风维中位数 <90，两条都要看）。换栈顺序——(1) 先试阶段 2 LoRA+FaceID 叠加栈（用阶段 1 生成的 15–20 张图训男 LoRA，Kohya rank 16–32，权重 0.6–0.8，再叠加 FaceID 0.7 重测 10 张，2 种动作/场景，每种 5 张，6 维盲比打分取中位数）；(2) 阶段 2 测到 ≥80（且画风 ≥90）→ 提请用户确认为终线，进双人和交付；(3) 阶段 2 也到不了 80 → 停下来，报用户，由用户决定下一步，团队不许自己决定、不许自己降线、不许自己换别的栈接着试。备选栈范围写死——阶段 2 LoRA+FaceID 叠加栈是唯一的换栈目标；Pony/WAI/NoobAI 是阶段 1 的平行臂，已经在阶段 1 里和 Animagine 同场测过了，不是换栈后路；不许换成“再测一轮零样本”、不许换成“换个底模再测零样本”、不许换成“降线交付”。选第一种的理由（用户已确认）：(1) 阶段 2 是唯一有公开依据指向 80 的路线（Apatero 单人写真叠加 95%，主张 14 已通过）；(2) 再跑更多零样本臂只是重复同一套已经失败的方法；(3) 阶段 2 是最便宜的聚焦尝试（只训男 LoRA 一次、长期复用）。**
- **80 的依据（诚实写法，只写这两条，不许写别的数字当证明）：** (a) Apatero 叠加栈 95%（https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ，LoRA 83–85% + FaceID v2 88–90% → 叠加 95%，每种条件 20 张图、人眼 0–3 量表换算）——**只支撑阶段 2（LoRA + FaceID 叠加）有希望到 80，支撑不了阶段 1 零样本、更支撑不了双人；场景是写真单人，不是动漫双人。** (b) Apatero 动漫三层栈 80–90%（https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ，“训练好的 LoRA + 加权提示词 + IPAdapter/ControlNet 三层叠加，跨生成 80–90% 一致性”）——**只能当方向性引用，不能当达标证明（无测量方法、无样本量、前提是 LoRA、无双人数字）。** 以下数字明确不许当证明：aiofm FaceID 80–90%（写真人设、无测量）、InstantID 0.78（照片论文 ArcFace 基准，不到 0.80）、AIFR 90.2%（arXiv:2611.15764，测的是人脸识别、不是生成，90.2% 靠的是不在本任务技术栈里的新恢复模块；AIFR 只能用来解释“为什么照片数字不能套动漫”——原始 ArcFace 在动漫肖像上只有 66.1%）。
- 主路线：SDXL Animagine XL 4.0 Opt（6.94GB），文生图从头生成，绝不用图 2/图 3 作图生图源图。Euler a 25–28 步，CFG 5，底图 1216×832，batch 1。
- 人物：图 2/图 3 先用 BiRefNet_toonout 抠图存 PNG 带透明；阶段 1（测量实验）：IPAdapter-Plus 人物分支 0.75（扫 0.65/0.75/0.85）+ FaceID Plus V2 0.7（只在 InsightFace 认出动漫脸时用），同时加测 InstantID 和 PuLID SDXL，**新增 B0 Plus Face（不依赖 InsightFace）**，先单人后双人；**每组 10 张、至少 2 种动作/场景（用户 2026-12-02 15:22 CST 同意），阶段 1 总图数 712 张（v4 是 304 张，约 2.3 倍），纯生成约 5 小时（每张约 25 秒，未实测），计划 2 个工作日的实例时间，租卡费用约 $3.8–$5.8（约 $0.24/小时，Stop 过夜、不连续跑计；以上是预估，不是承诺）。** 阶段 2（只有单人 + 双人都通过、且用户定了线或按换栈规则进阶段 2 才开）：用阶段 1 生成的 15–20 张图训角色 LoRA（Kohya，rank 16–32，权重 0.6–0.8），只训男、长期复用，女按场景训、不永久化。**阶段 2 宣称有到 80 的路径，依据只有 Apatero 单人写真叠加 95% 这一条；动漫双人部分仍无依据，阶段 2 的结果本身就是验证，训完重测 10 张，测不到就按换栈规则停下来报用户。**
- 风格：图 1 整幅单独走 IPAdapter-Plus 风格分支 0.5（扫 0.4/0.5/0.6，style transfer）。
- 双人：**ControlNet OpenPose 是 D1 的强制前置条件，不是可选项。OpenPose 强度是硬约束值 1.0（v5 改，v4 是 0.7 起步扫 0.6/0.7/0.8），start 0.0，end 1.0（采样全程约束站位）。** 骨架首选从图 4 提取 DWPose/OpenPose，开采样之前先过两道预校验：**预校验 A（裸生成站位校验）+ 预校验 B（加载正式 ID/风格权重后的站位校验），两道都必须用与正式采样完全一致的全量参数（步数、CFG、随机种子、所有权重），跑完全量采样后再校验站位，禁止短步数、降 CFG、改 seed 的轻量预校验**，标准都是两人、女左男右、身体重叠 ≤10%、无第三个人，+ 脸框不超出动态蒙版；**强度 1.0 下预校验不通过，不许降强度，直接走 D2**（强度 1.0 可能把人物锁僵、表情放不开，这是 D1 的已知代价，由打分表第 6 维量出来，D2 是并列主路线、不是降强度的替代品）。**D1 的动态蒙版绑定脸框、肩、肘、髋、膝、脚踝全部关键点（v5 改，v4 只绑肩/髋），覆盖全身，蒙版随骨架动；再用 IPAdapterRegional（每区提示词只写那个人，区域 = 该人的动态蒙版）；D2（先构图、后锁脸）是并列主路线，隔离扩到四类独立蒙版——脸部（FaceDetailer bbox 向内缩 10%）+ 头发 + 服装 + 配饰，每类蒙版只绑定对应人物的特征参考，蒙版外区域全程锁定，去噪 0.4–0.5；D1 和 D2 都跑 10 张、都打分，取分高的进阶段 2；** 再不过走 D3 固定男单人图原像素、只内绘女。随机站位不测。**四臂（Animagine / Pony / WAI / NoobAI）的 D1 都同样处理，各臂只换提示词方言和 CFG/CLIP skip，不换 OpenPose 这一步。双人分数的诚实写法：双人 D1/D2 的依据目前只有方法论指南（见来源链接），没有任何 ≥80 的数字；大纲里双人只写“方法有公开指南支撑，分数待实测”，不写“能稳定到 80”。双人通过关口（10 张口径）：(a) 至少 8 张零串模；(b) 每人脸在至少 5/10 张里 ≥70%，且两人同张里的脸同时 ≥70% 至少 2 张；(c) 画风 ≥85%；(d) 换一个并排姿势后零串模仍 ≥8/10；(e) 换女测试后男角色脸仍 ≥70%（至少 5/10 张）且零串模 ≥8/10。**
- **双人方法来源链接（大纲里贴链接本身，不只写名字）：** 漫剧双 IP-Adapter：https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html ；Apatero 双人锁身份：https://www.apatero.com/blog/multi-character-scenes-two-locked-identities ；Latent Couple / Latent Couple Pose：https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807 。**这三条证明的是“OpenPose + 区域提示 + 蒙版”这套组合是创作者实测过的，不证明“本任务的 D1 一定能过”——D1/D2 能不能过，由 §5.3 的 10 张实测回答。**
- 精修：R1 直出（FaceDetailer 一遍，直接交付 1216×832）与 R2 同尺寸精修（低去噪 0.2–0.35，只修脸和细节）两个都测，各 4 张，不做 2 倍放大。脸换错只做蒙版局部重绘；第三人只在边角背景时局部模糊。
- 云端：**Vast.ai 官方 ComfyUI 模板只含核心程序，第三方节点要现装，不再写“原样跑通”。** 模板 Python 3.12，不升级模板自带的 `/venv/main`（只作回滚）；**云端另建 py313 venv 向本地对齐（B 方案，见下），节点按 commit 哈希锁定表 N1–N11 + `PROVISIONING_SCRIPT` 装**，装完跑两步冒烟（核心冒烟 + 节点冒烟），冒烟通过产出三份锁定文件（`env-freeze-py313.txt`、`nodes-py313.txt`、`models-sha256.txt`）。先跑 Animagine 纯文生图冒烟。**InsightFace 不通时，先走完整测试预案（D-0 装 2.1 诊断 30 分钟 → D-1 换模型包 antelopev2/buffalo_l 20 分钟 → D-2 源码构建 0.7.3 40 分钟 → D-3 权重直跑层研究性预案 30 分钟，总上限 120 分钟），全部试完还不通才进 D-4（停下来，报用户三选一：只测 B0/B1-Plus，B2/B3/PuLID 记为“环境失败，未测” / 换云端环境重测 / 停下来等本地重测），不许自动进阶段 2。诚实写法（v5 改）：MediaPipe/YuNet 不能替代 InsightFace（只给检测框，不给 512 维 embedding；无公开项目跑通过）；B2/B3/PuLID 在 InsightFace 全死时记为“环境失败，未测”，不记 0 分、不冒充测过；审稿人 §4 3.1 的字面要求（“替代依赖确保不依赖 InsightFace 仍可完整运行”）技术上做不到，v5 不假装做到，改写诚实的替代处理。** 显存卸载只在报 OOM 时按梯子 0→3 级一级一级加（1 级 VAE 卸载、2 级 `--lowvram`、3 级 `--lowvram` + `--novram`，各级省多少/慢多少未实测、云端实测后填表；卸载后黑图或画质下降的兜底预案见 §4）。
- **本地对齐（v5 改，走 B，不走 A）：A（本地秋叶包内强制复刻 Python 3.12）经核实不可行，作废——秋叶启动器只调用包内 `python_embeded\python.exe`，包内换版本等于重建整个环境，且无任何官方说明或第三方实测讲过这条路跑通过；Gate 1 v4 重审报告 §4 3.4 条要求的“本地必须独立搭建与云端完全一致的 Python 3.12 环境”本文件不执行，替代方案是 B。B：云端 Vast 模板另建 py313 venv（Python 3.13.11 + Torch 2.13.0+cu130），向本地秋叶 v3.2（Python 3.13.11 / Torch 2.13.0+cu130 / ComfyUI v0.30.2；“v3.2.7”后缀未核实，v5 全文只写 v3.2）对齐；B-full 首选，B-minimal（Python 3.13.11 + Torch 2.10 cu128）作降级备案并标注 Torch 分歧，Stage 1 基线重测；`/venv/main`（py312 / Torch 2.10）原样保留作回滚；InsightFace 0.7.3 在 Linux py313 上无公开预编译轮子、须源码构建，且 Gourieff #90 有 ReActor 回落 CPU 的前例，B 的验证关必须包含“`FaceAnalysis` 实际检出 `CUDAExecutionProvider` 且 ReActor/FaceID smoke test 走 GPU”。对齐表与 B 步骤 0–7、风险清单、锁定文件（`env-freeze-py313.txt` / `nodes-py313.txt` / `models-sha256.txt`）见 §1.3 / §4。L-1～L-9 全部 9 项（大纲里贴全表，不只写编号）：L-1 秋叶包实际版本（+ 启动器调哪个 Python、有没有私有补丁）；L-2 模型文件（文件名、大小、SHA256 逐项核对）；L-3 节点清单（与云端 `nodes-py313.txt` 逐项对照）；L-4 工作流 JSON（云端那份原样拖进本地，只改模型路径，不改节点参数）；L-5 冒烟图（Animagine 纯文生图，Euler a、25 步、CFG 5、1216×832、batch 1）；L-6 脸锁复核（本地跑一张带 FaceID 的单人图，与云端同一组 10 张并排比，脸分掉 10 分以上先看 L-7）；L-7 InsightFace 本地状态（加载 FaceAnalysis，用图 2/图 3 紧裁脸图各测一次）；L-8 显存/卸载（本地跑一张 1216×832 双人 D1，记显存峰值和耗时）；L-9 终图复现（同一 seed、同一工作流、同一提示词重出云端最好的终图，分差超过 5 分先看 seed/权重/路径有没有抄错）。**
- **节点锁定表（v5 新增，大纲里贴全表，不只写编号）：N1 ComfyUI-Manager commit `c9c5aef804c2`；N2 ComfyUI_IPAdapter_plus `a0f451a5113c`；N3 comfyui_controlnet_aux `c2655d2970d8`；N4 ComfyUI_InstantID `72495e806bc2`（SDXL 专用）；N5 PuLID_ComfyUI `93e0c4c226b8`（SDXL 专用，Flux 版另有包，未核实）；N6 ComfyUI-Impact-Pack `d95fdd33b7cb`（分支 Main）；N7 ComfyUI-KJNodes `a3e7a0ed74d8`；N8 主 ComfyUI 原生 BiRefNet（核心自 2026-05 已内置），备 lldacing `5443a2aa16cf`（v4 的 `gokayfem/ComfyUI-BiRefNet` 不存在，HTTP 404，已纠正）；N9 insightface 2.1 首选、0.7.3 备选（源码构建）；N10 ControlNet Union SDXL 1.0 commit `801a4a3`（只下 promax 版）；N11 kohya_ss v26.0.0 commit `45088f04af78`（接受自带 sd-scripts v0.11.1，不独立锁定 0.13.1）。锁定规则：以 commit 哈希为准，版本号仅作标注。Muse 的直接决定三点（用户 15:24 立规矩，团队内部定）：(a) N8 原生为主、lldacing 为备；(b) N1 以 commit `c9c5aef804c2` 为准；(c) N11 接受 kohya_ss 自带 sd-scripts v0.11.1，不独立锁定 0.13.1。理由见 §1.5。**
- 备选：Pony V6 XL 是第二套完整平行方案（单人 P1/P2/P3 + 双人 P-D1/P-D2/P-D3 + R1/R2 全跑）；WAI-Illustrious v16 先测、NoobAI-XL Eps-pred 1.1 备用（V-pred 1.0 不用）；Flux FP8 + PuLID Flux II 只作 D4 对照，先测显存，OOM 即停（Flux 版 PuLID 包未核实，跑之前先核实，核实不了就 D4 跳过并写明原因）。换主底模的门槛：脸维和画风维中位数同时比 Animagine 最好那组高 10 分以上，才汇报换不换，不擅自换。
- 下载：云端 MUST-A 约 13–15GB（B1）+ MUST-B 约 5.2GB（B2/B3），合计约 18–20GB；四臂都加时约 39–41GB；本地包 2.8G 等新电脑到了才下；Minimax H3 全套约 39.6G、SD1.5 ControlNet 约 9.6G、旧版本、放大模型合计约 63.7G 全部 DEFERRED 不下。
- 提示词：18+ 只写一次，不加娃娃脸、少女等同义描述；新图第一张的场景动作表情由用户定，方案不编造。
- 验收：**Muse 目测 6 维打分（取中位数、盲比），机器分数只记录、永不作关口，用户一票否决；三档线：单人脸 ≥70 / 画风 ≥85（10 张里至少 5 张），双人脸 ≥70 / 画风 ≥85 + 零串模（见上），终图脸 80 / 画风 90 是用户授权的目标值（阶段 1 先实测天花板，实测后按二元决策表走：≥80 提请用户确认为终线；<80 换栈或停，不降线）。6 维打分表全表（大纲里贴全表，不只写“6 维打分”）：** 维 1 脸 A（女，对图 2 女：脸型、五官比例、眼色红、发线、眉眼间距，不看头发长度、不看服装）；维 2 脸 B（男，对图 3 男：同上）；维 3 头发（对图 2 + 图 3：发色全白 vs 黑底白 streak、发长、发髻/束发、发丝走向、有没有串到对面）；维 4 服装/配饰（对图 2 + 图 3：蓝白裙/琵琶、白袍/黑肩甲/金流苏/黑腰带）；维 5 画风（对图 1：厚涂质感、暖光、青金宫殿、细节密度、笔触，不看脸像不像）；维 6 姿势自由度（换姿势后脸和服装还保不保）。**盲比纪律：** 不看路线名、不看权重、不看 seed、不看上一轮分数；10 张打乱顺序、同一次会话打完；每维打完立刻记进日志，不许事后改分。**0–100 锚点：** 90–100 = 和参考图同一张脸，换姿势也认得出来 / 和图 1 同一系列混进去分不出来；80–89 = 一眼认出是这个人，细节有一两处小偏差；70–79 = 认得出是这个人，但有明显偏差；50–69 = 有点像，要靠服装/头发才认得出来；30–49 = 只有一两个特征对得上；0–29 = 不是这个人 / 脸换边 / 脸崩了。**分怎么算：** 每维先算 10 张图的中位数（10 个数从小到大排，取第 5 和第 6 个数的平均），再算“过关张数”，两者都要写进日志。**串模是计数 + 一票否决：** 脸换边、头发串色、配饰跑错脸、出现第 3 个人，每张图记 0/1；串模的图，那张的脸维直接记 0 分。**打分人校准：** 打分人是 Muse（唯一能同时看到参考图和生成图像素的人）；开测之前先校准（图 2 自己对自己 = 100、图 3 自己对自己 = 100、图 4 按同一张表打一遍当参照）；API 文本审稿人看不见像素，不许他们给像素打分。**机器分数永不作关口的理由：** 原始 ArcFace 在妆容 + 动漫肖像上的平均 TAR（FAR=1e-4）只有 66.1%（AIFR 论文，arXiv:2611.15764，https://arxiv.org/html/2611.15764v2 ）；人类–卡通评价里 CLIP 与人类判断的相关性只有 0.20、DINOv2 只有 0.34、人类之间是 0.83（CHARIS 论文，arXiv:2511.08087，https://arxiv.org/pdf/2511.08087 ）；CLIP 对换脸基本不敏感（arXiv:2603.26078，https://arxiv.org/html/2603.26078 ）。

### 12.2 关键论点清单（审稿人逐条核对，每条写通过 / 存疑 / 不成立 + 一句话理由）

| # | 关键主张 | v5 的依据（审稿人核对用） |
|---|---|---|
| 1 | Animagine 比 Pony 更适合本任务 | Q5 §1：Animagine 离图 1 干净厚涂最近、1216×832 是原生尺寸；但“无公开可复现基准测试”这一点 v5 承认，结论由 §5.2 同提示词/同 seed 实测回答，不是印象定 |
| 2 | 人物 0.75 + 风格 0.5 的权重配比合理 | 无通用最优值，v5 不声称配比已证明；扫表（风格 0.4/0.5/0.6 × 人物 0.65/0.75/0.85）实测定；**无同场景调参依据，标记为待实测** |
| 3 | **阶段 1（Plus + FaceID / InstantID / PuLID / Plus Face）能测出真实天花板，阶段 2 再训 LoRA；每组 10 张、至少 2 种动作/场景** | **v5 改写：** Q1 §5：bootstrap 桥是创作者走过的路（先生成、再拿生成图当训练集；来源：locallyuncensored 原话 + 深度调研报告 §3.5，见 §13）；天花板数字本身未核实，v5 不引用 60%–70% 当事实；**阶段 1 是纯测量实验，只出数字、不下终线结论；定线是测完之后用户做的事（二元决策表，见 §1.1）；样本量改成每组 10 张、至少 2 种动作/场景（用户 2026-12-02 15:22 CST 同意），阶段 1 总图数 712 张（v4 是 304 张，约 2.3 倍），纯生成约 5 小时、计划 2 个工作日的实例时间、租卡费用约 $3.8–$5.8（预估，未实测）** |
| 4 | 单图直训 LoRA 只作一次对照实验，不作主路线 | Q1 §3：1 张图裁成 9 张还是同一张脸、同一个角度；Civitai 单图作者本人说只适合补图、不适合纯文生图 |
| 5 | **OpenPose 硬约束 1.0 + 全量参数预校验 A/B + 全身关键点动态蒙版后，D1 能分开双人；D2 是并列主路线，隔离扩到四类蒙版** | **v5 改写：** OpenPose 强度改成**硬约束值 1.0**（不再是 0.6–0.8 区间），start 0.0，end 1.0（采样全程约束站位）；预校验分两道——A（裸生成站位校验）+ B（加载正式 ID/风格权重后的站位校验），**两道都必须用与正式采样完全一致的全量参数（步数、CFG、随机种子、所有权重），跑完全量采样后再校验站位，禁止短步数、降 CFG、改 seed 的轻量预校验**；强度 1.0 下预校验不通过，**不许降强度，直接走 D2**；D1 的动态蒙版绑定**脸框、肩、肘、髋、膝、脚踝全部关键点**，覆盖全身，固定左右半幅遮罩已从 D1 删除；D2（先构图、后锁脸）是并列主路线，隔离扩到**脸部 + 头发 + 服装 + 配饰四类独立蒙版**，蒙版外区域全程锁定，去噪 0.4–0.5；D1 和 D2 都跑 **10 张**、都打分，取分高的进阶段 2；来源链接贴在大纲里（漫剧 + Apatero + Latent Couple Pose，见 §13）；**D1/D2 能不能过，由 §5.3 的 10 张实测回答，不是来源说了算；双人没有任何 ≥80 的数字，大纲里只写“方法有公开指南支撑，分数待实测”** |
| 6 | **D2 先构图、后锁脸能兜住 D1 的串模，隔离扩到四类蒙版** | **v5 改写：** Q2 §1-E：每张脸只用自己的参考、自己的蒙版，另一张脸全程被挡住；去噪 0.4–0.5 是起点，不是保证值；**隔离扩到四类独立蒙版：(a) 脸部蒙版 = FaceDetailer bbox 向内缩 10%（只留脸核心）；(b) 头发蒙版 = 该人头发区域；(c) 服装蒙版 = 该人服装区域；(d) 配饰蒙版 = 该人配饰区域；每类蒙版只绑定对应人物的特征参考，蒙版外区域在重绘时全程锁定** |
| 7 | **云端 Vast 模板 + py313 venv（B 方案）+ commit 哈希节点锁定表能跑通主链路，且全量对齐表能保证搬回本地** | **v5 改写：** 不再写“模板原样跑通”；A（本地秋叶包内强制复刻 Python 3.12）经核实不可行，作废（秋叶启动器只调用包内 `python_embeded\python.exe`，包内换版本等于重建整个环境，无任何官方说明或第三方实测）；**改走 B：云端 Vast 模板另建 py313 venv（Python 3.13.11 + Torch 2.13.0+cu130），向本地秋叶 v3.2 对齐，B-full 首选、B-minimal 备案并标注 Torch 分歧，`/venv/main` 原样保留作回滚；InsightFace 0.7.3 在 Linux py313 上无公开预编译轮子、须源码构建，Gourieff #90 有 ReActor 回落 CPU 的前例，B 的验证关必须包含“`FaceAnalysis` 实际检出 `CUDAExecutionProvider` 且 ReActor/FaceID smoke test 走 GPU”；节点 N1–N11 以 commit 哈希锁定（N8 地址错误已纠正，`gokayfem/ComfyUI-BiRefNet` 不存在，改用原生 BiRefNet 为主、lldacing 为备；N5 已纠正，cubiq/PuLID_ComfyUI 是 SDXL 专用的）；对齐表补全量对齐（Python、Torch、ComfyUI 核心、全部节点 commit、系统级依赖、模型 SHA256，见 §1.3）；复核清单 L-1～L-9 全部 9 项贴在大纲里；本地版本只写 v3.2，不写 3.2.7（后缀未核实）** |
| 8 | **InsightFace 不通时，先走完整测试预案；全死时 B2/B3/PuLID 记为“环境失败，未测”，不缩减测试范围、不冒充测过** | **v5 改写：** 先走完整测试预案 D-0（装 2.1 诊断，30 分钟）→ D-1（换模型包 antelopev2/buffalo_l，20 分钟）→ D-2（源码构建 0.7.3，40 分钟）→ D-3（权重直跑层研究性预案，30 分钟，**未验证**），总上限 120 分钟，全部试完还不通才进 D-4（停下来，报用户三选一），B2/B3 不许一开始就标记“未测”；**诚实写法：MediaPipe/YuNet 不能替代 InsightFace（只给检测框，不给 512 维 embedding；无公开项目跑通过）；B2/B3/PuLID 在 InsightFace 全死时记为“环境失败，未测”，不记 0 分、不冒充测过；审稿人 §4 3.1 的字面要求（“替代依赖确保不依赖 InsightFace 仍可完整运行”）技术上做不到，v5 不假装做到，改写诚实的替代处理；B0（Plus Face，不依赖 InsightFace，来源：iimagined 指南原话）+ B1 的 Plus 部分 + A-control 在 D-4 里照测** |
| 9 | 1216×832 交付 + R1/R2 同尺寸路线合理 | 用户 14:13 CST 锁死；1536×1024 与 2 倍放大已作废；R1/R2 谁的画质真更好未核实，实测回答 |
| 10 | **验收线（Muse 目测 6 维、中位数、盲比、二元决策）可执行** | **v5 改写：** Q4 §4–§5 + v5 §7.2 全表：打分表、锚点、盲比纪律、打分人校准、串模计数 + 一票否决，全部写死并贴在大纲里；**每维的中位数和“过关张数”都按 10 张算**；机器分数永不作关口的理由是 ArcFace 动漫脸退化实测（AIFR 论文 arXiv:2611.15764，原始 TAR 66.1%）与 CLIP 相关性 0.20 / DINOv2 0.34（CHARIS 论文 arXiv:2511.08087），来源链接贴在大纲里；**终线 80/90 是用户授权的目标值，阶段 1 先实测天花板，实测后按二元决策表走（≥80 提请用户确认为终线；<80 换栈或停，不降线），70 分底线与 75–79 / 70–74 档位已全部删除** |
| 11 | 显存卸载兜底只在 OOM 时开，能把图跑通 | Q3 §5.5 + v4 §4 补写：触发规则写死（只在 OOM 或显存峰值 ≥15 GB 时开）；梯子 0→3 级（1 级 VAE 卸载、2 级 `--lowvram`、3 级 `--lowvram` + `--novram`），过一级就停；各级省多少、慢多少未实测、云端实测后填表，不编数字；卸载后黑图/画质下降的兜底预案写死（降一级重测、还黑就降分辨率测流程、系统内存不够就停下来报用户） |
| 12 | “18+”一行底线走得通，无硬拦 | 限制备忘：三底模、全部插件、本地 ComfyUI 在成年穿衣图上无硬拦；**Vast“obscene”条款的应对预案写死（见 §10-28）：条款原文已读到（2026-09-01 版第 21 条），但条款内无定义，也未找到 Vast.ai 因动漫穿衣图封号/删 Pod 的公开案例；穿衣成人图按通常含义不属于 obscene，风险低；如遇主机商提示，先把已生成的图和工作流下载备份，然后换一家 GPU 主机或等新电脑到货后本地跑；输出不对外发布** |
| 13 | **未达 80 就换栈或停，不降线（v5 核心主张，审稿人重点判这一条）** | **v5 新增主张，审稿人重点判这一条：** 用户 2026-12-02 15:21 CST 拍板，原话“未达 80 就换栈或停，不降线”，写在 §0；用户是在听完依据核查结论（`comfyui-task-01-face80-evidence.md`：没有任何一条公开、可复现的依据能证明“动漫厚涂 + 双人同框 + FaceID/InstantID/PuLID + SDXL/Illustrious”完整场景下脸能稳定到 ≥80%）之后才拍板的；团队没有偷换目标——原始需求里的 80 是用户定的，改成目标值也是用户定的，定成“未达就换栈或停、不降线”也是用户定的；**审稿人要判的是“这句授权本身合不合理、可不可执行”，不是判团队的立场；如果审稿人认为这句授权本身不可接受，他应该判“用户这句授权不可接受”并写明理由，而不是判“团队偷换目标”；70 分底线与 75–79 / 70–74 档位已全部删除，授权里不存在降线选项** |
| 14 | **只有阶段 2 的 LoRA + FaceID 叠加栈宣称有到 80 的路径，阶段 1 的零样本路线不再宣称** | **v4 主张，原样保留（v4 重审已通过）：** 依据只有一条——Apatero 叠加栈 95%（https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency ，LoRA 83–85% + FaceID v2 88–90% → 叠加 95%，每种条件 20 张图、人眼 0–3 量表换算）；**缺口写死：场景是写真单人，不是动漫双人；95% 靠的是叠加栈，不是 FaceID 单独；评分是人眼 0–3 量表换算，不是 ArcFace 余弦。** Apatero 动漫三层栈 80–90%（https://apatero.com/blog/anime-character-consistency-complete-guide-2025 ）只能当方向性引用（无测量方法、无样本量、前提是 LoRA、无双人数字），不能当达标证明；aiofm 80–90%、InstantID 0.78、AIFR 90.2% 明确不许当证明（理由见 §1.1）；动漫双人部分仍无依据——阶段 2 的结果本身就是验证，训完重测，测不到就按 §5.1.6 停下来报用户 |

---

## 13. 来源

- Gate 1 首审报告：`comfyui-task-01-gate1-review.md`（三个反对意见、10 条关键主张核查、重启 5 个问题）
- Gate 1 重审报告 v2：`comfyui-task-01-gate1-review-v2.md`（2026-12-02 14:42 CST KILL，12 条主张通过 3、存疑 7、不成立 2；三条最强反对 + 主张 8 不成立 + 重做要求 4 条）
- Gate 1 重审报告 v3：`comfyui-task-01-gate1-review-v3.md`（2026-12-02 15:09 CST KILL，13 条主张通过 2、存疑 5、不成立 6；三条最强反对 + 重做要求 13 条）
- Gate 1 重审报告 v4：`comfyui-task-01-gate1-review-v4.md`（2026-12-02 15:20 CST KILL，14 条主张通过 4（4、9、12、14）、存疑 5（1、2、3、7、11）、不成立 5（5、6、8、10、13）；三条最强反对 + 重做要求 §4；本文件就是按这份报告改的）
- v5 核实备忘：`comfyui-task-01-v5-verification.md`（2026-12-02：§1 InsightFace 替代路径核实——MediaPipe/YuNet 不能替代 B2/B3/PuLID；§2 本地云端对齐——A 不可行、B 推荐；§3 节点 N1–N11 commit 哈希锁定；§5 Muse 直接决定三点；§6 未核实清单）
- 脸 ≥80% 依据核查：`comfyui-task-01-face80-evidence.md`（2026-12-02：找不到同类型场景稳定到 80 的公开可复现依据；Apatero 叠加栈 95% 与动漫三层栈 80–90% 的缺口；aiofm 80–90%、InstantID 0.78、AIFR 90.2% 不许当证明；用户 15:11 CST 拍板“80 是目标值，先测再定线”；用户 15:21 CST 拍板“未达 80 就换栈或停，不降线”）
- Q1 备忘：`comfyui-task-01-issue1-lora-vs-ipadapter.md`（混合 C 两阶段、B1/B2/B3、阶段 2 LoRA 设置、A-control）
- Q2 备忘：`comfyui-task-01-issue2-dual-person.md`（混合 C 三步 D1/D2/D3、男锁死女可换、双人通过关口）
- Q3 备忘：`comfyui-task-01-issue3-cloud-env.md`（Vast 模板 Python 3.12、InsightFace 2.1、显存卸载梯子）
- Q4 备忘：`comfyui-task-01-issue4-acceptance-line.md`（三线三档、6 维打分表、R1/R2、第三人模糊兜底、尺寸锁死）
- Q5 备忘：`comfyui-task-01-issue5-base-model.md`（Animagine 主、Pony 对照、WAI 备用、主底模铁律）
- Pony 平行方案：`comfyui-task-01-pony-parallel.md`（Pony 第二套完整方案，单人 P1/P2/P3 + 双人 P-D1/P-D2/P-D3 + R1/R2）
- WAI/NoobAI 平行方案：`comfyui-task-01-wai-noobai-parallel.md`（WAI 先测、NoobAI 备用、V-pred 1.0 不用、NoobAI 许可禁商业化且衍生 LoRA 必须开源——用户已明确本任务不作商业用，该限制不构成障碍）
- 限制备忘：`comfyui-task-01-restrictions-adult.md`（18+ 一行、Civitai.com 下载门、Vast “obscene”未核实、InsightFace 非商业许可）
- 旧最终方案（已 KILL，只作清单对照）：`comfyui-task-01-final-plan.md`（v1）、`comfyui-task-01-final-plan-v2.md`（v2）、`comfyui-task-01-final-plan-v3.md`（v3）、`comfyui-task-01-final-plan-v4.md`（v4）
- 深度调研：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md`
- 秋叶官方：秋葉aaaki Bilibili 空间 https://space.bilibili.com/12566101（UID 12566101）；夸克分享 https://pan.quark.cn/s/64b808baa960（实查 2026-12-02，35 个文件 66.5G；页面本身无版本说明，v0.30.2 / Python 3.13.11 / Torch 2.13.0+cu130 只来自用户发来的更新文字；**“v3.2.7”后缀未核实，v5 只写 v3.2**）
- **秋叶 v3.2 版本三元组（Python 3.13.11 / Torch 2.13.0+cu130 / ComfyUI v0.30.2）：** https://developer.aliyun.com/article/1765587 （阿里云开发者社区文章原文：“秋叶aaaki ComfyUI 2026年8月整合包v3.2正式发布！全面升级Python 3.13.11、PyTorch 2.13.0+cu130及ComfyUI v0.30.2”）
- **漫剧双 IP-Adapter（IPAdapterRegional + 遮罩）：** https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html
- **Apatero 双人锁身份（区域提示 / 蒙版二遍 / 先构图后锁脸；“ControlNet definitively establishes where each figure appears”）：** https://www.apatero.com/blog/multi-character-scenes-two-locked-identities
- **Latent Couple / Latent Couple Pose（区域条件 LoRA + OpenPose ControlNet）：** https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807
- **Apatero LoRA + IPAdapter 叠加栈 95%（阶段 2 唯一依据）：** https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency
- **Apatero 动漫角色一致性指南（三层栈 80–90%，方向性引用）：** https://apatero.com/blog/anime-character-consistency-complete-guide-2025
- **bootstrap 桥（先生成、再拿生成图当训练集）：** locallyuncensored《Character LoRA Training》https://locallyuncensored.com/blog/character-lora-training-local.html ；深度调研报告 §3.5
- **IPAdapter Plus Face 不用 InsightFace：** https://iimagined.ai/blog/comfyui-consistent-character-workflow （原话：“For a face, the Plus Face model on a cropped face works without InsightFace”）；PuLID / InstantID 需要 InsightFace antelopev2：https://iimagined.ai/blog/consistent-character-without-lora ；https://iimagined.ai/blog/face-lora-vs-instantid
- **Vast 模板 Python 3.12 / Torch 2.10.0+cu130（典型 tag `vastai/comfy:v0.27.0-cuda-13.2-py312`）：** https://github.com/hakim3i/comfysprites/blob/HEAD/.cursor/skills/host-vast-comfy/SKILL.md ；Vast 官方 ComfyUI 模板说明：https://github.com/vast-ai/base-image/blob/HEAD/derivatives/pytorch/derivatives/comfyui/README.template.md ；**Vast 模板 Dockerfile（`vastai/pytorch:2.10.0-cu128-cuda-12.9-mini-py312-2026-11-20`，用 `uv venv -p 3.12` 另建第二个 venv——B 方案“另建 py313 venv”的直接先例）：** Vast 官方 base-image 仓库 Dockerfile
- **ComfyUI 官方系统要求（Python 3.12–3.14 推荐、3.13 very well supported、3.12 为回退版、Torch 2.7 最低、cu130+）：** https://docs.comfy.org/installation/system_requirements
- **InsightFace PyPI（0.7.3 只有源码包，Linux py313 无公开预编译轮子；2.1 Python 3.10+、普通安装不用 C++ 编译器、不要同时装 onnxruntime 和 onnxruntime-gpu）：** https://pypi.org/project/insightface/
- **Gourieff Discussion #90（py313 下 ReActor 回落 CPU 前例）与 #163（insightface 2.1 相关）：** https://github.com/Gourieff/comfyui-reactor-node/discussions/90
- **AuraFace-v1（`glintr100.onnx`，ResNet100 ArcFace，512 维，仍走 `insightface.app.FaceAnalysis(name="auraface")`）：** AuraFace 项目仓库与模型页（见 v5 核实备忘 §1.2）
- **MediaPipe BlazeFace（检测框 + 6 点，不给 embedding）与 YuNet（检测框 + 5 点，不给 embedding）：** MediaPipe / OpenCV 官方文档（见 v5 核实备忘 §1.1）
- **ComfyUI 原生 BiRefNet（核心自 2026-05 已内置）：** https://github.com/Comfy-Org/BiRefNet ；lldacing 备用版：https://github.com/lldacing/ComfyUI_BiRefNet_ll
- **ArcFace 在动漫/妆容图上退化实测（原始 TAR 66.1% → 恢复后 90.3%，“Pretrained FR may fail on makeup and anime portraits”）：** https://arxiv.org/html/2611.15764v2
- **CHARIS 分层特征打分（人类-卡通相关性 0.50 vs CLIP 0.20 / DINOv2 0.34，人类之间 0.83；全局嵌入丢细粒度身份）：** https://arxiv.org/pdf/2511.08087
- **CLIP 对多主体身份崩塌不敏感（脸换错、长成克隆，CLIP 照样高分）：** https://arxiv.org/html/2603.26078
- **ComfyUI 官方启动参数（Dynamic VRAM + 异步卸载默认开启；VRAM 模式互斥；`--lowvram` 在动态显存开着时无效；参数表里没有 `--cpu-offload`）：** https://github.com/Comfy-Org/docs/blob/main/development/comfyui-server/startup-flags.mdx
