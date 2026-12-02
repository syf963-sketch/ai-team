# ComfyUI 任务 01 — Gate 1 重启问题 2 决策备忘：双人同框怎么锁住两个人

> **⚠️ 新定 2026-12-02 14:02 CST（用户原话，记死，全备忘最高优先级）：3 幅图分工不同——图 1 = 风格，定死；图 2 女 + 图 3 男 = 锁人物。但男女地位不同：男角色（图 3，黑白长发、白袍黑肩甲）99% 几乎不变，永久锁死，是长期资产；女角色（图 2，白发、琵琶、蓝白裙）可能会换，不同场景、不同时期换一个女角色，是可替换插槽。所以双人方案必须分开处理：男的锁死、女的可换；不要把女角色烤进一个换不掉的永久 LoRA / 固定工作流里；男锁单独测，女换单独测。**

- 日期：2026-12-02（温哥华 2026-12-01 晚），修订 2026-12-02 14:02 CST（加入男锁死、女可换）
- 问题：图2女（白发、琵琶、蓝白裙）和图3男（黑白长发、白袍黑肩甲）同框一张图，脸不换边、头发/服装不串模，画风对标图1。原方案被 Gate 1 KILL 的双人做法：IPAdapterRegional + 静态左右遮罩，每人 Plus 0.6–0.7；无 Regional 时串联降到 0.5–0.6，批量筛 seed。Gate 1 反对 2 说：文生图站位/动作随机，静态遮罩匹配不了实际轮廓，必然 ID 串模。
- 结论先说：**选 C）混合、分三步，先定构图、再锁脸，不是一次采样赌两张脸。主路线是“区域分道 + 先构图后锁脸”，静态遮罩只在姿势已锁死的前提下用；单人定格再补画是备用；PuLID Flux II 双分支只作对照，不作主路线。——修订后加一条：三步里男分支一律锁死，女分支一律可换。**
- 本备忘只定问题 2，不定单图 LoRA（问题 1，已批）、云端 Python/Torch（问题 3）、验收量化（问题 4）、Animagine vs Pony（问题 5）。
- 前提已定（问题 1，2026-12-02 13:53 CST 用户批准）：混合 C，先 B 后 A。阶段 1 IPAdapter-Plus 0.75 + FaceID Plus V2 0.7，同时加测 InstantID 和 PuLID SDXL，先单人后双人；阶段 2 才用阶段 1 生成的 15–20 张图训角色 LoRA。**本备忘的双人测试，前提是问题 1 阶段 1 单人先通过；单人不过，双人免谈。**
- 硬件：RTX 5070 Ti 16G / 64G，秋叶 v3.2，ComfyUI v0.30.2，Python 3.13.11。只做文字讨论，不下载、不租卡、不执行。

## 0. verdict（裁决）

**C）混合三步，先定构图、再锁脸——男锁死、女可换：**

- **分工铁律（2026-12-02 14:02 CST 新定）：男分支 = 锁死资产，女分支 = 可换插槽。** 男（图 3）在一张工作流里只用一套固定身份条件：同一张参考图、同一触发词/提示词写法、同一权重，阶段 2 如训 LoRA 也只训男，且只训一次、长期复用。女（图 2）在一张工作流里只占一个可替换插槽：换人时只换女参考图 / 女提示词 / 女 LoRA 文件，**不动男分支、不动底模、不动风格分支（图 1）**。任何把女角色写死进底模、写死进男 LoRA、或和男身份绑在同一个 LoRA / 同一个 IPAdapter 权重里的做法，一律不许。
- **第 1 步（明天云端先跑）：D1 区域分道，但姿势先锁死。** 用 IPAdapterRegional + 左右遮罩（漫剧路线），姿势定死为图 4 那种并排站立（女左、男右），不跑随机站位。男分支 Plus 0.6–0.7、FaceID 0.6–0.7，固定不变；女分支 Plus 0.6–0.7、FaceID 0.6–0.7，但只记为“当前女（图 2）的插槽值”，换女时这组值随新女参考图重测，不许照搬。
- **第 2 步（D1 不过、或脸换边时，同一天接着跑）：D2 先构图、后锁脸。** 先只用区域提示词（不带脸 ID）生成一张双人构图，挑构图、站位、服装最对的一张冻结；再按生成图上两个人脸的实际位置画脸部蒙版，逐人做蒙版局部重绘/ FaceDetailer 锁脸：**男脸只用男的 FaceID/InstantID（后期只用男 LoRA），女脸只用当前女的 FaceID/InstantID，另一人全程被蒙版挡住。**去噪 0.4–0.5（见 §4）。换女时只重做女脸那一遍，男脸那一遍不动。
- **第 3 步（D1、D2 都不过，且确认是并排不重叠的姿势时）：D3 单人定格、再补画另一人。** **定格的是男，不是女：** 把问题 1 阶段 1 最好的**男**单人图原像素固定在右半幅（男右、与图 4 一致），左半幅只留空地，用当前女的分支做 `SetLatentNoiseMask` 局部重绘（去噪 1.0，右半幅在蒙版外、不重画）。只适用于不重叠的并排姿势，重叠/拥抱/背人姿势不能用这条。换女时男那半幅原封不动，只重画左半幅。
- **对照组（只跑一次，不作主路线）：D4 PuLID Flux II 双分支。** 左右两个 `Load Image`（左 = 提示词第一个人，右 = 第二个人），两个 `Apply PuLID Flux` 各 0.6–0.8，FluxGuidance 2.5–3.5。先测显存，OOM 就停，不要硬跑。
- **探索位（有时间才测，不进主路线）：D5 Unblend 自动分人。** 见 §6，SDXL/Illustrious 可用，但本任务未实测，且它锁的是文字身份、不是参考图脸，必须另测。
- **否决：只用静态遮罩赌随机站位。** 原方案的错不在“用遮罩”，而在“姿势随机、遮罩却先画死”。任何一版方案都不许在姿势未锁死的情况下直接上静态遮罩出终图。**否决 2：把女角色烤进永久资产。** 女 LoRA / 女固定权重不许进永久资产，见 §5 末尾对问题 1 的联动。

## 1. 正方：各条路线最强的 3 个论点

### A）IPAdapterRegional + 静态左右遮罩（原方案，修补版）

1. **是 SDXL 上唯一有漫剧实测的双人路线。** 漫剧工作流原文：“多人角色场景（双 IP-Adapter）：两张参考图，每张对应一个角色。关键：用 `IPAdapterRegional` 节点 + 遮罩控制角色区域。”一人一条分支、各控一边，是秋叶包/漫剧里唯一写明的 SDXL 双人做法，不用新装节点、不用换底模。来源：深度调研报告 §3.4；漫剧工作流 https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html
2. **快、便宜、失败成本低。** 一次采样出双人，不用两次生成、不用合成、不用重绘，16G 卡上就是主路线同一套节点。权重可调（Plus 各 0.6–0.7），没有 Regional 节点时退路也写好了：两条 Plus 串联降到 0.5–0.6，批量筛 seed。
3. **并排站立时确实能分开。** 两个角色各占一半画面、身体不重叠时，左右遮罩和左右提示词是一致的，身份信号互不进对方区域。Apatero 的总结也一样：“区域提示是让两个角色不混的最快办法，把画布分成区域，通常左半右半，每区给自己的提示词和自己的身份条件。”来源：https://www.apatero.com/blog/multi-character-scenes-two-locked-identities

### B）先单人出图、再合成/拼图（分开生成再合）

1. **从原理上消灭串模。** 串模的原因是“两个角色的 LoRA/适配器骑在同一个 latent 空间里一次扩散”，分开生成就不存在这个问题。lilting 的实测原话：“The cause of the mixing is ‘two characters’ LoRAs riding the same latent space in one diffusion pass,’ so it disappears if you split the generation.”来源：https://lilting.ch/en/articles/anima-two-oc-lora-one-image-qwen-edit
2. **已固定的那个人一个像素都不动。** lilting 的决定性做法：把 Kana 的干净单人图原像素贴在左半幅，只重绘右半幅空地，`SetLatentNoiseMask` + KSampler（去噪 1.0，左半幅在蒙版外）。结果：侧马尾不移位、无颜色串模，检查结论是两人都在、左边无位移。来源：同上。
3. **单人图可以复用问题 1 的成果。** 问题 1 阶段 1 本来就要先单人、每人出 4 张，挑最好的单人图当合成底，不用为双人另起一套生成。单人不过、双人免谈的关口，在这里直接变成合成的原材料。

### C）ControlNet 姿势锁定 + 区域提示 / 区域 LoRA

1. **姿势先定，遮罩才有地方落。** ControlNet OpenPose 0.7–0.9 能明确规定两个人各出现在哪里，配合提示词里的左右位置，角色 placement 就不再靠运气。Apatero/Z-Image 教程的原话：“ControlNet definitively establishes where each figure appears. Combined with prompt positioning, you get reliable character placement.”来源：https://apatero.com/blog/z-image-two-character-loras-tutorial-2025
2. **有现成的多主体工作流可抄。** Civitai 的 Latent Couple / Latent Couple Pose 就是为多主体做的：区域条件 LoRA + OpenPose ControlNet，一次采样完成，Pose 版“在更复杂的场景里能生成更精确的图像”，且作者说“提供预先做好的姿势图，Pose 版永远更优”。来源：https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807
3. **和区域提示是同一套逻辑、可以叠加。** 区域提示（每区自己的提示词）+ ControlNet（每区的位置）+ 每区自己的 IPAdapter，三者都是“分道”，不冲突。Apatero：“很多创作者两者都用，区域管布局，蒙版管最后的身份锁定。”

### D）PuLID Flux II 双分支（左右加载顺序 = 提示词顺序）

1. **唯一有明确双人工作流的 PuLID 路线。** RunComfy 的 PuLID Flux II 工作流就是为双人设计的：左边 `Load Image` 放第一个人，右边放第二个人，两个 `Apply PuLID Flux`，权重各 0.6–0.8 起步，FluxGuidance 2.5–3.5，提示词顺序与加载顺序一致。来源：https://www.runcomfy.com/comfyui-workflows/pulid-flux-ii-in-comfyui-consistent-character-ai-generation
2. **解决了“模型污染”。** PuLID Flux II 用对比对齐，号称最小化对原 Flux 模型的干扰，双人支持是它相对原版 PuLID Flux 的卖点。来源：同上；ComfyUI-Expert research-log https://github.com/mckruz/comfyui-expert/blob/HEAD/references/research-log.md
3. **注意力遮罩可以再加一道锁。** `attn_mask` 能把每个身份限制在某个区域，`start_at`/`end_at` 能控制身份在扩散的哪一段起作用（身份强：0.0–0.8；风格强：0.2–1.0）。来源：RunComfy 同上 §3.2–3.3。

### E）蒙版局部重绘兜底（脸换错只重绘脸部蒙版）

1. **重叠/接触姿势下最可靠。** Apatero 的默认做法：“不要想一次就把两张脸都搞对。先把构图搞对，再逐个锁脸。”每张脸只用自己的参考、自己的蒙版，另一张脸全程被挡住，“两个身份没有任何机会混在一起”。区域提示在拥抱、重叠、一前一后时边界会露馅，蒙版重绘不会。来源：https://www.apatero.com/blog/multi-character-scenes-two-locked-identities
2. **去噪中等就能贴合原姿势。** 去噪推太高，新脸会无视第一步的头角度；保持中等，去噪 0.4–0.5（最终方案 §4.3 同值），锁定的脸能干净地贴到已有姿势上。来源：同上；最终方案 §4.3。
3. **修的是脸，不是整图。** 脸换错、发色串到对面、配饰跑错脸时，只重绘脸部蒙版，不整图重抽，不丢已经对的构图、服装、光线。最终方案 §4.3、§4.6 同一规则。

## 2. 唱反调：攻击每条路线

### 攻击 A（静态遮罩）——Gate 1 反对 2 这一半是对的

- **姿势随机时，遮罩一定错位。** Gate 1 的原话没有错：文生图从头生成，人物站位、动作完全随机，静态左右遮罩无法匹配生成过程中人物的实际轮廓，必然出现 ID 串模、特征漏出。原方案没有规定测试姿势，就是默认了“随机站位也能被静态遮罩接住”，这个默认是错的。**修补办法只能是先锁姿势（第 1 步），不能是“多筛几个 seed 碰运气”。**
- **本任务两个人太像，串模更难发现、也更难修。** 两个人都是长发、一个全白、一个黑底白 streak，头发颜色一串就直接换脸。lilting 的实测：双 LoRA 同框时“发色结构能分开，但发色会串”，Kei 的亮金被 Kana 的棕色拖成暗淡浅棕。来源：lilting 同上。**白发 vs 黑白发不是高对比，遮罩漏一点，头发就先串。**
- **节点本身未核实。** `IPAdapterRegional` 在秋叶 v3.2 包里有没有、是哪个版本，没有实测。没有它时退路是串联降权 0.5–0.6 + 批量筛 seed，深度调研报告自己也写了：那时“接受一定换脸，再按 seed 筛”。这不是锁定，是抽奖。

### 攻击 B（分开生成再合）

- **编辑模型会重画两个人，设计保不住。** lilting 用 Qwen-Image-Edit 合并时：布局、姿势能出来，但 Kana 的侧马尾位置和结都变了，改成辫子，加强指令也没用；换 Flux Kontext 后头发保住了，但身体比例从约 7 头身被拉到 5–6 头身偏 Q 版。原话：“It redraws both characters, same as QIE, so it’s not the original pixels.”来源：lilting 同上。**本任务没有 Qwen-Image-Edit / Flux Kontext 在 MUST 清单里，加这两个模型等于另开一条线，显存、风格、下载都要重算。**
- **只能做并排不重叠。** lilting 的结论：“This works only because the two don’t overlap. Poses where the bodies overlap front-to-back (piggyback, embrace) can’t be made by inpainting empty space.”图 4 是并排面对面，勉强可用；用户第一张新图如果要互动姿势，这条直接作废。
- **接缝、光线、比例要另修。** 两张单人图的光、透视、地面、阴影各不相同，拼在一起要再做一次整体协调，否则一眼看出是拼贴。本备忘不把“拼起来”当成终图，只当成 D1/D2 失败时的备用。

### 攻击 C（ControlNet 姿势锁定）

- **姿势参考本身就是个未定项。** 用户第一张新图的场景/动作/表情还没给，姿势图从哪来？从图 2/图 3 生成姿势是禁止的（最终方案 §4.3），从图 4 提取骨架要先有图 4 的 DWPose/OpenPose 提取，且“两个重叠身体在骨架提取阶段分不开”（lilting）。**没有姿势图，ControlNet 就是空转。**
- **重叠姿势下骨架提取会失败。** lilting 试过双人背人：骨架提取分不开两个人，ControlNet-LLLite 的单人姿势能成，双人重叠要另做管线。来源：lilting 同上 §Overlapping interaction poses。
- **多一个 ControlNet 就多一份显存和兼容风险。** SDXL ControlNet Union 约 2.5G，加上两条 IPAdapter + FaceID，16G 卡峰值未核实（Gate 1 claim 6 存疑）。姿势强度 0.7–0.9 时还可能把人锁死、表情僵掉。

### 攻击 D（PuLID Flux II 双分支）

- **显存很可能超 16G。** ComfyUI-Expert 的表：PuLID Flux II 多角色 24–40GB；研究日志说 Mickmumpitz 的 Flux 一致角色工作流“需要 A100-40GB，约 7.5 分钟一张”。深度调研报告也写了：PuLID-Flux 显存说法冲突（12G vs 18G），按“可能 OOM”处理。**16G 卡上 D 不是主路线，只能先测显存。**
- **画风不对路。** Flux 是写实/通用底模，图 1 是厚涂动漫中式奇幻，Flux 要配动漫 LoRA 才像，但“没有验证过的中式奇幻 Flux 动漫 LoRA”。来源：深度调研报告 §3.4、§5。**双人锁住了、画风丢了，等于没过。**
- **左右顺序错一点就全错。** RunComfy 的提示：左右 `Load Image` 顺序必须等于提示词里第一个/第二个人，错了就换边。加上 FluxGuidance、start/end，调参面比 SDXL 大。

### 攻击 E（蒙版重绘兜底）

- **它只能修脸，修不了身体串模。** 如果第一步构图里两个人的头发、服装、琵琶、肩甲已经串了，只重绘脸救不回来。Apatero 自己也说：先构图、后锁脸的前提是“构图、站位、服装已经对了”。
- **脸部蒙版本身要先画准。** 蒙版来自实际生成图的脸框（FaceDetailer bbox / SAM），动漫脸检测未核实（问题 1 §9-2），框画大了会把对面那张脸也带进来，框画小了脸锁不全。重叠时两张脸的蒙版还会打架，Apatero 的处理是“把蒙版缩到脸核心，别框整个头”。
- **去噪是双刃剑。** 去噪太低，新脸贴不上、等于没修；太高，新脸无视原头角度、表情和光线，变成贴上去的另一张脸。0.4–0.5 是起点，不是保证值。

### 攻击 F（Unblend 自动分人，探索位）

- **它锁的是文字身份，不是参考图脸。** Unblend 的 Dynamic Sampler 从 cross-attention 图重建每人遮罩，Sequential Refine 每人只用自己的 `[CHARn]` 提示词重画，没有 IPAdapter/FaceID 参考图入口。**本任务的脸要靠图 2/图 3 的参考图锁，Unblend 单独用锁不住这两张具体的脸。**
- **新、未实测、要另装。** 需要 SAM 分割节点（不属于 ComfyUI 核心，需另装）、`char_points` 头锚点、`[CHARn]` 每段 35–45 token 且两人等长，否则会跨 CLIP 77-token 边界、拿不到遮罩。来源：https://comfy.icu/extension/LatentDesireAI__ComfyUI-Unblend
- **白发双人是它的 hard case，但那是文字提示词的 hard case。** 它的演示是宁光 × 申鹤（两个白发角色），和本任务像，但那是“文字身份分得开”，不是“参考图脸分得开”。不能直接把它的 before/after 当成本任务的证据。

## 3. 为什么是混合 C，而不是单选一条

- Gate 1 反对 2 只打中了 A 的一半：**静态遮罩 + 随机姿势 = 必串**，这是对的；但“静态遮罩 = 完全失效”是错的——姿势锁死为并排站立时，遮罩和提示词左右一致，A 就是漫剧实测过的路线。**所以修补不是扔掉遮罩，是先锁姿势，再用遮罩。**
- Apatero 的结论和本备忘一致：“区域提示或蒙版二选一就能走大部分路；区域管布局、蒙版管最后的身份锁定；两者都用最稳。”先构图、后锁脸的顺序，正好把 A 的快和 E 的稳接起来：A 负责一次出双人构图，E 负责逐张脸纠错。
- B 的教训是：**不要把“分开生成”当成第一步。** 分开生成能保单人，但合成那一步会重画两个人、改比例、改发型，本任务的脸和发型恰恰是最不能改的。所以 B 只当 D1/D2 失败、且姿势确认不重叠时的备用，不当主路线。
- D 的教训是：**不要把 Flux 当成 SDXL 的替代。** D 的双人工作流是真的、写得最清楚的，但它要 24–40GB 级的卡和 Flux 动漫 LoRA，本任务是 16G 卡 + Animagine 厚涂风，D 只能当对照，证明“SDXL 这条路是不是真的不行”，不能当主路线。

## 4. 先测什么（双人测试，云端第一天，在问题 1 阶段 1 单人通过之后）

**前提：** 问题 1 阶段 1 单人已通过（每人至少 2/4 张脸 ≥70%、画风 ≥85%，换姿势脸不崩）。单人不过，双人免谈，不要开双人测试。

**测试姿势（先锁死，不随机）：** 图 4 宫殿大厅并排站立，女左、男右，面对面/并排，身体不重叠。用户第一张新图的场景/动作/表情还没给，在用户给之前，测试一律用这个姿势。

**对照铁律：** 同提示词（最终方案 §5，场景用图 4 那句）、同 seed、同底模 Animagine XL 4.0 Opt、Euler a、25–28 步、CFG 5、1216×832、batch 1。各路线各出 4 张，放在一起盲比，不要分开几天比。

| 组 | 路线 | 具体设置 |
|---|---|---|
| D1（主路线） | IPAdapterRegional + 左右遮罩，姿势锁死 | Plus 各 0.6–0.7，FaceID 各 0.6–0.7（只在认出脸时用）；风格分支图 1 单独 0.5，style transfer；基底提示词只写共享场景（宫殿、暖光、青金），每区提示词只写那个人（脸/发/服装/琵琶/肩甲），两区中间小重叠；左右顺序 = 提示词顺序 = 遮罩顺序。**男分支锁死**：男参考图、男提示词、男权重固定，换女时原样不动；**女分支是插槽**：当前女 = 图 2，换女只换女参考图 + 女提示词，权重按新女重测 |
| D1-S（换女测试，D1 通过后同一天跑） | 同 D1，只换女 | 男分支、底模、风格分支、seed、姿势全部不动，只换女参考图 + 女提示词，出 4 张。**目前没有第二张女图**：先用图 2 女的不同姿势/服装当代理，测“换人流程通不通”（换图、换提示词、男分支不动、男脸不掉），不把代理结果当成“新女角色已锁定”。真正换女时，用户需另给一张新女参考图，再按同一流程重测 4 张 |
| D2（同一天接着跑） | 先构图、后锁脸 | 第 1 遍：只用区域提示词（不带脸 ID）出双人构图，挑构图最对的一张冻结；第 2 遍：按实际脸位置画脸部蒙版（FaceDetailer bbox 或 SAM，缩到脸核心），逐人蒙版重绘：**男脸只用男的 FaceID/InstantID（后期只用男 LoRA），女脸只用当前女的 FaceID/InstantID**，去噪 0.4–0.5，另一人全程被蒙版挡住；最后 FaceDetailer 一遍。换女时只重做女脸那一遍，男脸那一遍不动 |
| D2-S（换女测试，D2 通过后同一天跑） | 同 D2，只换女 | 构图和男脸重绘结果不动，只换女参考图，重做女脸蒙版重绘，出 4 张。代理规则同 D1-S：无第二张女图时先用图 2 女的不同姿势/服装当代理，测流程，不冒充新女角色已定 |
| D3（备用，仅并排不重叠） | 单人定格、再补画另一人 | **定格男、补画女**：用问题 1 最好的**男**单人图原像素放右半幅，左半幅空地只用当前女的分支 `SetLatentNoiseMask` 重绘（去噪 1.0，右半幅在蒙版外）；负向加 `2girls, multiple girls, crowd, duplicate`，左半幅只留一个身体的宽度，防女翻倍。换女时男那半幅原封不动，只重画左半幅 |
| D4（对照，只跑一次） | PuLID Flux II 双分支 | 先测显存：Flux FP8 + 两个 Apply PuLID Flux，OOM 就停；能跑再出 4 张：左 = 提示词第一个人，右 = 第二个人，各 0.6–0.8，FluxGuidance 2.5–3.5，Euler 20 步，CFG 1.0，1024 级 |
| D5（探索，有时间才测） | Unblend 自动分人 | 只测 4 张：`[CHAR1]` 女、`[CHAR2]` 男各 35–45 token、等长，`char_points` 0.3,0.45；0.7,0.45；不把 Unblend 的结果当成参考图脸的证据，只看它“文字身份分不分得开” |

**控制变量：** D1/D2/D3 用同一批单人底图和同一套 IPAdapter/FaceID 权重起步；D4/D5 不参与 D1–D3 的胜负，只作对照/探索。

## 5. 怎么量，才算证明（双人通过关口）

- **打分（Muse 目测 + 用户终验收，6 维，每维 0–100，取中位数不是平均值）：** (1) 脸 A：脸型/五官/眼色/发线 vs 图 2；(2) 脸 B：同上 vs 图 3；(3) 头发/服装：发色/发长/发髻/白 streak、蓝白裙/琵琶、白袍/黑肩甲/金流苏/黑腰带，有没有串到对面；(4) 画风 vs 图 1：厚涂、暖光、青金宫殿、细节密度；(5) 串模率：4 张里有几张脸换边、头发串色、配饰跑错脸、出现第 3 个人/多余人；(6) 姿势自由度：换一个并排姿势提示词后，两张脸还保不保。
- **双人通过关口（进下一阶段的条件，全部都要）：** (a) 4 张里至少 3 张**零串模**（脸没换边、头发没串色、配饰没跑错脸、无多余人）；(b) 每人脸在至少 2/4 张里 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风 ≥85%（双人这关先按 85%，不是终验收的 90%，见问题 4 待定）；(d) 换一个并排姿势后，串模率不升到 2/4 以上；**(e) 换女关口（新增，2026-12-02 14:02 CST）：D1-S / D2-S 换女测试后，男角色脸仍 ≥70% 且零串模，否则不算过。** 换女后男脸掉了或串了，说明女分支动到了男分支，工作流要改成男分支彻底隔离，不能靠“男权重再调高一点”糊过去。
- **对问题 1 的联动（只写这一条，不重定问题 1 全部结论）：** 问题 1 阶段 2 的 LoRA，**只训男角色，是长期资产**，训一次、长期复用；女角色如训 LoRA，**只按场景训、按场景换，不进永久资产**，换女时只换 LoRA 文件，男 LoRA、底模、工作流结构不动。问题 1 阶段 1 的单人测试也要分开记分：男单人通过是永久资产的入场券，女单人通过只代表“当前女（图 2）”这一版，不代表以后所有女角色都通过。
- **达不到怎么办：** D1 不过 → 同一天跑 D2；D2 不过 → 跑 D3（仅并排）；D1+D2+D3 都不过 → 停下来，向用户汇报，不要进问题 1 阶段 2 的 LoRA 训练（LoRA 只会把双人串模的错误固化下来），也不要开 D4 当主路线。D4 显存 OOM 或画风不像图 1，就记为“Flux 对照失败”，不追加下载、不换底模。**换女测试不过（男脸掉或串模）→ 停下来汇报，不要进男 LoRA 训练，也不要把女角色临时烤进男分支里凑合。**
- **记录：** 每张保留图记日志：路线（D1–D5）、底模、seed、Plus/FaceID/InstantID/PuLID 权重、遮罩来源（预画/实际脸框/SAM）、去噪、FaceDetailer 参数、串模张数；工作流 JSON 随 PNG 元数据一起备份。

## 6. 仍未核实（不要当成已定）

1. Gate 1 审稿人的“静态遮罩必然串模”是**有条件的真话，不是无条件的真话**：姿势随机时成立，姿势锁死为并排时不成立。本备忘采纳前半句、驳回后半句，依据是漫剧、Apatero、lilting 的实测，不是审稿人的断言。
2. `IPAdapterRegional` 在秋叶 v3.2 包里有没有、是哪个版本**未核实**，云端第一天先在 Manager 里核对，没有就走 D2/D3，不要现装现猜。
3. PuLID Flux II 在 5070 Ti 16G 上的显存**未核实**：12G vs 18G 说法冲突，ComfyUI-Expert 的表写 24–40GB，RunComfy 的金标准工作流要 A100-40GB。D4 先测显存，OOM 即停。
4. FaceDetailer bbox / SAM 在厚涂动漫脸上能不能准确定出两张脸的框**未核实**，D2 的蒙版来源要以实际框为准，框不准就不要硬重绘。
5. Unblend 在 Animagine 上能不能跑、能不能和 IPAdapter 参考图一起用**未核实**，D5 只作探索，不进主路线、不承诺分数。
6. **第二张女图不存在，未核实、不要编造。** 截至修订时，用户只给了图 2 一张女参考图，没有给第二张女图。D1-S / D2-S 的换女测试先用图 2 女的不同姿势/服装当代理，只测换人流程，不证明新女角色已锁定。真正换女时，需用户另给一张新女参考图，再按同一流程重测 4 张、重过 (e) 关口。
6. 本备忘不涉及云端 Python/Torch 对齐（问题 3）、验收量化（问题 4）、Animagine vs Pony（问题 5）：D1–D5 的底模一律按 Animagine XL 4.0 Opt，1216×832，见问题 5 待定。

## 7. 给用户的对比（一句话版，团队内部讨论用，正式给用户时只给这张表）

| 路线 | 优点 | 缺点 | 耗时（云端第一天，相对） | 能达到什么效果 |
|---|---|---|---|---|
| D1 区域分道（主路线） | 最快、漫剧实测、一次出双人 | 姿势随机就串模；两人发色太像，串了难发现 | 最短，4 张一轮 | 并排站立时，两张脸分得开；重叠姿势不行。**男分支锁死、女分支可换，换女加测 D1-S** |
| D2 先构图后锁脸 | 重叠也稳，每张脸单独锁，零混入 | 只能修脸，身体串了救不回；蒙版要画准 | 中等，多一遍重绘 | 构图对了，脸能逐个贴准；是 D1 的兜底。**换女只重做女脸，男脸不动，加测 D2-S** |
| D3 单人定格再补画 | 已固定的那个人一个像素不动，零串模 | 只能并排不重叠；接缝/光线要另修 | 中等，单人图复用 | 并排时最稳的一条，但姿势受限。**定格的是男、补画的是女，换女只重画左半幅** |
| D4 PuLID Flux II（对照） | 双人工作流写得最清楚，无模型污染 | 显存可能超 16G；画风不对路，要 Flux 动漫 LoRA | 先测显存，OOM 即停 | 只能证明 Flux 行不行，不能当主路线 |
| D5 Unblend（探索） | 不用手画遮罩，白发双人是它的 hard case | 锁文字身份、不锁参考图脸；新、未实测 | 有时间才测 | 只看文字身份分不分得开，不承诺脸分 |

## 8. 来源

- 深度调研报告：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md` §3.4（IPAdapterRegional + 左右遮罩、PuLID Flux II 双分支）、§5（换脸修法）
- Gate 1 首审报告：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-gate1-review.md`（反对 2、claim 6；其中“必然串模”是有条件的，已在 §6-1 标注）
- 最终方案：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-final-plan.md` §4.3（双人 Plus 0.6–0.7、串联 0.5–0.6、批量筛 seed）、§4.6（蒙版局部重绘）
- 问题 1 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue1-lora-vs-ipadapter.md`（先单人后双人、阶段 1 关口）
- 漫剧双 IP-Adapter（IPAdapterRegional + 遮罩）：https://manju.tuanpiao.work/tutorial/J-comfyui/ComfyUI漫剧工作流.html
- Apatero 双人锁身份（区域提示 / 蒙版二遍 / 先构图后锁脸）：https://www.apatero.com/blog/multi-character-scenes-two-locked-identities
- lilting 双 LoRA 同框实测（结构能分、发色会串；分开生成消灭串模；定格一人、补画另一人；重叠姿势要 ControlNet）：https://lilting.ch/en/articles/anima-two-oc-lora-one-image-qwen-edit
- PuLID Flux II 双人（左右顺序 = 提示词顺序，0.6–0.8，FluxGuidance 2.5–3.5）：https://www.runcomfy.com/comfyui-workflows/pulid-flux-ii-in-comfyui-consistent-character-ai-generation
- PuLID Flux II 显存 24–40GB、A100-40GB 约 7.5 分钟/张：https://github.com/mckruz/comfyui-expert/blob/HEAD/references/research-log.md
- ControlNet + 区域提示 / Latent Couple Pose：https://civitai.com/models/21100/comfyui-multi-subject-workflows?modelVersionId=539807 ；https://apatero.com/blog/z-image-two-character-loras-tutorial-2025
- Unblend 自动分人（SDXL/Illustrious，SAM 另装，char_points，[CHARn] 35–45 token）：https://comfy.icu/extension/LatentDesireAI__ComfyUI-Unblend
- IPAdapter attn_mask（每张参考图只影响指定区域）：https://artificialguy.com/blog/ipadapter-controlnet-regional-prompting-comfyui/
