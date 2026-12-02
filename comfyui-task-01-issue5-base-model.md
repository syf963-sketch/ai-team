# ComfyUI 任务 01 — Gate 1 重启问题 5 决策备忘：Animagine vs Pony 选哪个底模

- 日期：2026-12-02（温哥华 2026-12-01 晚）
- 问题：底模 Animagine XL 4.0 Opt vs Pony Diffusion V6 XL，哪个更适合本任务（厚涂动漫中式奇幻、双人、图1画风），在锁死的 1216×832 下怎么定？对照：WAI-Illustrious v16。
- 结论先说：**选 C）混合、分阶段：主底模 Animagine XL 4.0 Opt 定死，Pony 只作一轮对照，WAI-Illustrious v16 作第二对照 / 备用。主底模选定后就不变，变化只在换 LoRA 或换插件上；R1 直出和 R2 同尺寸精修两个都测，不用二选一。**
- 本备忘只定问题 5。问题 1 已批（混合 C，先 IPAdapter+FaceID，后训 LoRA）、问题 2 已批（男锁死、女可换）、问题 3 已批（Vast 模板 Python 3.12 原样用，InsightFace 2.1 先测，offload 兜底）、问题 4 已批（Muse 目测主线 6 维、机器数只记录、用户一票否决；尺寸锁死 1216×832，R1/R2 两个都留）。
- **尺寸锁死 2026-12-02 14:13 CST（用户原话，记死，全备忘最高优先级）：图片只用一个规格——1216×832 横版。不要 1024×1024，不要 2048 或更高，不要 1536×1024 原生直出。** Gate 1 争议里的“1216×832 + 2x 放大 vs 1536×1024 原生”已随尺寸锁死作废，本备忘不再争 1536；只争 Animagine vs Pony 在 1216×832 下的表现。
- **主底模铁律 2026-12-02 14:18 CST（用户新定，记死）：主底模选定后就不变，变化只在换 LoRA 或换插件上。** 所以不同 LoRA / 不同插件可以在同一个主底模下各测一轮对比，不要一换 LoRA 就换底模，控制变量。
- 硬件：RTX 5070 Ti 16G / 64G，秋叶 v3.2，ComfyUI v0.30.2，Python 3.13.11（云端按问题 3 先用 Python 3.12 模板）。只做文字讨论，不下载、不租卡、不执行。

## 0. verdict（裁决）——先回答用户 2026-12-02 14:18 CST 的前置问题

**前置问题：问题 4 剩下的 R1 直出和 R2 同尺寸精修，跟问题 5 的底模选择参考性大不大？会不会影响底模选择、造成重大分歧？**

**回答：不大，没有重大分歧，两个都试，不用二选一。**

- R1/R2 是**出图后的处理步骤**，不是底模的属性：R1 是 1216×832 原生出图 + FaceDetailer 一遍直接交付；R2 是同一张图在同尺寸上再低去噪 0.2–0.35 精修一遍。Animagine 能用 R1 也能用 R2，Pony 能用 R1 也能用 R2，WAI 也一样——换 R1/R2 不改变三个底模的优缺点排序（画风贴不贴图1、脸锁紧不紧、双人串不串，都是底模 + IPAdapter 那一步决定的，精修只是在这个基础上加减几分）。
- 唯一真正的交互点是：R2 的低去噪重绘在某个底模上可能更容易改脸（去噪稍高就改脸，问题 4 §4.5 已写），所以 R2 的通过与否要**分底模记**——Animagine+R2 过了，不等于 Pony+R2 也过了；反过来也一样。但这只是“多记一列”，不是“选了 R1 就不能选 Pony”。
- **用户已说“问题不大可以两个都试试”——结论就是两个都试：** 云端第一天，主底模下 R1 和 R2 各出 4 张对比（同提示词、同 seed），不用现在二选一。R1 是批量测试的默认，R2 只对最好 1–2 张做终图精修（问题 4 §4.5 已定）。

**问题 5 裁决 C）混合三步，先定主底模、再换 LoRA/插件测：**

- **第 1 步（明天云端先跑）：主底模 Animagine XL 4.0 Opt。** 按问题 1 阶段 1 跑 B1/B2/B3（Plus 0.75 + FaceID 0.7 / InstantID / PuLID），先单人后双人，1216×832，Euler a，25–28 步，CFG 5。Animagine 是官方推荐分辨率表里明确列出 1216×832 的底模，提示词方言和问题 1 的测试设计（Plus 0.75、FaceID 0.7）本来就是按它写的。
- **第 2 步（同一天，Animagine 单人出结果后接着跑）：Pony Diffusion V6 XL 只作一轮对照。** 同场景、同 seed、同 IPAdapter 权重起步，但提示词必须翻成 Pony 方言（见 §4）：`score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up` 放最前 + `source_anime` + `rating_safe`，CLIP skip 2（ComfyUI 里 `CLIP Set Last Layer` 设 -2），CFG 7，25 步，Euler a。只出单人 4 张 + 双人 4 张，盲比，不追加第二轮。
- **第 3 步（只有 Animagine 单人不过、或画风维中位数 <85 时才开）：WAI-Illustrious v16 作第二对照 / 备用。** 同场景、同 seed，Euler a，20 步，CFG 5–7，VAE 已内置不用外挂，提示词用 Illustrious 方言（`masterpiece, best quality` 体系，不用 Pony 的 score 串）。只出单人 4 张，过了就升为新主底模，不过就停下汇报。
- **否决：三个底模轮流当主底模、或一换 LoRA 就换底模。** 主底模一旦按 §5 的关口定下来，就锁死；以后变化只在换 LoRA（男 LoRA 只在主底模上训，见 §5）或换插件（IPAdapter / FaceID / InstantID / PuLID / ControlNet）上。LoRA 的血统跟底模绑定，换底模等于把男 LoRA 作废重训（见 §2 攻击）。

## 1. 正方：各条路线最强的 3 个论点

### A）Animagine XL 4.0 Opt（主路线）

1. **是三个底模里离图1“干净厚涂动漫”最近的。** Animagine 4.0 Opt 是 2025-01 从 SDXL 1.0 重训的，8.4M 张动漫图，知识截止 2025-01-07，Opt 版又加数据精修了稳定性、解剖、降噪、色彩饱和与准确度。创作者横评的原话：“produces the most polished output of any SDXL anime checkpoint without tuning”，“clean, modern anime art with less prompting effort”。图1是干净厚涂、暖光、青金宫殿、细节密——Animagine 的“干净 + 抛光”正好对上，Pony 的泛二次元包容度反而会把画风拉散。来源：https://insiderllm.com/guides/best-anime-stylized-checkpoints-local-image-generation/ ；https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/animagine-xl-4.0-opt.safetensors
2. **1216×832 是它官方推荐分辨率表里的原生尺寸。** Animagine 官方卡片列出的横版尺寸就是 1024×1024、1152×896、**1216×832（3:2 / 19:13）**、1344×768、1536×640——1216×832 不是硬凑的 SDXL 通用尺寸，是这个底模训练时就见过的长宽比。Pony 的标准尺寸表里也有 1216×832，但 Animagine 这一点上没有短板。来源：https://huggingface.co/Panchovix/animagine-xl-4.0-opt-cyberfix-perpcyberfix ；https://replicate.com/aisha-ai-official/animagine-xl-4.0
3. **问题 1 的全部测试设计本来就是按它写的，换底模等于重写测试。** Plus 0.75（扫 0.65/0.75/0.85）、FaceID 0.7、InstantID adapter 0.8、PuLID 0.8、CFG 5、25–28 步、Euler a——这些数都是 Animagine 官方推荐值（CFG 4–7，5 推荐；25–28 步，28 推荐；Euler a）。Pony 要 CFG 7、CLIP skip 2、score 串，WAI 要 CFG 5–7、20 步——换底模不是只换一个文件，是提示词、CFG、CLIP skip、负向提示词全套都要换，测试变量一下多出四五个。先按 Animagine 跑，变量最少。

### B）Pony Diffusion V6 XL（一轮对照）

1. **LoRA 生态最大，风格包容度最宽。** Pony 是 2024 年最有影响力的 SDXL 动漫微调，训练数据约 2.6M 张，动漫/卡通/兽人/小马约 1:1，Civitai 上有数千个 Pony 专属 LoRA（角色、风格、概念）。如果以后要加一个“厚涂中式奇幻”风格 LoRA，Pony 上最可能找得到现成的；Animagine 专属 LoRA 库明确比 Illustrious 小（insiderllm 原话）。来源：https://andrewaltimit.github.io/Documentation/docs/ai-ml/pony-and-finetunes.html ；https://insiderllm.com/guides/best-anime-stylized-checkpoints-local-image-generation/
2. **提示词服从性好，双人构图不容易崩。** 创作者横评里 Pony 的长处是“handles a wider range of art styles than any pure-anime checkpoint”，对照测试里“Pony produced punchier portrait-first character art”。双人同框要的是“两个人各站一边、别串、别多出第三个人”，Pony 的构图服从性是它唯一的硬优势。来源：同上；https://stablediffusion.online/blog （Pony vs Animagine 对照：Pony 人像更锐，Animagine 场景更连贯）
3. **1216×832 也是它的标准尺寸，显存和 Animagine 同档。** Pony 文件 6.9 GB + VAE 335 MB，Animagine 6.94 GB——同一档，16G 卡上跑起来没有区别；Pony 官方/社区推荐尺寸表里明确有 1216×832（和 832×1216、1024×1024、1152×896 一起）。所以 Pony 当对照不需要另下大文件、不用另算显存，成本就是多跑 8 张图。来源：https://civitai.com/articles/13148/note-about-working-with-the-ponyv6-model ；https://aiimagegeneratornsfw.com/pony-diffusion-nsfw-guide-2026/

### C）WAI-Illustrious v16（第二对照 / 备用）

1. **三个底模里画风细节最密、提示词服从性最强。** WAI 是 Illustrious 系的成品微调，Illustrious 官方页计有 92 个微调、98 个合并，LoRA 生态最大；创作者横评说 Illustrious “native 1536×1536，largest LoRA ecosystem，stronger painterly/detail handling”。如果 Animagine 出来的图“干净但太平、厚涂感不够”，WAI 是唯一有希望把细节密度补回来的 SDXL 底模。来源：深度调研报告 §2.2；https://localaimaster.com/blog/best-local-anime-image-model
2. **和 Animagine 是同一套 SDXL 节点，换底模成本最低。** WAI 不用 CLIP skip 2（那是 Pony 的专属要求），不用 score 串，CFG 5–7、Euler a、20 步，和 Animagine 的工作流只差一个 checkpoint 文件 + 提示词里质量词的写法，IPAdapter / FaceID / ControlNet / FaceDetailer 全套不用改。VAE 已内置，不用外挂 sdxl_vae。来源：深度调研报告 §2.2；https://civarchive.com/models/827184?modelVersionId=2514310
3. **有现成的“厚涂”方向证据。** CivArchive 的 WaiSDXL 合并实验写明：WAI 提供“high-detail Illustrious rendering with strong prompt adherence”，Animagine 提供“flatter colour, simpler linework, less over-rendering”，NoobAI 贡献“thick paint”——也就是说，单看“厚涂”这一个维，WAI 的底子比 Animagine 更厚，Animagine 的底子更平。图1是厚涂，WAI 在这个维上不是没有道理的。来源：https://civarchive.com/models/3060959?modelVersionId=3483616

## 2. 唱反调：攻击每条路线

### 攻击 A（Animagine）——最强的攻击，也是本备忘花力气最多的地方

- **Animagine 的“干净”可能正好是“不够厚涂”。** 上面 C3 的证据反过来就是对 A 的攻击：Animagine 是“flatter colour, simpler linework”，WAI/Illustrious 才是“high-detail rendering”。图1是厚涂、暖光、细节密——Animagine 出来的图可能“干净有余、厚涂不足”，画风维卡在 80–85 上不去。这不是猜测，是合并实验里写明的方向性差异。**解法：画风维不只看“像不像动漫”，要看“厚涂感够不够”；Animagine 单人画风中位数 <85 就开 WAI 对照，不要硬撑。**
- **多人物场景是 Animagine 的已知短板。** 创作者横评原话：Animagine “struggles with complex multi-character scenes and action compositions”，“narrower domain — portraits and character illustrations”。本任务恰恰是双人同框 + 宫殿大场景，不是单人肖像。单人过了不等于双人能过，双人关口要按问题 2 §5 单独算，不要把单人分直接当成双人分。来源：https://www.runlocalai.co/tasks/anime-generation ；https://replicate.com/aisha-ai-official/animagine-xl-4.0 （Limitations：Multiple Characters 需仔细写提示词）
- **LoRA 库小，男 LoRA 以后想找现成风格 LoRA 搭，選擇少。** insiderllm 原话：Animagine 是“a standalone model, not an ecosystem base. The LoRA library trained specifically for Animagine is smaller than Illustrious's.” 男 LoRA 是按问题 1 阶段 2 自己训的，不受这条影响；但以后想加一个现成的“厚涂/中式奇幻”风格 LoRA，Animagine 上不一定找得到，WAI/Illustrious 上一定找得到。**这条不影响主底模选择，只影响“以后加风格 LoRA 时先去 WAI 那边找”。**

### 攻击 B（Pony）

- **Pony 的画风离图1最远。** Pony 的训练数据是动漫/卡通/兽人/小马约 1:1，约一半是 NSFW 语料，画风是“泛二次元”，不是“干净厚涂中式奇幻”。创作者横评的对照测试里，Pony 出的是“punchier portrait-first character art”，Animagine 出的是“quieter, more coherent scenes”——图1要的是后者（宫殿大场景、暖光、青金、细节密），不是前者（人像特写、锐）。**Pony 当主底模，风格分支（图1，0.5）要比 Animagine 时开得更高才压得住它自己的底色，权重一高脸又容易漂——这是 Pony 最大的结构性劣势。**
- **FaceID 在 Pony 上很差，是单点故障。** Civitai 上一个 SDXL/Pony 全流程作者的原话（单创作者经验，未经多方核实，见 §6-4）：“FaceID works very badly with pony unfortunately. It's best to use it only with SDXL models!” 问题 1 的 B1/B2 里 FaceID 是脸加强的主力之一，如果 Pony 上 FaceID 不工作，B1 就只剩 Plus，脸锁要重测 InstantID / PuLID 在 Pony 上的表现——而这两者同样要 InsightFace，同样没在 Pony 上实测过。**所以 Pony 对照只测 B1（Plus）和 B3（PuLID），不测 B2（InstantID）在 Pony 上的首轮——先看 Plus 能不能活，再决定要不要为 Pony 单开脸锁测试。**
- **提示词方言不兼容，测试容易测歪。** Pony 必须用 score 串开头 + CLIP skip 2，Animagine 必须把质量词放最后、CLIP skip 默认；同一句提示词原样搬过去，一边一定是错的。**本备忘 §4 要求：Pony 对照必须用 Pony 方言重写提示词（不是复制 Animagine 的提示词），且翻译前后要把场景、人物、服装、动作逐项对表，翻错了测试就作废。** 另外 Pony 的许可证是改良 FAPL 1.0-SD，限制商业化推理（monetized inference 需授权）——本任务是用户个人出图、不卖图，这条不构成否决，只记下来：以后如果要把图拿去卖，Pony 出的图要先查授权，Animagine 是 Open RAIL++-M，商业使用更宽松。来源：https://github.com/doronindobrocorp/research-automation/blob/HEAD/output/raw/5-1_nsfw-image-generation-models-2026_parallel.md

### 攻击 C（WAI-Illustrious）

- **WAI 的“细节密”可能变成“过渲染”。** 上面 C3 的同一份来源也写了：Animagine 的作用正是“loosens the over-rendered Illustrious look”——Illustrious 系容易过渲染、线条过碎、细节过密，图1是“干净厚涂”，不是“每一寸都堆满细节”。WAI 出来的图可能画风维很高、但“干净”那一维丢了，混进图1那套图里一眼就能认出来。**解法：WAI 对照也要打画风维，不要只看细节多不多。**
- **WAI 是“成品微调”，版本多、设置容易抄错。** v16 是深度调研里核实过文件名和设置的版本（`waiIllustriousSDXL_v160.safetensors`，Civitai 827184，20 步、CFG 5–7、Euler a、VAE 已内置），v17 的设置要另读，不要拿 v16 的设置直接跑 v17。也不要把 Pony 的 LoRA 直接往 WAI 上堆——Pony LoRA 和 Illustrious LoRA 不互通（insiderllm 原话：“LoRAs trained on Pony V6 do not work on Illustrious models, and vice versa”）。来源：https://insiderllm.com/guides/best-anime-stylized-checkpoints-local-image-generation/
- **WAI 当主底模，男 LoRA 要重训。** 见 §2 末尾：LoRA 血统跟底模绑定，换底模等于重训。WAI 只在 Animagine 不过时才升为主底模，升了之后问题 1 阶段 2 的男 LoRA 就在 WAI 上训，不在 Animagine 上训——不要两个底模各训一个男 LoRA，那是双倍时间。

### 攻击 D（“三个底模各测一轮再选”本身）

- **测三个底模 × 三条脸锁 × 单人双人，测试量会爆炸。** Animagine B1/B2/B3 × 单人双人已经是 6 组，Pony 再加 2 组，WAI 再加 1 组，R1/R2 再各乘一遍——第一天根本测不完。**解法：本备忘 §4 把测试砍成“先 Animagine 单人 3 组，Pony 单人 1 组，WAI 单人 1 组；双人只在胜出的底模上测”，R1/R2 只在主底模上各测 4 张，不乘底模数。**
- **提示词翻译本身就是变量，测出来的差可能是“翻译差”不是“底模差”。** Animagine 提示词翻成 Pony 方言时，score 串、source_anime、rating_safe、CLIP skip 2、CFG 7，任何一个翻错，Pony 的分就低 5–10 分——但这不是 Pony 的错，是翻译的错。**解法：翻译表写死（§4），翻译完先出一张 Pony 空跑图（不带 IPAdapter），确认“Pony 自己能出干净动漫宫殿”再进 IPAdapter 对照；空跑图都不像动漫，先修翻译，不要怪底模。**

### LoRA 血统警告（三个底模共用，不针对某一个）

- **SDXL 的 LoRA 不跨血统。** Nlog 的实测：同一份数据集、同一套 Kohya 默认参数，在 SDXL-base、animagineXL V3、Pony V6、Illustrious、NoobAI 上各训一个角色 LoRA，互相换底模用，效果都不对；“LoRA trained in V3 cannot be used in V4”，Pony LoRA 不能用在 Illustrious 上，反过来也一样。来源：https://neverbiasu.github.io/posts/reprints/original-character-lora-sdxl-character-training.html
- **对本任务的含义：男 LoRA（永久资产，问题 2 已定）只能在主底模上训一次，训完就跟主底模绑定。** 主底模一旦定下来就不变（用户 2026-12-02 14:18 CST 新定），正是为了保住这个 LoRA 不用重训。换底模的代价不是“再下一个 6.94G 文件”，是“男 LoRA 1500–2000 步重训一遍 + 15–20 张数据集重筛一遍”。所以 §5 的关口里，换主底模的门槛写得很高：只有 Animagine 单人不过、且 WAI 对照过了，才换；Pony 对照过了不换主底模——Pony 只是对照，不是候选主底模。

## 3. 为什么是混合 C，而不是单选一条

- A 的长处（干净厚涂最接近图1、1216×832 是原生尺寸、测试设计本来就是按它写的）正是 B 的短处（泛二次元画风最远、FaceID 在 Pony 上很差、提示词方言全套要换）；B 的长处（LoRA 生态最大、构图服从性好）正是 A 的短处（LoRA 库小、多人物场景是已知短板）。两者拼起来：**A 当主底模，B 当一轮对照——B 的作用是“证明 A 是不是真的不行”，不是“和 A 平起平坐”。**
- C 的长处（细节最密、换底模成本最低、厚涂底子最厚）正是 A 的短处（太平、不够厚涂）；C 的短处（容易过渲染、版本多易抄错）正是 A 的长处（干净、设置单一）。所以 C 只在 A 不过时才升为备用，不和 A 同时当主底模。
- D 的教训是：**底模不是测得越多越好，是“先定一个主底模，再在它上面换 LoRA/插件测”。** 用户 2026-12-02 14:18 CST 的新定正是这个意思——主底模定后不变，变化只在换 LoRA 或换插件上。三个底模各测一轮，是为了“定主底模”这一次，不是为了以后每次换 LoRA 都重选底模。

## 4. 先测什么（云端第一天，在问题 1 阶段 1 里测，不要另开一天）

**前提：** 问题 3 的环境已通过（Vast 模板 Python 3.12，冒烟图已出，InsightFace 状态已记）。尺寸锁死 1216×832 横版交付。打分表、锚点、关口一律用问题 4 的（Muse 目测 6 维，取中位数，盲比；机器数只记录）。

**对照铁律：** 同场景（图4宫殿大厅并排站立，女左、男右）、同 seed、同分辨率 1216×832、同 IPAdapter 权重起步（Plus 0.75、FaceID 0.7），各底模各出 4 张，放在一起盲比，不要分开几天比。**提示词不许原样复制：** 每个底模用自己的方言写同一场景，翻译表如下，翻完逐项对表。

| 底模 | 提示词方言 | 采样 | CFG | CLIP skip | 负向 |
|---|---|---|---|---|---|
| Animagine XL 4.0 Opt（主） | `1girl/1boy, ……, rating, ……, masterpiece, high score, great score, absurdres`（质量词放最后） | Euler a，25–28 步（28 起步） | 5 | 默认（不设 -2） | `lowres, bad anatomy, bad hands, text, error, missing finger, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry` |
| Pony V6 XL（对照） | `score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up, [人物/动作/场景], source_anime, rating_safe, [细节]`（score 串放最前） | Euler a，25 步 | 7 | **-2**（`CLIP Set Last Layer` 设 -2） | Pony 作者说负向通常不需要；只加 `score_6_up, score_5_up, score_4_up` 这一串，不要搬 Animagine 的长负向 |
| WAI-Illustrious v16（第二对照） | `masterpiece, best quality, amazing quality, ……`（Illustrious 体系，不用 Pony score 串） | Euler a，20 步 | 5–7（6 起步） | 默认 | `bad quality, worst quality, worst detail, sketch, censor` |

**翻译对表（翻完先对表，再出图）：** 场景（宫殿大厅、暖光、青金）✓、人物（女白发琵琶蓝白裙 / 男黑白长发白袍黑肩甲）✓、动作（并排站立、面对面）✓、服装配饰（琵琶、黑肩甲、金流苏、黑腰带）✓、画风词（厚涂、暖光、细节密）✓、`18+` 只写一次 ✓。任何一项翻丢了，先修翻译，不要出图。

| 组 | 底模 | 路线 | 具体设置 | 张数 |
|---|---|---|---|---|
| M1（主，先跑） | Animagine | B1 Plus + FaceID | Plus 0.75，FaceID 0.7，风格分支图1 0.5，单人先女后男 | 各 4 张 |
| M2（主，同批） | Animagine | B2 Plus + InstantID | Plus 同 M1；InstantID adapter 0.8，ControlNet 0.5；只测正脸/特写 | 各 4 张 |
| M3（主，同批） | Animagine | B3 Plus + PuLID SDXL | Plus 同 M1；PuLID v1.1 fidelity，weight 0.8 | 各 4 张 |
| P1（对照，M1 出结果后） | Pony | B1 Plus + FaceID | Plus 0.75，FaceID 0.7（先测，预期可能很差，见 §2 攻击 B）；风格分支图1 0.5；Pony 方言 + CLIP skip -2 + CFG 7 | 各 4 张 |
| P2（对照，P1 之后，只在 P1 脸维 ≥60 时才跑） | Pony | B3 Plus + PuLID | Plus 同 P1；PuLID 0.8；不测 InstantID 首轮 | 各 4 张 |
| W1（第二对照，只有 M1/M2/M3 单人画风中位数 <85 或脸 <70 时才开） | WAI v16 | B1 Plus + FaceID | Plus 0.75，FaceID 0.7，风格分支图1 0.5；Illustrious 方言，20 步，CFG 6 | 各 4 张 |
| R1/R2（主底模上，不乘底模数） | **主底模（Animagine，除非已换 WAI）** | R1 直出 vs R2 同尺寸精修 | 同提示词、同 seed，各 4 张；R1 直接交付，R2 低去噪 0.2–0.35 精修一遍 | 各 4 张 |

**控制变量（用户 2026-12-02 14:18 CST 新定，写死）：**
- **先定主底模，再换 LoRA/插件测。** M1/M2/M3/P1/P2/W1 是“定主底模”这一轮，测完主底模就锁死；以后换 LoRA（男 LoRA、女 LoRA、风格 LoRA）或换插件（IPAdapter / FaceID / InstantID / PuLID / ControlNet）时，**只换那一样，底模、提示词方言、CFG、CLIP skip、seed、分辨率全不动**，各测一轮对比。
- **R1/R2 两个都测，不用二选一。** R1 是批量测试的默认，R2 只对最好 1–2 张做终图精修；R1/R2 的分要分底模记，不要混成一个数。
- **不要一换 LoRA 就换底模。** 男 LoRA 只在主底模上训（问题 1 阶段 2），训完跟主底模绑定；想试另一个底模的 LoRA，先停下来汇报，不要悄悄重训。

## 5. 怎么量，才算证明（主底模通过关口）

- **打分：** 问题 4 的表（Muse 目测 6 维，每维 0–100，取中位数，盲比）。单人只打与那个人有关的维，双人 6 维全打。串模计数 + 一票否决，见问题 2 §5、问题 4 §5。
- **主底模通过关口（Animagine 留任的条件，全部都要）：** (a) 单人 4 张里至少 2 张脸 ≥70%、画风 ≥85%（问题 4 单人档）；(b) M1/M2/M3 里至少有一组达到 (a)，且画风维中位数 ≥85%；(c) 双人（只在胜出的那组上测）4 张里至少 3 张零串模、每人脸至少 2/4 张 ≥70%（问题 2 §5）。
- **Pony 对照的判定（只作对照，不升主底模）：** Pony 单人脸维中位数和画风维中位数**同时**比 Animagine 最好那组高 10 分以上，才记为“Pony 明显更好”——那时也不要直接换主底模，先停下来向用户汇报，由用户决定要不要换（换的代价是男 LoRA 重训，见 §2）。只高一维、或高不到 10 分，记为“差不多”，主底模不变。
- **WAI 升为主底模的条件（只有这一种情况才换）：** Animagine M1/M2/M3 单人**全不过**（脸 <70 或画风 <85），且 W1 单人**过了**（脸 ≥70 且画风 ≥85）。两个条件都要，否则不换。
- **达不到怎么办：** Animagine 过了 → 锁死 Animagine，进问题 1 阶段 2（男 LoRA 在 Animagine 上训）；Animagine 不过、WAI 也不过 → 停下来，向用户汇报，不要进阶段 2，不要再加第四个底模（NoobAI、BluePencil 不在本备忘的测试范围，只记在 §6）；Pony 对照过了 10 分以上 → 停下来汇报，由用户定换不换，不要擅自换。
- **记录：** 每张保留图记日志：底模、提示词方言版本、CLIP skip、CFG、步数、seed、Plus/FaceID/InstantID/PuLID/LoRA 权重、去噪、FaceDetailer 参数、6 维逐维分、串模 0/1、R1/R2 标记；工作流 JSON 随 PNG 元数据一起备份。每底模另记一张汇总表：每维中位数、过关张数、串模张数、离终线差值。

## 6. 仍未核实（不要当成已定）

1. Gate 1 审稿人 claim 1（“Animagine 偏日系平涂赛璐璐，Pony 泛二次元包容度更高，二者对厚涂中式奇幻的适配性无公开可复现基准测试”）的前半句方向是对的（两个底模都没有“厚涂中式奇幻”的公开基准），但“无法直接得出 Animagine 更优”不等于“Pony 更优”——**本备忘不引用 claim 1 当事实，只引用它指出的“无基准”这一点；谁更优由 §4 的同提示词/同 seed 实测回答。**
2. Gate 1 审稿人 claim 5（“1216×832 刚踩下限，1536×1024 处于最优区间”）**无来源，未核实，且 1536 已随尺寸锁死作废**，本备忘不再引用；1216×832 是 Animagine 官方推荐表里的原生尺寸，这一点有来源（§1-A2），不是审稿人的说法。
3. “Animagine 多人物场景差”是一家横评的说法（runlocalai），不是多家对照实测；“Pony 构图服从性好”是同一家横评的说法——**两者都只作排序参考，不作分数承诺；双人到底谁更稳，由 §4 的双人 4 张实测回答。**
4. “FaceID 在 Pony 上很差”是 Civitai 上一个 SDXL/Pony 全流程作者的单创作者经验（Lucifael 工作流），**未经多方核实**，本备忘只用它来决定“Pony 对照先测 B1、InstantID 不测首轮”，不用它来断言“Pony 上 FaceID 一定不行”——P1 的实测结果才是证据。
5. Pony 许可证（改良 FAPL 1.0-SD，限制商业化推理）**与本任务个人出图无关**，只记下来备查；以后要卖图再查授权，不要现在就把它当成否决 Pony 的理由。
6. WAI v16 的文件名和设置（`waiIllustriousSDXL_v160.safetensors`，20 步、CFG 5–7、Euler a、VAE 已内置）来自深度调研报告 §2.2，**v17 的设置未核实**，不要拿 v16 的设置跑 v17；NoobAI XL、BluePencil XL 不在本备忘的测试范围——NoobAI 的标签覆盖最深、BluePencil 是老牌合并，两者都只记为“以后如果 Animagine 和 WAI 都不过、且用户同意加测时再考虑”，不要现在就加测。
7. 各底模每张跑多久、显存峰值**未核实**——Animagine 和 Pony 都是 6.9G 级，WAI 也是 6.94G 级，理论上同档，但实测数以云端第一天为准；不要把“Pony 比 Animagine 快/慢”当成已定。
8. 男 LoRA 在 Animagine 上训 1500–2000 步、rank 16–32、LR 1e-4/5e-5 的时间/显存**未核实**（问题 1 §9-5 同样未核实），等阶段 1 通过后再实测；不要把“30–90 分钟/人”当成承诺。
9. 本备忘不涉及单图 LoRA 是否可行（问题 1）、双人遮罩（问题 2）、云端 Python/Torch（问题 3）、验收量化（问题 4）：打分表、锚点、关口与底模无关，换底模时同一张表重打、并排比，不要换尺子。

## 7. 给用户的对比（一句话版，团队内部讨论用，正式给用户时只给这张表）

| 路线 | 优点 | 缺点 | 耗时（云端第一天，相对） | 能达到什么效果 |
|---|---|---|---|---|
| A Animagine XL 4.0 Opt（主） | 离图1干净厚涂最近；1216×832 是原生尺寸；测试设计本来就是按它写的 | 可能不够厚涂；多人物是已知短板；LoRA 库小 | 最短，先跑，3 组单人 | 单人脸 ≥70、画风 ≥85 就能留任主底模 |
| B Pony V6 XL（对照一轮） | LoRA 生态最大；构图服从性好；同档显存 | 画风离图1最远；FaceID 在 Pony 上可能很差；提示词方言全套要换 | 中等，只测 1–2 组单人 | 证明 Animagine 是不是真的不行；同时高 10 分以上才汇报换不换 |
| C WAI-Illustrious v16（第二对照/备用） | 细节最密；换底模成本最低；厚涂底子最厚 | 容易过渲染；版本多易抄错；升主底模要重训男 LoRA | 中等，只在 A 不过时才开 | A 不过时唯一的备用主底模 |
| R1 直出（主底模上） | 最快、最稳、最省显存，批量默认 | 细节就是原生那点，脸糊了只能重抽 | 最快 | 批量测试的默认交付方式 |
| R2 同尺寸精修（主底模上） | 脸和细节再补一层，画质上限高 | 比 R1 慢，去噪一高就改脸，只当终图精修 | 比 R1 慢一遍 | 终图精修用，不作批量默认 |

## 8. 来源

- 深度调研报告：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md` §2.2（Animagine / Illustrious / WAI / Pony / Flux 对比）、§3.3–§3.5（IPAdapter / FaceID / InstantID / PuLID）、§5（工作流、采样、分辨率）
- Gate 1 首审报告：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-gate1-review.md`（claim 1、claim 5；其中 claim 5 的“1536 最优区间”无来源，已随尺寸锁死作废；claim 1 的“无基准”已标注）
- 最终方案：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-final-plan.md` §4、§5
- 问题 1 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue1-lora-vs-ipadapter.md`（B1/B2/B3、阶段 1 关口、阶段 2 LoRA 设置 rank 16–32、LR 1e-4/5e-5、1500–2000 步）
- 问题 2 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue2-dual-person.md`（§5 双人通过关口、男锁死女可换）
- 问题 3 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue3-cloud-env.md`（Vast 模板 Python 3.12、InsightFace 2.1、offload 兜底）
- 问题 4 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue4-acceptance-line.md`（§4 打分表、§4.5 R1/R2、§5 三档关口、§5.5 第三人模糊兜底）
- Animagine XL 4.0 Opt 官方设置（CFG 4–7，5 推荐；25–28 步，28 推荐；Euler a；质量词放最后；1216×832 在推荐分辨率表里）：https://huggingface.co/cagliostrolab/animagine-xl-4.0/blob/main/animagine-xl-4.0-opt.safetensors ；https://huggingface.co/Panchovix/animagine-xl-4.0-opt-cyberfix-perpcyberfix ；https://replicate.com/aisha-ai-official/animagine-xl-4.0
- Pony vs Animagine 等四大家族对比（提示词方言、score 串放最前 vs 质量词放最后、Pony 2.6M 图、Animagine 8.4M 图、LoRA 生态、许可证）：https://andrewaltimit.github.io/Documentation/docs/ai-ml/pony-and-finetunes.html
- Animagine 最抛光、LoRA 库比 Illustrious 小、Pony 生态最大、Illustrious 生态最大（横评）：https://insiderllm.com/guides/best-anime-stylized-checkpoints-local-image-generation/
- Animagine 多人物短板、Pony 构图服从性、NoobAI 手部失败少 30%（横评，单家说法，仅作排序）：https://www.runlocalai.co/tasks/anime-generation
- Pony V6 设置（score 串、CLIP skip 2、CFG 7、25 步、Euler a、1216×832 在标准尺寸表里）：https://civitai.com/articles/13148/note-about-working-with-the-ponyv6-model ；https://www.promptzone.com/tara_suzuki/pony-diffusion-v6-xl-prompt-guide-tags-and-12-examples-2o2f ；https://aiimagegeneratornsfw.com/pony-diffusion-nsfw-guide-2026/
- FaceID 在 Pony 上很差（单创作者经验，未经多方核实）：https://civitai.com/models/434391/comfyui-or-lucifael-or-all-in-one-workflow-or-sdxlpony-or-veteranbeginner-friendly-tutorial-or-lora-or-upscaler-or-facedetailer-or-faceid-or-controlnet
- WAI 厚涂方向（WAI 高细节、Animagine 平色、NoobAI 厚涂）：https://civarchive.com/models/3060959?modelVersionId=3483616
- Illustrious vs NoobAI vs Animagine（6.94GB、CFG、LoRA 生态、原生 1536）：https://localaimaster.com/blog/best-local-anime-image-model
- SDXL LoRA 不跨血统（同数据集同参数在五个底模上各训一个，互换不好用；V3 LoRA 不能用在 V4）：https://neverbiasu.github.io/posts/reprints/original-character-lora-sdxl-character-training.html
- Pony 许可证限制商业化推理、InstantID/IP-Adapter FaceID 生态（SDXL/Pony 同档）：https://github.com/doronindobrocorp/research-automation/blob/HEAD/output/raw/5-1_nsfw-image-generation-models-2026_parallel.md
- 脸锁横向对比（SDXL：InstantID 88% / FaceID 79% / PuLID 73%，照片口径，仅作排序）：https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid
