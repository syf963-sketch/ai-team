# 脸 ≥80% 依据核查：同类型场景可复现证据搜索结果

- 任务：ComfyUI 任务 01，Gate 1 第三次重审 v3 KILL 后的下一步 (i)
- 审稿人要求（gate1-review-v3.md §4 第 1 条）：恢复“终验人脸相似度 ≥80、画风 ≥90”为不可协商硬约束，并提供**同类型厚涂动漫双人 ID 还原场景**下，所选 ID 技术栈可稳定达到 80 分阈值的**可复现公开依据**（论文、开源工作流、第三方实测报告等），找不到就换有依据的技术栈。
- 核查日期：2026-12-02
- 核查标准（按审稿人标准执行，不放水）：
  1. 场景必须同类型：动漫/二次元画风（最好是厚涂）、**双人同框**、IPAdapter-Plus / FaceID / InstantID / PuLID 这类身份锁、SDXL 或 Illustrious 底模。
  2. 数字必须是脸部相似度 ≥80（或等价的人眼打分 ≥80），且**稳定**达到，不是单张最好成绩。
  3. 必须可复现：有具体方法、样本量、评分方法、原帖/论文链接。
  4. **照片脸的数字不能冒充动漫脸**（审稿人已明确指出 ArcFace 照片口径不能直接套用；AIFR 论文也实测了这一点，见 §3）。

## 结论先行：找不到足够依据

**找了一圈，没有找到任何一条公开、可复现的依据，能证明在“动漫画风 + 双人同框 + IPAdapter-Plus / FaceID / InstantID / PuLID + SDXL/Illustrious”这个完整场景下，脸部相似度能稳定达到 ≥80%。**

最接近的依据也只满足其中一部分条件，每一条都有明确的缺口（见 §1–§3）。按任务指令，本文件如实写“找不到”，不把近似数字硬说成证明。

**下一步就是 (ii)：把这个结果报给用户拍板。** 用户才能定：终验 80 到底是“不可协商的硬约束”（那就按审稿人要求走——找不到依据就换栈/换任务方向），还是“目标值、实测后可由用户重定”。**本文件不代替用户拍板。**

但核查也不是空手而归：有一条**部分成立**的依据（§1 第 1 条）值得写进 v4 的备选路线——**LoRA + FaceID 叠加栈**在单人场景下有 95% 的人眼评分实测，且动漫三层栈有 80–90% 的说法。也就是说，如果用户坚持硬 80，唯一有数字撑腰的路线是**阶段 2 的 LoRA + FaceID 叠加**，而不是阶段 1 的零样本 FaceID/InstantID/PuLID 单独上。双人同框部分仍然没有任何数字依据。

---

## 1. 查到的最接近的依据（部分成立，不能直接套用）

### 1.1 Apatero《LoRA + IPAdapter Stack：95% 一致性配方》——最接近，但不是动漫双人

- 出处：https://apatero.ai/blog/lora-ipadapter-stack-95-percent-consistency （2026-06-02，16 分钟长文，已全文核实）
- 数字：**LoRA 单独 83–85%，IPAdapter FaceID v2 单独 88–90%，两者叠加 95%**。测量方法写明了：每种条件各 20 张图、同一批提示词、三种取景（半身/全身/肖像混合），0–3 分人眼量表（3=毫无疑问同一人，2=眯眼看是同一人，1=相关但不是同一人，0=完全不同人），平均分 ×33.3 换算成百分比；约 12 个人物上测过。叠加配方：LoRA 0.65–0.75 先加载，FaceID v2 0.80–0.95，FaceID 伴生 LoRA 0.65。
- 为什么**不能直接套到本任务**：
  1. **场景不是动漫双人。** 上下文是 AI 网红/写真人设（photoreal persona），不是动漫厚涂，不是双人同框。作者在另一篇动漫指南里才谈动漫（见 1.2）。
  2. **95% 靠的是叠加栈，不是 FaceID 单独。** FaceID 单独 88–90% 这个数字本身是作者自测、未公开原图和逐张分数，不可独立复现。
  3. **评分是人眼 0–3 量表换算，不是 ArcFace / FaceNet 余弦。** 与本任务“脸 ≥80 分”的 6 维人眼打分在量纲上接近，但不是同一个量表，不能直接等同。
- 能用在哪：**支持 v4 的阶段 2 路线**——即“先用阶段 1 最好的 15–20 张图训角色 LoRA，再叠加 FaceID”这条线，有公开实测说能到 95%。但它**不支持阶段 1**（零样本 FaceID/InstantID/PuLID 单独）能稳定到 80，更不支持双人。

### 1.2 Apatero《动漫角色一致性完整指南》——动漫场景 80–90%，但无测量方法、无双人

- 出处：https://apatero.com/blog/anime-character-consistency-complete-guide-2025 （已全文核实）
- 数字：**“训练好的 LoRA（身份）+ 加权提示词（特征）+ IPAdapter/ControlNet（构图）三层叠加，跨生成 80–90% 一致性。”**
- 为什么**不能直接套用**：
  1. **80–90% 没有测量方法、没有样本量、没有逐张数据**，只是一句总述，不可复现。
  2. **80–90% 的前提是 LoRA**（15–30 张图训练），且作者明说 **Animagine XL“更灵活，也就更容易偏离角色，只靠提示词更难”**，Pony 反而更容易保持一致。也就是说，动漫场景下 80–90% 是**有 LoRA 的三层栈**的数字，不是 FaceID 单独的。
  3. **没有双人同框的数字**，双人只在另一篇指南里谈方法（见 §3 第 3 条），没有分数。
- 能用在哪：支持“动漫 + Animagine/Pony + LoRA 三层栈能到 80–90%”这个**方向性**说法；不支持“零样本身份锁单人/双人能稳定到 80”。

### 1.3 Reelune《三种方法实测》——离本任务最近的动漫实测，但只有定性结论，没有 ≥80 的数字

- 出处：https://reelune.com/en/lp/ai-character-consistency （已全文核实）
- 方法（写得很清楚，可复现）：SDXL 系插画底模，832×1216，Euler，CFG 4.5，30 步，只变 seed，每条件 20 张；IP-Adapter（通用版，不是 FaceID）0.5/0.7/0.9 各 8 张；0.7 是甜点；固定参考图后换 8 个场景/服装，**8 个场景都认得出是同一个人**；人眼判断，未用相似度分数。
- 为什么**不能当 ≥80 的证明**：
  1. **没有数字。** 作者明说“判断靠人眼，相似度分数回答不了这个问题”，所以没有任何 ≥80 的分数可以引用。
  2. **单人，不是双人。**
  3. **用的是通用 IP-Adapter（CLIP 图像嵌入），不是 FaceID/InstantID/PuLID。** 而且同一页明确写了关键反证（见 §3 第 1 条）：**人脸检测类方法在插画上跑不起来**。
- 能用在哪：证明“动漫 + SDXL + IP-Adapter 通用版 0.7 + 固定参考图，单人换场景能认得出是同一人”是有人实测过的；**不能证明 FaceID/InstantID/PuLID 在动漫脸上能到 80**，反而对后者提出了质疑。

### 1.4 aiofm《FaceID 教程》——“80–90% 的时候认得出”，但场景是写真人设、无测量

- 出处：https://aiofm.info/en/guides/faceid-tutorial （已全文核实）
- 原话：“FaceID at 0.8 produces recognisably-similar faces 80-90% of the time. Identity hold is 'person looks like they could be the reference' not 'person IS the reference'.”
- 为什么**不能用**：
  1. 上下文是 **AI persona / 真人照片转 AI 渲染**，不是动漫脸；教程通篇讲参考照片、光照、角度，没有一句谈动漫/二次元。
  2. “80–90% 的时候”没有样本量、没有评分方法，是经验性说法。
  3. 作者自己限定了含义：只是“看起来可能是那个人”，不是“就是那个人”；且明确说“生产级要训 LoRA，FaceID 只是垫脚石”。
- 能用在哪：只能说明 FaceID 在写真人设上有 80–90% 的经验口碑；**按审稿人标准，照片口径不能套动漫**，此条不计入。

### 1.5 aiofm《PuLID vs InstantID vs FaceID 2026 对决》——InstantID 0.78 是照片论文数，不到 0.80

- 出处：https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid （搜索结果已核实）
- 数字（作者注明来自 InstantID 论文的 ArcFace 余弦基准）：FaceID Plus V2 ~0.62，PuLID v1.1 (SDXL) ~0.69，PuLID-Flux ~0.72，**InstantID ~0.78**（最高，但锁姿势）。
- 为什么**不能用**：
  1. **全部是照片基准**（InstantID 论文用 FFHQ 等真人脸数据集），不是动漫。
  2. **最高分 0.78 仍低于 0.80**，且是平均余弦，不是“稳定 ≥80”的通过率。
  3. 同站另一篇深测（Flux，50 张/方法）给的是 PuLID 88、IP-Adapter 81、InstantID 75、LoRA 96（0–100 人眼/相似度），但作者自己注明**数字是示意性的（illustrative）**，且是 Flux 写真人设，不是 SDXL 动漫双人。

---

## 2. 查到的反证：说明“动漫脸 ≥80”为什么难证

这些来源不是“没找到”，而是**正面说明了缺口在哪**，审稿人下一轮很可能也会引用它们，所以 v4 必须正面回应，不能假装没看见。

### 2.1 AIFR 论文：ArcFace 在动漫肖像上只有 66.1%，加恢复模块才到 90.2%

- 出处：Dai 等，arXiv:2611.15764《AIFR: Adaptive Identity Feature Recovery for Diffusion-Based Makeup and Anime Portraits》，2026-11-11，https://arxiv.org/abs/2611.15764
- 数字：原始 ArcFace 在妆容 + 动漫肖像上的平均 TAR（FAR=1e-4）只有 **66.1%**；加了 AIFR 恢复模块（1.22M 可训参数，插在冻结 FR 主干的中间层）后到 **90.2%**（摘要）/ 90.3%（正文平均）；动漫单项 TAR 在 FAR=1e-4 时达 92.39%。
- 为什么这是反证而不是证明：
  1. **测的是人脸识别，不是生成。** AIFR 是“把已生成的动漫脸认出来”，不是“用 FaceID/InstantID 生成一张脸能到 80”。
  2. **90.2% 靠的是一个不在我们技术栈里的新模块。** AIFR 不是 ComfyUI 节点、不是 IPAdapter/FaceID/InstantID/PuLID 的一部分，要用它得另外接研究代码、训恢复模块，本任务没有这个安排。
  3. 它恰恰**坐实了审稿人的前提**：用照片训出来的 ArcFace 直接量动漫脸就是会掉到 66.1%，所以任何把照片 ArcFace 余弦 0.78/0.85 直接说成“动漫脸 78/85 分”的引用都是错的。

### 2.2 Reelune：人脸检测类方法在插画上“跑不起来”

- 出处：同 §1.3，原文：“For photoreal work, injecting facial embeddings via face detection is powerful. **It does not work on illustration. The underlying detector only finds photographic faces; on anime art it finds nothing.**”
- 影响：FaceID、InstantID、PuLID **全部依赖 InsightFace 人脸检测**（antelopev2 / buffalo_l）来提取 embedding。如果检测器在动漫脸上找不到脸，这些路线在第一步就跑不起来——这是 v3 阶段 1 必须先实测 InsightFace 能不能认出图 2/图 3 的脸的直接原因，也是审稿人要求“InsightFace 不通时不得缩减测试范围”的背景。本任务的图 2/图 3 是厚涂动漫脸，检测器能不能认出来**至今未实测**，没有任何公开依据能替我们保证。

### 2.3 thecgaigroup《IPAdapter FaceID vs LoRA》：IPAdapter 65–75%，LoRA 98%

- 出处：https://blog.thecgaigroup.com/ipadapter-faceid-vs-lora-for-character-consistency
- 数字：IPAdapter FaceID **65–75%** 脸一致性（作者注明来自 VIDEO-013 研究和 r/comfyui 社区经验），LoRA **98%**。
- 场景是音乐视频写真人物，不是动漫；数字来源是社区经验而非受控实验。但它与 §1.4 的“80–90%”直接冲突，说明**FaceID 单独的数字在公开来源里本身就不一致**，65–75% 和 80–90% 都有人写，没有哪一个是公认的、可复现的基准。

### 2.4 CHARIS 论文：CLIP/DINO 在人类–卡通评价里与人判断的相关性只有 0.20/0.34

- 出处：arXiv:2511.08087《Beyond the Pixels》（CHARIS），https://arxiv.org/pdf/2511.08087
- 数字：人类–卡通评价里，CHARIS 与人类判断的相关性 0.50（人类之间是 0.83），CLIP 只有 **0.20**、DINOv2 只有 **0.34**。
- 影响：机器分数（CLIP/DINO/ArcFace）在动漫场景下**不能当成人眼 80 分的等价物**。这也是为什么本任务的验收主线必须是 Muse 人眼 6 维打分，机器数只能作辅助——但反过来，人眼打分也没有任何公开的“动漫双人 ≥80”基准可以引用。

---

## 3. 逐项核查：审稿人要的四个条件，每一条缺在哪

| 审稿人要的条件 | 查到的最接近的 | 缺口 |
|---|---|---|
| 动漫/二次元画风，最好是厚涂 | Apatero 动漫指南（1.2）、Reelune 插画实测（1.3） | 1.2 的 80–90% 无测量方法；1.3 无数字分数 |
| **双人同框** | 无任何带数字的来源 | Apatero《双人场景》指南（https://www.apatero.com/blog/multi-character-scenes-two-locked-identities）只讲方法（区域提示词/蒙版二遍），**一个数字都没有**；其余双人指南（litmemo、Medium、SpicyLab）同样只有方法、没有分数 |
| IPAdapter-Plus / FaceID / InstantID / PuLID 身份锁 | aiofm FaceID 80–90%（1.4）、InstantID 论文 0.78（1.5） | 全部是**照片**场景；动漫场景下 FaceID/InstantID/PuLID 的数字**一条都没有**；Reelune 明确说检测类方法在插画上跑不起来 |
| SDXL 或 Illustrious 底模 | Reelune SDXL 插画（1.3）、Apatero Animagine/Pony（1.2） | 1.3 用的是通用 IP-Adapter 不是 FaceID；1.2 的数字以 LoRA 为前提；**Animagine + FaceID/InstantID 的动漫双人数字为零**；Illustrious + FaceID 的动漫数字同样为零 |
| 稳定 ≥80（不是单张最好） | Apatero 叠加栈 95%（1.1） | 写真人设、单人、LoRA+FaceID 叠加、人眼 0–3 量表；**不是动漫、不是双人、不是零样本** |

**查过的来源清单**（除上表外，还扫过但未采用）：InstantID 论文 arXiv:2401.07519（照片，FaceNet 0.76）；IP-Adapter 论文 arXiv:2308.06721（照片，FaceID ArcFace 0.78）；Arc2Face（照片，ID 相似度分布图）；2ds.cn《AI 漫剧表情库》（自称 ComfyUI+IP-Adapter FaceID+ControlNet OpenPose 下 12 个表情面部 CLIP 相似度 0.92、身份一致性 92%——**未采用**：CLIP 相似度不是脸身份分，且数字无出处、无样本量、无原图，来源是营销/SEO 站，可信度不足）；ComfyUI_IPAdapter_plus README（无数字）；Hugging Face Diffusers IP-Adapter 文档（无数字）。

---

## 4. v4 要怎么写 80（如果用户选硬 80）

以下只是**条件式建议**，是否执行由用户在 (ii) 里拍板，本文件不替用户选：

1. **恢复硬约束，删除降线选项。** v4 删除 v3 的“暂定 80、待实测校准”和 75–79 / 70–74 三档协商表，写回“终验脸 ≥80、画风 ≥90，不可协商；阶段 1 天花板 <80 则直接触发技术栈更换/方案重做，二元判定”。
2. **把 80 的依据诚实地写成“部分支撑 + 待实测”，不要伪造已证明。** v4 大纲里可以引用的、经得起审稿人查的只有两条：
   - Apatero 叠加栈 95%（1.1）：支撑**阶段 2（LoRA + FaceID 叠加）**有希望到 80，支撑不了阶段 1 零样本。
   - Apatero 动漫三层栈 80–90%（1.2）：支撑**动漫 + LoRA 三层栈**的方向，数字本身无测量方法，只能当方向性引用，不能当达标证明。
   其余数字（aiofm 80–90%、InstantID 0.78、AIFR 90.2%）**不要写进 v4 大纲当证明**，审稿人一查场景就会打回；AIFR 只能用来解释“为什么照片数字不能套动漫”，不能用来证明生成能到 80。
3. **阶段 1 的定位要改写。** 阶段 1 不再是“证明能到 80 的关口”，而是“测量本任务真实天花板的实验”：先测 InsightFace 能不能认出图 2/图 3 的动漫脸（Reelune 反证在先，测不通是大概率事件之一），再测 Plus/FaceID/InstantID/PuLID 各自的天花板；**只有阶段 2 的 LoRA + FaceID 叠加栈才是宣称能到 80 的路线**，且 v4 必须写明：这个宣称的依据是 Apatero 的单人写真 95%，动漫双人部分仍无依据，阶段 2 的结果本身就是验证。
4. **双人部分不要再声称已有依据。** 双人 D1/D2 的依据目前只有方法论指南（Apatero 双人指南、Latent Couple 等），没有任何 ≥80 的数字。v4 大纲里双人只能写“方法有公开指南支撑，分数待阶段 1/阶段 2 实测”，不能写“能稳定到 80”。
5. **同时修审稿人指出的两个技术点（与 80 无关，但下一轮还会判）：** OpenPose `end` 改为 1.0，并补“加载正式 ID/风格权重后的站位预校验”；Vast 模板写明“模板 + Manager 现装节点清单 + 安装脚本”，不要再写“原样跑通”。

## 5. 下一步 (ii)：报给用户拍板的事

- 本文件结论：**(i) 找不到足够依据**，支撑不了“动漫双人 + 零样本身份锁稳定 ≥80”这个主张。
- 请用户二选一（团队不代定）：
  - **A. 硬 80 不变：** 按 §4 写 v4，阶段 1 改成测量实验，只有阶段 2 的 LoRA + FaceID 叠加栈宣称能到 80（依据是 Apatero 单人 95%，动漫双人仍待验证）；如果阶段 2 也测不到 80，就换栈/换任务方向。
  - **B. 80 改为目标值：** 终验 80 是目标、实测后可由用户重定，把“用户已明确授权降线”这个事实本身写进 v4，让审稿人判这个授权，而不是判团队的立场。
- 今天只做文字，不租卡、不下载、不执行。v4 不在本文件里写，等用户选了 A 还是 B 再写。
