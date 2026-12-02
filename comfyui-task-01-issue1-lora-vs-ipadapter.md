# ComfyUI 任务 01 — Gate 1 重启问题 1 决策备忘：单图 LoRA vs IPAdapter+FaceID

- 日期：2026-12-02（温哥华 2026-12-01 晚）
- 问题：每人只有 1 张可用参考图（图2女：白发、琵琶，棋盘格/破损背景；图3男：黑白长发、白袍，黑底），要达到脸 80% + 画风 90%（对标图1），选哪条路？
- 结论先说：**选 C）混合、分两阶段。第一阶段先用 B，第二阶段才训 LoRA。直接用 A（单图直训 LoRA）做第一步是否决；只用 B 到底也不承诺能到 80%。**
- 本备忘只定问题 1，不定双人遮罩（问题 2）、云端 Python/Torch（问题 3）、验收量化（问题 4）、Animagine vs Pony（问题 5）。
- 硬件：RTX 5070 Ti 16G / 64G，秋叶 v3.2，ComfyUI v0.30.2，Python 3.13.11。只做文字讨论，不下载、不租卡、不执行。

## 0.  verdict（裁决）

**C）混合两阶段，先 B 后 A，中间设一个通过/不通过的关口：**

- **阶段 1（明天云端先跑）：B 路线，但升级一档。** IPAdapter-Plus 作人物/服装主力 + FaceID Plus V2 作脸加强，**同时加测 InstantID**（SDXL 上它是比 FaceID 更紧的脸锁，见下）。先单人、后双人；先验证每个人单独能不能活，活不了就不要合体。
- **阶段 2（只有阶段 1 单人通过才开）：用阶段 1 生成的图做数据集，再训角色 LoRA。** 每人从阶段 1 的出图里挑 15–20 张最像、最干净、姿势/表情/背景各不相同的图，抠干净背景、按规则写标注，再用 Kohya 训 SDXL 角色 LoRA。LoRA 权重 0.6–0.8 起步，与阶段 1 同提示词、同 seed 对照。
- **否决：A 直接做第一步。** 只拿图2、图3各 1 张原图直接训 LoRA，不作为主路线。只允许把它当一个小对照实验跑一次（见 §4），用来实证它到底行不行，而不是靠断言定。
- **不承诺：B 单独到脸 80%。** B 是目前最快、最稳的起步，但没有任何已核实的证据说它对这对厚涂动漫脸一定能到 80%。Gate 1 审稿人说的“IPAdapter+FaceID 天花板仅 60%–70%”**没有来源，本备忘不引用它当事实**；同样，也没有证据说 B 一定能到 80%。所以阶段 1 的任务是“测出真实天花板”，不是“假装已达标”。

## 1. 正方：A（单图 LoRA）最强的 3 个论点

1. **LoRA 是唯一把身份写进权重里的办法。** 一旦训好，触发词一叫，脸、发色、发线、五官比例就跟着走，不用每张图都靠参考图去“拽”。IPAdapter 每张图都要重新拽一次，换个姿势就可能漂。创作者共识：LoRA 是“需要绝对一致、要出很多张图”时的首选；零样本适配器（InstantID/PuLID）是“一次性的、图少时”的快办法。来源：ComfyUI-Expert《LoRA Training Guide for Character Consistency》——“Train a LoRA when: Need absolute consistency across many images；Use zero-shot when: Quick one-off generation, Limited reference images (1-5)”（https://github.com/mckruz/comfyui-expert/blob/HEAD/references/lora-training.md）。
2. **正则/去背景/裁剪在理论上能剥离无关属性。** 先用 BiRefNet 把棋盘格/黑底抠掉、换成纯色中性底，再把 1 张图裁成全身、3/4、上半身、脸、刘海特写等 7–9 张裁剪图，标注时只写姿势/服装/背景/表情，不写发色、眼色、脸型（这些让模型自己学进触发词），再加 60 张通用女孩/男人正则图（class images），就能在一定程度上防止 LoRA 把背景和姿势也学进去。这是 Civitai 单图 LoRA 作者的实操：先升到 2K 再裁、清掉升采样杂色、可选去背景、裁出多视角、触发词放第一位、身份特征不写进标注、正则图 60 张、重复 5–10、10 个 epoch、rank 16、权重 0.6–0.8 测。来源：Civitai《Single Image LoRa Part 2》（https://civitai.com/articles/1058/single-image-lora-part-2）。
3. **DreamBooth 的先验保持（prior preservation）就是为少图设计的。** DreamBooth 原论文用 3–5 张图就能做个性化，靠的就是类先验损失：主体图用稀有触发词、类图用普通类提示词，保住模型对“女人/男人”这个大类的理解不被单个主体带偏。来源：DreamBooth 教程（https://www.next.gr/ai/generative-ai/dreambooth-fine-tuning-pipeline）及正则图指南（https://artificialguy.com/blog/lora-regularization-images-guide/）。

## 2. 正方：B（IPAdapter-Plus + FaceID）最强的 3 个论点

1. **零训练、1 张图就能开工，而且是创作者实测过的漫剧路线。** 漫剧（AI 漫画剧）工作流就是 IPAdapter 0.65–0.85（首选 0.75）+ ControlNet OpenPose/LineArt + 图生图去噪 0.3–0.5，秋叶包里最接近的内置模板也是文生图 + InstantID 人脸一致性。先文生图、再加 IPAdapter 分支，是秋叶包里唯一有据可依的起步。来源：深度调研报告 §3.3、§3.4（`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md`）。
2. **分工明确：Plus 管头发/服装/全身，FaceID 只管脸。** IPAdapter-Plus 编码的是整幅图的 CLIP 特征，能带头发、服装、配色；FaceID Plus V2 在 Plus 之上再加 InsightFace 的 ArcFace 脸嵌入，专门锁脸。两者叠加是创作者常用的生产组合：脸分支 0.7 + 风格/Plus 分支 0.4，合计权重控制在约 1.3 以内。来源：同上 §3.3；aiofm《PuLID vs InstantID vs IP-Adapter FaceID》（https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid）。
3. **失败时有退路，不会一把梭哈。** FaceID 认不出动漫脸（InsightFace 是写实脸训出来的，红眼睛、长发、发髻可能认不出），退路是只用 IPAdapter-Plus，不算整个任务失败；权重太低脸漂了，加 0.05 或加 FaceID，不用一次跳到 1.0；脸换错了只做蒙版局部重绘，不整图重抽。来源：深度调研报告 §3.3、§5。

## 3. 唱反调：攻击 A（单图直训）

- **图的数量差了一个数量级。** 创作者共识是角色 LoRA 要 **15–30 张各不相同的图**（10 张是勉强能认的下限，20 张是甜点，20–30 张是 SDXL 默认），10 张以下“模型根本学不会泛化”。来源：loradataset《How Many Images Do You Need to Train a LoRA?》（https://loradataset.com/blog/how-many-images-to-train-a-lora，15–30 张，20 张甜点）；locallyuncensored《Character LoRA Training》（https://locallyuncensored.com/blog/character-lora-training-local.html，15–30 张）；PixAI 指南（http://blog.pixai.art/en/stable-diffusion-lora-guide/，15–30 张）。**1 张就是 1 张，裁成 9 张还是同一张脸、同一个角度、同一个表情。** 裁剪能教细节（刘海、配饰），教不了新角度、新表情、新光线。
- **正则图不能无中生有。** 正则图（60 张通用女孩/男人）的作用是防止“语言漂移”——别让触发词把“女人”这个大类都吸走；它**不能**教模型图2女的侧脸长什么样、图3男笑起来长什么样。Gate 1 审稿人说的“配合背景/姿势正则可剥离无关属性”是把正则的作用夸大了，本备忘不采信这句当事实。来源：正则图指南（同上，TL;DR：50 张以上或训整个风格时才用，单主体 LoRA 很多人直接跳过）。
- **单图 LoRA 作者本人都承认：只适合补图，不适合纯文生图。** Civitai 那篇的原话：“The LoRA created by this method doesn't seem to be good for a pure txt2img workflow and is more suitable for supplementing an img2img or inpainting based one.” 而且他列的未解决毛病正好是本任务的命门：眼位过拟合、发线左右不对称、原图风格渗漏（style bleeding）、换自定义服装困难、侧脸时总想露出双眼。他的结论是“关键似乎是欠训（undertrain），别让它过拟合太快”，用 0.6–0.8 的低权重去测。来源：Civitai 同上，§Prompt Testing、§Overfitting Problems、§Conclusion。
- **翻车信号在本任务里几乎一定会出现。** 训练集里只有 1 个姿势、1 个表情、1 个背景（还是棋盘格/黑底这种强信号），按 Kohya 指南的过拟合清单，对上的就有三条：不管提示词怎么变都是同一个姿势/表情；训练图的背景元素跑出来；不听服装/场景提示词。来源：ComfyUI-Expert 指南 §Step 4（过拟合信号）。

**攻击 A 的结论：A 直训不是“被冤枉的好办法”，而是“证据最弱的第一步”。它唯一的价值是当对照实验，证明它不行（或意外地行），而不是当主路线。**

## 4. 唱反调：攻击 B（IPAdapter+FaceID）

- **Plus 会拖风格，FaceID 只管脸、不管风格。** IPAdapter-Plus 编码整图，会把图2/图3原图的画风、光线、质感一起带进来；FaceID 只强化面部 ID，没有风格迁移能力。Gate 1 审稿人这句是对的（claim 3），只是他给不出“天花板 60%–70%”的数字来源。**所以 B 的脸可能像，但画风可能不像图1；或者画风像了，脸又漂了。** 这正是要扫风格 0.4/0.5/0.6 × 人物 0.65/0.75/0.85 的原因——配比没有通用最优值，只能实测。
- **FaceID 的脸检测是单点故障。** InsightFace AntelopeV2 是写实脸训的，厚涂动漫脸（红眼睛、长发遮脸、发髻、严肃表情）可能认不出、或关键点标错。认不出，FaceID 分支就等于没开，只剩 Plus。**本任务必须把“认不出”当成正常分支写进测试表，而不是当成失败。**
- **SDXL 上 FaceID 不是最紧的脸锁。** aiofm 的 SDXL 横向对比（注意：这是照片人脸的 ArcFace 相似度，不是动漫脸，也不是本任务的实测）：InstantID 88%，IPAdapter FaceID Plus V2 79%，PuLID SDXL 73%。同一份指南的结论是：SDXL 优先 InstantID，FaceID 是 InstantID 不好使时的备选；Pony/Illustrious 上 InstantID 有时迁移不好，才用 FaceID。来源：aiofm《PuLID vs InstantID vs IP-Adapter FaceID》（同上）及《PuLID vs IP-Adapter》（https://aiofm.info/en/guides/pulid-vs-ip-adapter）。**所以原方案“B = Plus + FaceID”漏了 InstantID 这一档，明天测试必须把 InstantID 加进来同场比，否则就是拿第二名当主力。**
- **B 的数字也不能当事实。** 上面 88%/79%/73% 是 aiofm 自己的测试口径，不是公开基准，更不是动漫脸的数字。本备忘引用它们只说明“SDXL 上 InstantID 通常比 FaceID 紧”，不说明“本任务脸能到 79% 或 88%”。**脸 80% 到底能不能到，只能云端同提示词、同 seed 实测。**

**攻击 B 的结论：B 是最稳的起步，但不是已证明的终点。它的天花板未知，必须实测；而且主力脸锁应加测 InstantID，不能只测 FaceID。**

## 5. 为什么是混合 C，而不是 A 或 B 二选一

- A 的长处（身份写进权重、换姿势不漂）正是 B 的短处（每张图都要拽、换姿势易漂）；B 的长处（1 张图就能开工、失败有退路）正是 A 的短处（要 15–30 张才训得动、1 张必过拟合）。
- 两者之间有一条创作者已经走过的桥：**先用零样本方法生成，再拿生成图当训练集（bootstrap / loopback）。** locallyuncensored 的原话：“for an original character that only exists as generations, you can bootstrap the dataset from your own renders: generate with a fixed description and seed variations, keep the 20 most consistent results”。深度调研报告 §3.5 也是同一句：“Only consider LoRA later, as a scaling step: first generate 20+ varied, cleaned images of each character with the IPAdapter workflow, curate them, then train with Kohya/OneTrainer”。Civitai 单图作者也说以后“scale up the dataset by img2img and ControlNet reference”，以及用 loopback 迭代。
- 这条桥同时回答了 Gate 1 的反对 1：不是“封禁 LoRA 是错的”或“LoRA 一定不行”二选一，而是“**先证明 B 能生出 20 张像的图，再用这 20 张训 LoRA；生不出来，就不要训**”。如果 B 单人连 70% 都到不了，训出来的 LoRA 只会把 B 的错误固化下来，那时就该停下来、向用户汇报、或请用户补参考图，而不是硬训。

## 6. 先测什么（阶段 1，云端第一天）

只测单人，先 A 后 B（A=图2女，B=图3男），每人 4 张同提示词、同 seed、同底模 Animagine XL 4.0 Opt、Euler a、25–28 步、CFG 5、1024×1024 安全默认（双人再用 1216×832，见问题 5 待定）。

| 组 | 路线 | 具体设置 |
|---|---|---|
| B1（原方案） | IPAdapter-Plus + FaceID | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；FaceID Plus V2 0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；风格分支图1单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内 |
| B2（加测，最紧脸锁） | IPAdapter-Plus + InstantID | Plus 同 B1；InstantID adapter 0.8，ControlNet 0.5；只用于特写/正脸，姿势锁死是已知代价，换姿势时降权或不用 |
| B3（加测，风格最干净） | IPAdapter-Plus + PuLID SDXL | Plus 同 B1；PuLID v1.1，method fidelity，weight 0.8，start 0.0，end 1.0；优点是明确训成“只传身份、不拖风格”，缺点是 SDXL 上成熟度低于 InstantID/FaceID |
| A-control（对照，只跑一次） | 单图直训 LoRA | 见 §7，只为实证 Gate 1 的争点，不作主路线 |

预处理（B1/B2/B3 共用，先做）：图2/图3 用 BiRefNet_toonout 抠图，存 PNG 带透明，绝不用 JPG；产出 A_face/B_face（紧裁正方形，脸居中）、A_full/B_full（全身抠图）；棋盘格残留在发丝/薄纱/琵琶上时，用蒙版把人物合成到纯色中性灰底上再进 IPAdapter，不要靠加权重盖过去；FaceID/PuLID 只用紧裁脸图，背景在那不重要。

**阶段 1 通过关口（进阶段 2 的条件，二者都要）：** 单人 4 张里至少 2 张脸目测 ≥70%（见 §8 打分法）、画风 ≥85%，且换一个姿势/表情提示词后脸不崩（不是只会摆原图那一个姿势）。达不到，就停在阶段 1 修权重/换脸锁，不要进阶段 2。

## 7. 阶段 2 怎么训 LoRA（只有阶段 1 通过才开）

**数据集（bootstrap，每人）：**
- 来源：阶段 1 最好的那条路线（B1/B2/B3 里胜出的那条），同底模、同风格分支，换 20–30 个不同的提示词（姿势、表情、角度、光线、背景各不相同，服装先保持图2/图3原服装不变，换服装是下一步），每人生成 20–30 张，人工挑出 **15–20 张**：脸最像、服装没变色、没有棋盘格残留、没有多余手指/多余人物。**不要把 20 张全都要，宁缺毋滥。**
- 清理：每张都 BiRefNet 抠图或至少确认背景干净；分辨率 1024 长边；PNG。
- 标注（关键，写错就白训）：每张第一词放唯一触发词（例如 `qiujin_female_A` / `qiujin_male_B`，用不与底模冲突的生造词，不要用 `woman`/`man` 这种通用词）；**不写**发色、眼色、发长、刘海、脸型、肤色（这些让模型学进触发词）；**要写**服装、姿势、表情、背景、光线、角度、画风。来源：ComfyUI-Expert 指南 §Captioning；PixAI 指南 caption 规则（“caption what you want to be able to VARY; omit what you want baked in”）。

**训练设置（Kohya sd-scripts / kohya_ss，SDXL，Animagine 底模上训）：**
- rank（network_dim）16–32，alpha 与 rank 相同（16/16 起步，复杂服装再试 32/32）；不要一上来用 128（Civitai 单图作者用 128 出过 latent noise）。
- 学习率 UNet 1e-4，文本编码器 5e-5（SDXL 指南值；Civitai 单图作者的 1e-3 是 SD1.5 时代的值，不要直接搬到 SDXL）。
- batch 1，梯度累积 4，AdamW 8bit，fp16，min_snr_gamma 5，prior_loss_weight 1.0（可选）。
- 步数目标 1,500–2,000 步：例如 20 张 × 重复 10 × epoch 10 / batch 1 = 2,000 步；不要靠把重复拉到 30 去凑步数（重复越高，记忆风险越高）。
- 正则/类图：每人另备 20–30 张通用动漫女人/男人图（不要像图2/图3、不要穿同款服装），文件夹 `1_girl` / `1_boy`，重复 1，用普通类提示词（不带触发词），防语言漂移。**注意：正则图防的是“触发词吸走大类”，不是“教新角度”，不要夸大它的作用。**
- 每 500 步存一个 checkpoint，逐个同提示词测，选脸最像、且换姿势/换服装后不崩的那个 epoch；过拟合信号（不管提示词怎么变都是同一姿势/表情、训练背景跑出来、不听服装提示）出现就停、往回退一个 checkpoint。

**A-control 对照实验（只跑一次，约 30–60 分钟量级，UNVERIFIED 时间）：**
- 数据集：图2/图3各 1 张原图，先 BiRefNet 去背景、升到 2K，再裁 7–9 张（全身、3/4、上半身、下半身、脸、刘海特写、头出画 1 张），标注同上，重复 5，epoch 10，rank 16，学习率同上，步数约 350–450 步（故意欠训，按 Civitai 作者的经验）。
- 生成权重 0.6 和 0.8 各测 4 张，同提示词、同 seed 与 B1 对照。**预期结果是过拟合（同姿势、风格渗漏、换服装困难），如果意外地好，那才是推翻本备忘的证据——以实测为准，不以预期为准。**

**阶段 2 使用方法：** LoRA 权重 0.6 起步，扫 0.6/0.7/0.8，不要一次上 1.0；与阶段 1 最好的 B 路线叠加时，LoRA 0.6 + Plus 0.5 起步，合计不要一次拉满；脸锁（FaceID/InstantID）仍可保留，但权重先降一档，防止三重叠加把脸锁死。

## 8. 怎么量，才算证明（云端测试打分法）

- **对照铁律：** 同一条提示词（最终方案 §5，场景先用图4宫殿大厅那句，等用户给第一张新场景再换）、同 seed、同底模、同分辨率，B1/B2/B3/A-control/阶段 2 LoRA 各出 4 张，放在一起盲比，不要分开几天比。
- **打分（Muse 目测 + 用户终验收，5 维，每维 0–100，取中位数不是平均值）：** (1) 脸：脸型/五官/眼色/发线；(2) 头发：发色/发长/发髻/白 streak；(3) 服装：颜色/款式/配饰（琵琶、黑肩甲、金流苏、黑腰带）；(4) 画风 vs 图1：厚涂、暖光、青金宫殿、细节密度；(5) 姿势自由度：换姿势/表情提示词后，脸和服装还保不保。
- **脸 80% 的操作定义（本备忘的提议，待问题 4 正式定）：** (1) 脸 ≥80，且 (2)(3) 各 ≥70，且 (4) 画风 ≥90。**画风 90% 是图1那条线，不是“看起来像动漫就行”。** 任何一条不达标，都不算“通过”，只算“阶段 1 最高分是多少”。
- **记录：** 每张保留图记日志：路线、底模、seed、Plus/FaceID/InstantID/PuLID/LoRA 权重、去噪、FaceDetailer 参数；工作流 JSON 随 PNG 元数据一起备份。

## 9. 仍未核实（不要当成已定）

1. Gate 1 审稿人的“IPAdapter+FaceID 天花板 60%–70%”**无来源，未核实**，本备忘不用它当事实；同样，aiofm 的 88%/79%/73% 是照片人脸的 ArcFace 数字，**不是动漫脸、不是本任务实测**，只用来排序 InstantID > FaceID > PuLID SDXL，不用来承诺分数。
2. InsightFace AntelopeV2 能否认出图2/图3 的厚涂动漫脸（红眼睛、长发、发髻）**未核实**，云端第一天先测，认不出就走 B1 的 Plus 退路。
3. 单图 LoRA 在 SDXL Animagine 上的真实表现**未核实**，Civitai 的单图经验是 SD1.5/NovelAI 时代的，rank/LR/步数不能直接搬；A-control 就是为核实它而设的。
4. Bootstrap 数据集（阶段 1 生成图训 LoRA）对这对人物是否有效**未核实**，这是报告 §3.5 里“以后再说”的第二阶段，本备忘只把它写成有条件的下一步，不承诺它一定成。
5. 训练时间、显存峰值（Kohya SDXL 在 5070 Ti 16G 上训 rank 32 是否 OOM、要不要 --lowvram / 梯度检查点）**未核实**，云端实测为准；不要把“30–90 分钟/人”当成承诺。
6. 本备忘不涉及双人同框的遮罩/串模问题（问题 2）：阶段 1 先单人，单人不过，双人免谈。

## 10. 来源

- 深度调研报告：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md` §3.3、§3.4、§3.5、§5
- Gate 1 首审报告：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-gate1-review.md`（反对 1、claim 3、claim 10；其中 60%–70% 无来源，已标注）
- 最终方案：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-final-plan.md` §4、§5
- 角色 LoRA 图数共识（15–30 张，20 张甜点）：https://loradataset.com/blog/how-many-images-to-train-a-lora ；https://locallyuncensored.com/blog/character-lora-training-local.html ；http://blog.pixai.art/en/stable-diffusion-lora-guide/
- 单图 LoRA 实操（裁剪、去背景、标注、正侧图、欠训、低权重 0.6–0.8、只适合补图不适合纯文生图）：https://civitai.com/articles/1058/single-image-lora-part-2
- LoRA 训练设置与过拟合信号（rank 16–64、LR 1e-4、步数 1,500–3,000、标注规则）：https://github.com/mckruz/comfyui-expert/blob/HEAD/references/lora-training.md
- 正则图/先验保持：https://artificialguy.com/blog/lora-regularization-images-guide/ ；https://www.next.gr/ai/generative-ai/dreambooth-fine-tuning-pipeline
- 脸锁横向对比（SDXL：InstantID 88% / FaceID 79% / PuLID 73%，照片口径，仅作排序）：https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid ；https://aiofm.info/en/guides/pulid-vs-ip-adapter ；https://aiofm.info/en/guides/consistent-ai-character
