# ComfyUI 任务 01 — WAI-Illustrious v16 与 NoobAI 平行评估方案（第三、第四套臂，先看行不行）

- 日期：2026-12-02（温哥华 2026-12-01 晚）
- 决定：用户 2026-12-02 23:41 CST（温哥华 2026-12-01 晚）新定——**WAI-Illustrious v16 和 NoobAI 各做一份平行评估方案，先看行不行，不直接定主底模。**
- 状态：**只做文字方案。未租卡、未下载、未执行。** v2（Animagine 主方案）的 Gate 1 重审已于 **2026-12-02 14:42 CST 回 KILL**（豆包 Pro，流式 253.9 秒，报告 `comfyui-task-01-gate1-review-v2.md`：12 条主张通过 3、存疑 7、不成立 2），**本文件两臂与 Pony 臂一样，暂缓执行，等下一轮重启方案过 Gate 1 再开跑。** 本文件不改 v2 文件、不改 Pony 文件、不打断任何审稿。
- **Gate 1 v2 重审 KILL 对本文件的影响（2026-12-02 14:42 CST 补记，不改本文件各臂的测试设计，只记状态）：** (1) 反对 2（D1 缺姿势硬约束）同样打在本文件上——WD1/ND1 也只写了“姿势锁死”没写 ControlNet OpenPose，下一轮重启时，四臂的 D1 大纲里都要把 OpenPose 列为强制前置条件，不能只放在正文选项里；(2) 反对 1（没有任何可复现依据证明动漫脸能稳定到 ≥80%）同样适用——WAI/NoobAI 两臂不是“已证明能到 80%”，它们正是去测这个天花板的测试，测不到就停、不要硬撑；(3) 反对 3（云端本地版本不对齐）与底模无关，下一轮重启时由 Q3 另行回答，不在本文件里补。
- 主方案仍是 Animagine：`comfyui-task-01-final-plan-v2.md`。Pony 平行方案：`comfyui-task-01-pony-parallel.md`。本文件只写 WAI 与 NoobAI 这两臂，Animagine、Pony 两臂的写法、参数、关口以各自文件为准，不在本文件里重定。
- 锁死项（四臂共用，不许各改各的）：交付尺寸只用 **1216×832 横版**；图 1 风格定死，图 3 男永久锁死、图 2 女可换插槽；提示词里 **“18+”只写一行一次**；硬件 RTX 5070 Ti 16G；验收用 Q4 的表（Muse 目测 6 维、取中位数、盲比，机器数只记录，用户一票否决）；主底模定后不变，只换 LoRA/插件，一次只换一个变量。

---

## 0. 一句话 + 排序建议（结论先行）

**一句话：WAI v16 与 NoobAI（Eps-pred 1.1，不用 V-pred 1.0）各按完整一臂跑 Q1 阶段 1（单人 B1/B2/B3）+ Q2 双人（D1/D2/D3）+ R1/R2，与 Animagine、Pony 同场景、同 seed、同 4 张、同打分表并排盲比；只有脸维和画风维中位数同时比 Animagine 最好那组高 10 分以上，才汇报换主底模，否则主底模不变。**

### 排序建议：WAI 先测，NoobAI 放备用

| 顺序 | 底模 | 为什么这个顺序 |
|---|---|---|
| **第 1 优先（明天先测）** | **WAI-Illustrious v16** | 三个理由：(1) 它本来就是 v2 里写死的备用（W1），证据最全——文件名、大小、设置、下载路径都已核实过一轮，本文件只是把它从“只有 Animagine 不过才开”升格为“不管 Animagine 过不过都测一遍”；(2) 画风方向最对图 1：CivArchive 合并实验写明 WAI 是“high-detail Illustrious rendering”，NoobAI 贡献的是“thick paint”，Animagine 是“flatter colour”——图 1 要的是“干净厚涂、细节密”，WAI 的“细节密”比 NoobAI 的“厚涂”更接近图 1 的“干净”那一面；(3) 工作流最省事：标准 Illustrious 工作流，无特殊节点，8GB 卡实测已跑通（lilting，见 §1-A），FaceID 在 Illustrious 系是 aiofm 推荐的首选脸锁，不用先绕弯。 |
| **第 2 优先（备用，WAI 之后测）** | **NoobAI-XL Eps-pred 1.1** | 三个理由：(1) 它真正的长处是标签覆盖最深、自然语言提示词也能用，画风上没有 WAI 那种“细节密”的定向证据，厚涂感是合并实验里的一句话，不是单底模实测；(2) 它有两个坑要先绕开：V-pred 分支极易装错（见 §1-B），许可证禁商业化且要求衍生 LoRA 开源（见 §1-B），男 LoRA 若在它上面训，将来要不要公开是个待定事项；(3) e621 毛皮数据训练出来的底模，负向提示词里必须带防毛皮词（官方负向自带，见 §2.2），多一个变量。先测 WAI，WAI 过了 NoobAI 可以只测单人、不测双人；WAI 不过，NoobAI 再全套测。 |

**执行顺序（明天云端）：** M（Animagine）→ P（Pony）→ W（WAI，全套）→ N（NoobAI，全套）。**截断规则：** 如果 Animagine + Pony + WAI 三臂的单人组已经占满第一天，N 臂单人移到第二天早上，双人只在 N 单人通过后才测；不要为了把四臂都塞进第一天而压缩每组 4 张的张数。

**一个改动要先说清楚（与 v2 相比）：** v2 §3.1 写 WAI 是“只有 Animagine 单人全不过、且 W1 单人过了，才升格”。**本文件把 WAI 的测试门槛取消了**——WAI 不管 Animagine 过不过都测一遍，和 Pony 一样是完整平行臂。**换主底模的门槛没有降**：还是脸维和画风维中位数同时比 Animagine 最好那组高 10 分以上才汇报换，否则不动；WAI 单人过了、Animagine 也过了，WAI 只是“也行”，不当主底模。

---

## 1. 两底模是什么底座、文件名、大小、来源

### A）WAI-Illustrious v16

| 项 | 内容 | 核实状态 |
|---|---|---|
| 底模 | **WAI-Illustrious-SDXL v16.0** | 已核实（Q5 §1-C、§4；v2 §3.1/§5.2；本文件 §9 来源） |
| 底座 | **Illustrious-XL** 系成品微调（Illustrious 是 SDXL 微调，WAI 是在它上面再做的合并/微调） | 已核实（Civitai JSON `baseModel: "Illustrious"`；aiimagegeneratornsfw 指南：“WAI is not a from-scratch model… sitting on the Illustrious-XL base, the same lineage as NoobAI-XL”） |
| 文件名 | `waiIllustriousSDXL_v160.safetensors` | **已核实**——Civitai v16.0 版本 JSON 原数据（`sizeKB: 6775430.353515625`，SHA256 `A5F58EB1C33616C4F06BCA55AF39876A7B817913CD829CAA8ACB111B770C85CC`，`format: SafeTensor, size: pruned, fp: fp16`） |
| 大小 | **约 6.5–6.8 GB**（Civitai JSON 是 6,775,430 KB ≈ 6.78 GB；lilting 实测文章写 6.5GB——两个数都是同一文件，差的是 GB/GiB 换算口径） | 已核实（以实际下载页为准；和 Animagine 6.94 GB 同一档） |
| 来源 | Civitai 827184，版本 2514310，2025-12-18 发布，下载量 106,351（截至 2026-12-02 查到） | 已核实（Civitai JSON 镜像于 HF `Quiho/best-from-civitai`） |
| 下载路径 | **走 HF 镜像，不要走 Civitai.com**——WAI v16 在 Civitai 标记 `nsfw: true`、`nsfwLevel: 60`，Civitai.com（2026 年 10 月新规后只剩 PG/PG-13）下不到；HF 镜像 `onelevelstudio/WAI` 可公开下载，或走 civitai.red（需注册 + 确认 18+ 开启成人内容） | 已核实（限制备忘 §2.1/§2.4；下载当天以镜像页实际文件名为准） |
| VAE | **已内置，不用外挂** `sdxl_vae` | 已核实（loraai.io 设置页、WAI 指南、lilting 实测三处一致） |
| 推荐设置 | Euler a，**25 步起步**（20 步也行，25 步线条更稳；28 步是决赛常用值），**CFG 6**（5–7，6 是安全默认，7 以上开始过对比），1216×832 在官方推荐尺寸表里，**CLIP skip 2** | 大部分已核实，见下行“CLIP skip 冲突” |
| 许可 | Illustrious XL 基底，CreativeML Open RAIL-M / RAIL++-M（两个版本说法并存，以具体文件卡片为准；限制备忘 §6-2 已记） | 部分未核实——不影响本任务（两者都只禁未成年/非法内容，个人出图不触发） |
| 画风定位 | **细节最密、提示词服从性最强**（Q5 §1-C）；CivArchive 合并实验：WAI = “high-detail Illustrious rendering with strong prompt adherence”，Animagine = “flatter colour, simpler linework, less over-rendering” | 有来源（Q5 §8；CivArchive 3060959） |

**CLIP skip 冲突（先说明，不藏着）：** Q5 §4 写 WAI 的 CLIP skip 是“默认（不设 -2）”。但 2026 年的两份 Illustrious 指南（aiimagegeneratornsfw 的 WAI 指南与 Illustrious 通用指南）都写 **CLIP skip 2**，NoobAI 指南同样写 clip skip 2；lilting 的实测文章没提 clip skip。**本文件定：WAI 臂先按 clip skip 2 跑**（以两份 2026 指南为准）。如果 WAI 单人脸维/画风维明显低于预期，先查空跑图和翻译对表，再单开一轮 clip skip 默认对照（4 张），不要在同一批里混两个 clip skip。

**WAI 实测过的 8GB 卡成绩（lilting，2026-02-25 发、2026-05-10 更新，RTX 4060 Laptop 8GB）：** 1024×1024、Euler a、CFG 5、20 步，**15.8 秒、显存峰值约 5.6GB，不用 `--lowvram`，LoRA 照样能挂**；25 步线条更稳、手指 artifact 更少。1216×832 是 1,011,712 像素，比 1024×1024 的 1,048,576 像素还少一点，**16G 的 5070 Ti 上跑 WAI 底模本身绰绰有余**。IPAdapter + FaceID / InstantID / PuLID 再加 1–4GB（aiofm/plum 的横向表：IP-Adapter +1–2GB，FaceID +2–3GB，InstantID +3–4GB），最坏情况约 5.6 + 4 ≈ 9.6GB，仍在 16G 内——**这是“实测底数 + 文档开销”推算的，不是云端实测数，精确峰值明天实测后填表。**

### B）NoobAI-XL（定 Eps-pred 1.1，不用 V-pred 1.0）

| 项 | 内容 | 核实状态 |
|---|---|---|
| 底模 | **NoobAI-XL Eps-pred 1.1**（Laxhar Lab，社区微调） | 已核实（HF `Laxhar/noobai-XL-1.1` README，2026-12-02 查到） |
| 底座 | **Illustrious-xl-early-release-v0** 再训练（Illustrious 是 SDXL 微调，NoobAI 是在它上面继续训），训练数据是最新全量 Danbooru + e621 数据集，**原生标签 + 自然语言双 caption** | 已核实（HF README：“based on training from Illustrious-xl… utilizes the latest full Danbooru and e621 datasets… with native tags caption”；Civitai 833294 同样写 Danbooru + e621） |
| 文件名 | `NoobAI-XL-v1.1.safetensors`（2024-11-22 由 `noob_eps_1.1.safetensors` 改名而来；另有镜像名 `noobaiXLNAIXL_epsilonPred11Version.safetensors`，同一文件） | **已核实**（HF `Laxhar/noobai-XL-1.1` 提交历史；镜像仓 `jujhaid/Noob1.1`、`kkazuya/noob` 同文件 7.11 GB） |
| 大小 | **7.11 GB** | 已核实（HF 镜像页文件大小；709.2K 下载量） |
| 来源 | HF `Laxhar/noobai-XL-1.1`（主仓）；Civitai 833294 | 已核实。**注意：HF 主仓打了 `not-for-all-audiences` 标签**——下载当天核对是否需要登录/点通，不行就走 Civitai（833294）或 CivArchive 镜像，不要现猜 |
| VAE | **已内置 SDXL VAE，不用外挂** | 已核实（NoobAI 2026 指南：“the baked-in SDXL VAE is fine; you do not need an external file”） |
| 推荐设置（Eps-pred 1.1） | Euler a，**28 步起步**（25–30），**CFG 5.5**（5–6，7 只在画面发灰时才加），1216×832 在官方推荐尺寸表里（768×1344、832×1216、896×1152、1024×1024、1152×896、**1216×832**、1344×768），**CLIP skip 2** | 已核实（HF README 原文；NoobAI 2026 指南一致） |
| 提示词写法 | **标签 + 自然语言都能用**（双 caption 训练），官方前缀是标签串，人物/场景可用自然语言句子写（见 §2.2） | 已核实（HF README Caption 节；Civitai 页：“leverages full Danbooru and e621 datasets with native tags and natural language captioning”） |
| 许可 | FAPL-1.0-SD（继承 Illustrious 早期版）+ Laxhar 附加条款：**（二）禁止任何形式的商业化**（包括模型、衍生模型、生成产品的变现/商用）；**（三）衍生模型、合并模型、LoRA 及产品必须开源**，并分享合成配方、提示词、工作流 | **已核实（HF README §II/§III 原文）——对本任务有实际影响，见下行** |
| 画风定位 | 标签覆盖最深、风格范围最广；CivArchive 合并实验：NoobAI 贡献的是 **“thick paint”（厚涂）**；runlocalai 横评：NoobAI 手部失败比同类少约 30%（单家说法，仅作排序） | 部分已核实（Q5 §8；CivArchive 3060959；runlocalai 单家说法见 Q5 §6-3） |

**NoobAI 许可的两条实际影响（个人出图不触发，但要先记下来）：**
1. **现在个人出图没问题。** 本任务是用户个人出图、不卖图，不触发“禁商业化”。
2. **如果 NoobAI 当了主底模，男 LoRA 必须开源。** 附加条款 §III 要求基于它训的 LoRA/衍生模型开源并分享配方——男 LoRA 是永久资产（问题 2 已定），在 NoobAI 上训就等于将来要公开它。WAI/Animagine 没有这条要求。所以 NoobAI 换主的汇报里必须加这一句代价，不要只报分数。
3. **以后要卖图，NoobAI 出的图不能卖。** 附加条款 §II 禁止对生成产品商业化；Pony 只是“变现推理要作者授权”，Animagine 是 RAIL++-M 允许商用。NoobAI 是三臂里商用限制最严的。

**V-pred 1.0 为什么不用（定死，不用再争）：** NoobAI 还有一条 V-pred 1.0 分支（`NoobAI-XL-Vpred-v1.0.safetensors`，Civitai 833294 同页）。它用 v-prediction + zero terminal SNR，黑场/夜景/高对比更好、提示词服从稍好，但**必须**满足三条，少一条就出过饱和、崩坏的图：(1) ComfyUI 里在 Checkpoint 与 KSampler 之间加 `ModelSamplingDiscrete` 节点，`sampling = v_prediction`、`zsnr = true`；(2) 采样器只能用 **Euler（不是 Euler a）**，其他采样器“may not work properly”；(3) CFG 4–5、28–35 步，还要加 CFG rescale（指南原文在此处截断，具体数值**未核实**）。**本文件定：平行臂只用 Eps-pred 1.1。** V-pred 1.0 只留一个探索位 N-vpred（见 §3.4）：只有 Eps 臂单人通过、且当天还有时间时，才测 4 张空跑图（不带 IPAdapter），看它黑场/夜景是不是真更好；不过就停，不要为它改工作流、不要为它重测 B1/B2/B3。

**NoobAI 的 e621 毛皮漂移（先说，不藏着）：** 训练数据含 e621（毛皮/兽人站）4M 像素数据集，官方负向提示词自带 `mammal, anthro, furry, ambiguous form, feral, semi-anthro`（HF README 原文，见 §2.2）。**这串词必须原样保留在 NoobAI 臂的负向里**——它是防底模往毛皮方向漂的官方手段，不是用户加的限制词；删了它，测出来的差可能是“毛皮漂移”不是“底模差”。

---

## 2. 两臂的提示词写法和 Animagine 的区别

### 2.1 方言对照表（翻译完先逐项对表，再出图）

| 项 | Animagine（主，v2 §3.1） | WAI v16（本文件） | NoobAI Eps 1.1（本文件） |
|---|---|---|---|
| 开头 | 人物/场景先写，质量词放最后 | **`1girl/general, masterpiece, best quality, amazing quality` 放最前**（Illustrious 体系质量标签） | **`masterpiece, best quality, newest, absurdres, highres, safe,` 放最前**（官方前缀，HF README 原文） |
| 写法 | 标签 + 短句 | **Danbooru 标签为主**，逗号分隔，结构干净 | **标签 + 自然语言混写**（双 caption 训练，句子也能懂） |
| 评级词 | `safe` | **`general`**（Illustrious 四档里最低档 = 完全 SFW；不要写 `sensitive`/`nsfw`/`explicit`） | **`safe`**（官方前缀最后一词就是 `safe`） |
| CLIP skip | 默认（不设 -2） | **2**（见 §1-A 冲突说明；Q5 写默认是旧说法，以 2026 两份指南为准） | **2** |
| CFG | 5 | **6**（5–7） | **5.5**（5–6） |
| 步数 / 采样器 | Euler a，25–28 步（28 起步） | **Euler a，25 步起步**（20 步也行，25 步线条更稳） | **Euler a，28 步起步**（25–30） |
| 负向 | 长负向（v2 §3.5） | **短负向**：`bad quality, worst quality, worst detail, sketch, censor,`（lilting 实测原文；不要搬 Animagine 的长负向） | **官方负向原样**：`nsfw, worst quality, old, early, low quality, lowres, signature, username, logo, bad hands, mutated hands, mammal, anthro, furry, ambiguous form, feral, semi-anthro`（HF README 原文，见下行说明） |
| 计数标签 | 不用 `1girl`/`1boy`，用 plain English 的 adult woman / adult man | 同样不用计数标签，人物写法与 Animagine 版逐项对齐（见 2.2）；`general` 是评级词，不是计数词，保留 | 同样不用计数标签；官方 Caption 节的 `<1girl/1boy/1other/...>` 是格式说明，不是强制要求 |
| “18+” | 只写一行一次 | **同样只写一行一次**，不加娃娃脸、少女等同义描述；`general` 是评级标签，不是年龄描述，不算在“18+”那一行里 | **同样只写一行一次**；`safe` 是评级标签，不是年龄描述，不算在“18+”那一行里 |

**NoobAI 官方负向里 `nsfw` 这个词的说明（先说明，免得以后吵）：** 官方负向第一个词就是 `nsfw`——它是放在**负向**里的，意思是“把 NSFW 内容过滤掉”，是 Illustrious 系的标准用法，不是用户在正向里堆限制词。用户定的“18+ 只写一行、不堆同义词”管的是正向提示词里的年龄/限制描述，负向里这个模型自带的过滤词**原样保留、不改、不删**，因为删了它测出来的就是另一套设置。如果以后团队在这条上吵起来，按限制备忘的升级规则：STOP 并报用户，不要自己加词。

**翻译对表（翻完先对表，再出图，翻丢了先修翻译，不要出图）：** 场景（宫殿大厅、暖光、青金）✓、人物（女白发琵琶蓝白裙 / 男黑白长发白袍黑肩甲）✓、动作（并排站立、面对面）✓、服装配饰（琵琶、黑肩甲、金流苏、黑腰带）✓、画风词（厚涂、暖光、细节密）✓、`18+` 只写一次 ✓。任何一项翻丢了，先修翻译，不要出图——**翻译本身就是变量，测出来的差可能是“翻译差”不是“底模差”（Q5 §2 攻击 D）。**

### 2.2 WAI 版提示词（与 v2 §3.5 的 Animagine 版同一场景，逐项翻译）

正向（Illustrious 标签写法；场景先用图 4 宫殿大厅占位，等用户给第一张新场景再换，四臂同换）：

```
general, masterpiece, best quality, amazing quality,
adult woman with long white silver hair in a bun, red eyes, holding a pipa Chinese lute, dark blue dress with sheer white sleeves and gold jewellery, standing on the left, gentle expression,
adult man with long black hair with white streaks, stern expression, white robe with black shoulder armour and gold tassels, black belt, standing on the right, calm confident pose,
the two adults together in a bright palace hall, facing each other, natural poses, consistent faces, hair and costumes, warm lighting on skin and fabric, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, thick paint, 18+
```

负向（lilting 实测原文）：

```
bad quality, worst quality, worst detail, sketch, censor,
```

注意：单人测试时只留那个人那一段人物描述 + 共享场景，另一人的描述删掉，不要留着——留着就是双人提示词，单人分就测歪了。双人测试时左右顺序须与 IPAdapterRegional 遮罩 / PuLID 左右加载顺序一致（女左、男右）。

### 2.3 NoobAI 版提示词（与 v2 §3.5 的 Animagine 版同一场景，逐项翻译）

正向（官方前缀 + 自然语言句子混写；场景先用图 4 宫殿大厅占位，等用户给第一张新场景再换，四臂同换）：

```
masterpiece, best quality, newest, absurdres, highres, safe,
an adult woman with long white silver hair tied in a bun and red eyes, holding a pipa Chinese lute, wearing a dark blue dress with sheer white sleeves and gold jewellery, standing on the left with a gentle expression,
an adult man with long black hair with white streaks and a stern expression, wearing a white robe with black shoulder armour and gold tassels and a black belt, standing on the right in a calm confident pose,
the two adults together in a bright palace hall, facing each other, warm lighting on skin and fabric, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, thick paint, 18+
```

负向（HF README 官方原文，原样保留，见 §2.1 说明）：

```
nsfw, worst quality, old, early, low quality, lowres, signature, username, logo, bad hands, mutated hands, mammal, anthro, furry, ambiguous form, feral, semi-anthro
```

注意：单人测试时只留那个人那一段人物描述 + 共享场景，另一人的描述删掉；双人测试时左右顺序须与遮罩 / PuLID 加载顺序一致（女左、男右）。NoobAI 的自然语言写法是它相对 WAI 的一个真优势——区域提示词（D1 每区只写那个人）可以用完整句子写，不用硬拆成标签；但**翻译对表同样要做**，句子写丢了人物细节一样算翻译错。

### 2.4 并排对比时，哪些变量必须相同，哪些只能按各底模方言换

**必须相同（不许各改各的，否则比出来的差分不清是谁的错）：**

- 场景：图 4 宫殿大厅并排站立，女左、男右，身体不重叠；用户给新场景之前，四臂都用这个姿势。
- Seed：同批 4 张，四臂用同一组 seed（先随机筛、定稿后固定）。
- 分辨率：1216×832 横版，四臂都是原生出图，不放大。
- 参考图：同一套抠图——图 2 女 `A_face.png` / `A_full.png`、图 3 男 `B_face.png` / `B_full.png`（BiRefNet_toonout 抠图，PNG 带透明），图 1 `style_ref.png` 整幅；图 4 不进任何参考图节点。
- IPAdapter 权重起步：Plus 0.75（扫 0.65/0.75/0.85）、风格分支图 1 单独 0.5（扫 0.4/0.5/0.6）、FaceID 0.7（只在认出脸时用）。四臂起步权重相同，扫表相同。
- 打分：同一张 Q4 打分表（6 维、0–100、取中位数、盲比、同批同场），同一批 4 张在同一次会话里打完；机器数同表记录、永不作关口。
- FaceDetailer：一遍，去噪 0.35–0.5（先 0.4），guide_size 768，bbox_threshold 0.5，feather ≥5。

**只能按各底模方言换（换了要记下来，不要当成“没换”）：**

- 提示词方言（§2.1/§2.2/§2.3）、CLIP skip（Animagine 默认 → WAI/NoobAI 2）、CFG（5 → WAI 6 / NoobAI 5.5）、步数（28 起步 → WAI 25 / NoobAI 28）、负向（长负向 → WAI 短负向 / NoobAI 官方负向）。
- R2 精修去噪：四臂都是 0.2–0.35，但去噪稍高就改脸的风险要分底模记——Animagine+R2 过了，不等于 WAI+R2、NoobAI+R2 也过了（Q5 §0）。

**先跑一张空跑图（不带 IPAdapter），再进 IPAdapter 对照：** 每臂先出一张空跑图，确认“这个底模自己能出干净动漫宫殿”再进 W1/N1；空跑图都不像动漫，先修翻译，不要怪底模（Q5 §2 攻击 D、§4）。NoobAI 空跑图还要多看一眼：有没有毛皮/兽人漂移（e621 数据），有就先确认负向里的防毛皮词是不是原样写上了，不要直接判底模不行。

---

## 3. 两臂的身份锁怎么测

### 3.1 脸锁在 Illustrious 系上的已知情况（决定测试顺序，不用来预判结果）

- **aiofm 的底模 ladder（2026 指南）：Pony / Illustrious 第一优先就是 IP-Adapter FaceID**，升级是 face LoRA，最后才是 Reactor post-hoc。SDXL 家族第一优先是 InstantID。——所以 WAI/NoobAI 两臂都先测 FaceID（W1/N1），不是先测 InstantID。
- **uncensored-image-gen-wiki 的叠加配方表：** Pony V6 / Illustrious / NoobAI XL 这一行，FaceID-Plus-V2 的推荐值是 **0.30–0.45**（“less PuLID adoption on stylised bases”——风格化底模上 PuLID 用得少）。注意：那个数是**叠加 LoRA 0.85 时**的配比，不是单用 FaceID 的数。本文件单人测试不用 LoRA，所以起步仍按 Q1 的 FaceID 0.7；如果脸僵、脸被拉得过紧，再按 0.45 降一档重测，记下来，不要一次跳到 0.3。
- **InstantID 在 Pony/Illustrious 上有时迁移不好**（Q1 §4、aiofm 横向对比原话），所以 InstantID 放最后（W3/N3），不当首轮。
- **PuLID 在风格化底模上采用率低**（上行同一来源），但它“只传身份、不拖风格”正是本任务要的，所以 W2/N2 照测——测了才知道，不要用“采用率低”预判它不行。

### 3.2 WAI 臂：W1/W2/W3（Q1 的 B1/B2/B3 在 WAI 上怎么对应）

| 组 | 路线 | WAI 上的设置 | 开跑条件 |
|---|---|---|---|
| **W1（先跑）** | Plus + FaceID（= Q1 的 B1） | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；FaceID Plus V2 0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8，或权重降到 0.45，见 §3.1）；风格分支图 1 单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内；Illustrious 方言 + CLIP skip 2 + CFG 6，Euler a 25 步 | 单人先女后男，各 4 张；先出空跑图确认 WAI 自己能出干净动漫宫殿 |
| **W2（接着跑）** | Plus + PuLID SDXL（= Q1 的 B3） | Plus 同 W1；PuLID v1.1，method fidelity，weight 0.8，start 0.0，end 1.0；Illustrious 方言同 W1 | W1 跑完就跑，不设“脸维 ≥60 才跑”的门槛——WAI 现在是完整平行臂，不是“一轮对照” |
| **W3（最后跑）** | Plus + InstantID（= Q1 的 B2） | Plus 同 W1；InstantID adapter 0.8，ControlNet 0.5；只用于特写/正脸，姿势锁死是已知代价，换姿势时降权或不用；Illustrious 方言同 W1 | W1、W2 跑完后跑，单人各 4 张 |
| **W-A-control（对照，只跑一次）** | 单图直训 LoRA（= Q1 的 A-control） | 与 Animagine 的 A-control 同一套做法（BiRefNet 去背景、升 2K、裁 7–9 张、重复 5、epoch 10、rank 16、约 350–450 步、故意欠训），**但在 WAI 底模上训**，生成权重 0.6 和 0.8 各测 4 张，同提示词（Illustrious 方言）、同 seed 与 W1 对照 | 只为实证“单图直训在 WAI 上行不行”，不作主路线；预期是过拟合，如果意外地好，以实测为准 |

### 3.3 NoobAI 臂：N1/N2/N3（Q1 的 B1/B2/B3 在 NoobAI 上怎么对应）

| 组 | 路线 | NoobAI 上的设置 | 开跑条件 |
|---|---|---|---|
| **N1（先跑）** | Plus + FaceID（= Q1 的 B1） | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；FaceID Plus V2 0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8，或权重降到 0.45，见 §3.1）；风格分支图 1 单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内；自然语言 + 标签混写 + CLIP skip 2 + CFG 5.5，Euler a 28 步 | 单人先女后男，各 4 张；先出空跑图确认 NoobAI 自己能出干净动漫宫殿、无毛皮漂移 |
| **N2（接着跑）** | Plus + PuLID SDXL（= Q1 的 B3） | Plus 同 N1；PuLID v1.1，method fidelity，weight 0.8，start 0.0，end 1.0；方言同 N1 | N1 跑完就跑，不设门槛 |
| **N3（最后跑）** | Plus + InstantID（= Q1 的 B2） | Plus 同 N1；InstantID adapter 0.8，ControlNet 0.5；只用于特写/正脸，姿势锁死是已知代价，换姿势时降权或不用；方言同 N1 | N1、N2 跑完后跑，单人各 4 张 |
| **N-A-control（对照，只跑一次）** | 单图直训 LoRA（= Q1 的 A-control） | 与 Animagine 的 A-control 同一套做法，**但在 NoobAI 底模上训**，生成权重 0.6 和 0.8 各测 4 张，同提示词（NoobAI 方言）、同 seed 与 N1 对照。**注意许可：** 在 NoobAI 上训出来的 LoRA，按 HF README §III 必须开源并分享配方——跑这组对照之前先记下这条，不要训完才发现 | 只为实证“单图直训在 NoobAI 上行不行”，不作主路线；预期是过拟合，如果意外地好，以实测为准 |

**InsightFace 是三条脸锁的共同依赖（两臂都一样）：** FaceID、InstantID、PuLID 同样要 InsightFace 的 `antelopev2` 做人脸检测（Q3/v2 §4 第 2 步）。第 2 步 InsightFace 2.1 测不通时，两臂也走同一条退路——只用 IPAdapter-Plus（W1/N1 的 Plus 部分），FaceID / InstantID / PuLID 当天不跑；**不要拿 InstantID/PuLID 当成 FaceID 装不上的退路**，三者是同一个依赖。退路不是失败。

**风格分支在 WAI/NoobAI 上要开多高？** Q5 §2 攻击 C 指出 WAI 容易过渲染——风格分支（图 1，0.5）开得太高，WAI 自己的细节密度 + 图 1 的风格会叠出“每一寸都堆满细节”，丢了图 1 的“干净”。NoobAI 反过来：厚涂底子厚，风格分支开低了压不住它自己的底色。**本文件不预设数字——两臂都先按 0.5 起步扫 0.4/0.5/0.6，画风维中位数 <85 时再按扫表往上（NoobAI）或往下（WAI）试一档，试完记下来，不要一次跳到 0.8 或 0.3。**

### 3.4 NoobAI V-pred 探索位（N-vpred，只有 4 张，不作臂）

| 组 | 路线 | 设置 | 开跑条件 |
|---|---|---|---|
| **N-vpred（探索，只测空跑）** | V-pred 1.0 空跑图，不带 IPAdapter | `NoobAI-XL-Vpred-v1.0.safetensors`（大小**未核实**，以实际下载页为准）；ComfyUI 加 `ModelSamplingDiscrete` 节点（`sampling = v_prediction`、`zsnr = true`）；采样器 **Euler（不是 Euler a）**，CFG 4–5，28–35 步，1216×832；CFG rescale 数值**未核实**，按指南当页为准，记下来 | **只有 N1/N2/N3 单人通过、且当天还有时间时**才测 4 张空跑图，只看黑场/夜景/高对比是不是真更好；不过就停，不要为它改工作流、不要为它重测 B1/B2/B3、不要下它的专属文件 |

---

## 4. 双人在两臂上怎么测（WD1/WD2/WD3、ND1/ND2/ND3，姿势同样锁死）

测试姿势（先锁死，四臂相同）：图 4 宫殿大厅并排站立，女左、男右，身体不重叠。用户第一张新图的场景/动作/表情还没给，在用户给之前，测试一律用这个姿势。

| 组 | 路线 | 两臂上的设置 | 张数 |
|---|---|---|---|
| **WD1 / ND1（主路线）** | IPAdapterRegional + 左右遮罩，姿势锁死 | Plus 各 0.6–0.7，FaceID 各 0.6–0.7（只在认出脸时用）；风格分支图 1 单独 0.5；基底提示词只写共享场景（各臂方言），每区提示词只写那个人，两区中间小重叠；左右顺序 = 提示词顺序 = 遮罩顺序。**男分支锁死**：男参考图、男提示词、男权重固定，换女时原样不动；**女分支是插槽**：当前女 = 图 2，换女只换女参考图 + 女提示词，权重按新女重测。`IPAdapterRegional` 在云端 Manager 里有没有、是哪个版本，第 1 步核对时一并记下，没有就走 D2/D3。NoobAI 的区域提示词可用自然语言句子写（见 §2.3），WAI 用标签写 | 各 4 张 |
| **WD1-S / ND1-S（换女测试，D1 通过后同一天跑）** | 同 D1，只换女 | 男分支、底模、风格分支、seed、姿势全部不动，只换女参考图 + 女提示词，出 4 张。目前没有第二张女图：先用图 2 女的不同姿势/服装当代理，测“换人流程通不通”，不把代理结果当成“新女角色已锁定” | 各 4 张 |
| **WD2 / ND2（D1 不过、或脸换边时，同一天接着跑）** | 先构图、后锁脸 | 第 1 遍：只用区域提示词（各臂方言，不带脸 ID）出双人构图，挑构图最对的一张冻结；第 2 遍：按实际脸位置画脸部蒙版，逐人蒙版重绘（男脸只用男的 FaceID/InstantID，女脸只用当前女的 FaceID/InstantID），去噪 0.4–0.5，另一人全程被蒙版挡住；最后 FaceDetailer 一遍。换女时只重做女脸那一遍，男脸那一遍不动 | 各 4 张 |
| **WD3 / ND3（备用，仅并排不重叠）** | 单人定格、再补画另一人 | **定格男、补画女**：用各臂阶段 1 最好的**男**单人图原像素放右半幅，左半幅空地只用当前女的分支 `SetLatentNoiseMask` 重绘（去噪 1.0，右半幅在蒙版外）；负向加防翻倍的词（WAI：`duplicate person` 加进短负向；NoobAI：官方负向已有 `bad hands, mutated hands`，再加 `duplicate person`——加了要记下来），左半幅只留一个身体的宽度，防女翻倍。换女时男那半幅原封不动，只重画左半幅 | 各 4 张 |

**双人通过关口（与 v2 §5.3 逐字对齐，四臂同一把尺子）：** (a) 4 张里至少 3 张零串模；(b) 每人脸在至少 2/4 张里 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风 ≥85%（双人这关先按 85%，不是终验收的 90%）；(d) 换一个并排姿势后，串模率不升到 2/4 以上；(e) 换女关口：D1-S / D2-S 后男脸仍 ≥70% 且零串模。
**达不到怎么办：** D1 不过 → 同一天跑 D2；D2 不过 → 跑 D3（仅并排）；D1+D2+D3 都不过 → 停下来，向用户汇报，**不要进阶段 2 的 LoRA 训练**（LoRA 只会把双人串模的错误固化下来）。换女测试不过 → 停下来汇报，不要进男 LoRA 训练。

**阶段 2 在两臂上怎么训（只有该臂单人 + 双人都通过才开）：** 数据集用该臂阶段 1 最好的那条路线（W1/W2/W3 或 N1/N2/N3 里胜出的那条）生成的 15–20 张图，同底模、同风格分支，换 20–30 个不同提示词挑出来；**不要拿 Animagine/Pony 阶段 1 生成的图去训 WAI/NoobAI 的 LoRA**——数据集要跟底模的分布对得上，LoRA 血统跟底模绑定。训练设置与 v2 §6 相同（Kohya，rank 16–32，alpha 与 rank 相同，LR UNet 1e-4 / 文本编码器 5e-5，步数 1,500–2,000 步，每 500 步存 checkpoint），**只训男 LoRA，长期复用；女按场景训、不永久化。** NoobAI 臂上训男 LoRA 之前，先把许可 §III（必须开源）写进汇报里，由用户决定训不训（见 §1-B）。

---

## 5. R1 / R2 在两臂上也测

同提示词（各臂方言）、同 seed，各 4 张；R1 直接交付，R2 低去噪 0.2–0.35 精修一遍。记每张的采样时间、精修时间、全流程时间、显存峰值、6 维分（尤其画风维）。**时间精确数云端实测后填表，现在不编。** R1 是批量测试的默认，R2 只对最好 1–2 张做终图精修。**R1/R2 的分要分底模记**——Animagine+R2 过了，不等于 WAI+R2、NoobAI+R2 也过了；反过来也一样（Q5 §0）。WAI 的 R2 要多看一眼：过渲染的底模上，R2 精修容易把细节再堆一层，画风维可能不升反降，记下来。

---

## 6. 并排对比表：怎么量，才算证明

### 6.1 对比分组（明天云端，顺序）

| 顺序 | 组 | 底模 | 内容 |
|---|---|---|---|
| 1 | M1/M2/M3 | Animagine | v2 §5.1 阶段 1 单人（B1/B2/B3），先女后男，各 4 张 |
| 2 | P1/P2/P3 | Pony | Pony 文件 §3.2 单人，先女后男，各 4 张 |
| 3 | W1/W2/W3 | WAI v16 | 本文件 §3.2 单人，先女后男，各 4 张 |
| 4 | N1/N2/N3 | NoobAI Eps 1.1 | 本文件 §3.3 单人，先女后男，各 4 张 |
| 5 | D1/D2/D3（+ D1-S/D2-S） | Animagine | v2 §5.3 双人，姿势锁死 |
| 6 | P-D1/P-D2/P-D3（+ P-D1-S） | Pony | Pony 文件 §3.3 双人，姿势锁死 |
| 7 | WD1/WD2/WD3（+ WD1-S） | WAI v16 | 本文件 §4 双人，姿势锁死 |
| 8 | ND1/ND2/ND3（+ ND1-S） | NoobAI Eps 1.1 | 本文件 §4 双人，姿势锁死 |
| 9 | R1/R2 | Animagine | v2 §5.4，主底模上各 4 张 |
| 10 | R1/R2 | Pony | Pony 文件 §4，Pony 上各 4 张 |
| 11 | R1/R2 | WAI v16 | 本文件 §5，WAI 上各 4 张 |
| 12 | R1/R2 | NoobAI Eps 1.1 | 本文件 §5，NoobAI 上各 4 张 |

**对照铁律（四臂共用）：** 同场景、同 seed、同分辨率 1216×832、同参考图、同打分表，各组各出 4 张，放在一起盲比，不要分开几天比。打分时不看路线名、不看底模名、不看权重、不看 seed、不看上一轮的分数；4 张图打乱顺序打分，同一批 4 张在同一次会话里打完。**截断规则（§0 已写，再写一遍）：** N 臂单人可以移到第二天早上，双人只在 N 单人通过后才测；不要压缩每组 4 张的张数。

### 6.2 并排对比表（每批 4 张，Muse 目测 6 维，取中位数）

| 组 | 底模 / 路线 | 脸 A 女中位数 | 脸 B 男中位数 | 头发中位数 | 服装中位数 | 画风中位数 | 姿势自由度中位数 | 串模张数 | 过关张数（脸≥70） |
|---|---|---|---|---|---|---|---|---|---|
| M1 | Animagine / B1 Plus+FaceID |  |  |  |  |  |  | /4 | /4 |
| P1 | Pony / B1 Plus+FaceID |  |  |  |  |  |  | /4 | /4 |
| W1 | WAI / B1 Plus+FaceID |  |  |  |  |  |  | /4 | /4 |
| N1 | NoobAI / B1 Plus+FaceID |  |  |  |  |  |  | /4 | /4 |
| W2 | WAI / B3 Plus+PuLID |  |  |  |  |  |  | /4 | /4 |
| N2 | NoobAI / B3 Plus+PuLID |  |  |  |  |  |  | /4 | /4 |
| W3 | WAI / B2 Plus+InstantID |  |  |  |  |  |  | /4 | /4 |
| N3 | NoobAI / B2 Plus+InstantID |  |  |  |  |  |  | /4 | /4 |
| D1 | Animagine / 双人区域分道 |  |  |  |  |  |  | /4 | /4 |
| P-D1 | Pony / 双人区域分道 |  |  |  |  |  |  | /4 | /4 |
| WD1 | WAI / 双人区域分道 |  |  |  |  |  |  | /4 | /4 |
| ND1 | NoobAI / 双人区域分道 |  |  |  |  |  |  | /4 | /4 |

- 单人行只打与那个人有关的维，另一张脸的维记“不适用”，不算进中位数；双人行 6 维全打。串模的图脸维记 0 分。
- 每批另记一张汇总表：每维中位数、过关张数、串模张数、离终线差值（脸离 80 差几分、画风离 90 差几分、差在哪一维）、Muse 一句话诊断。
- 机器数（ArcFace 余弦、CLIP、DINOv2）同批同表记录，**不设阈值、不参与关口判定**；四臂的机器数只并排记，不互相换算成“脸多少分”。

### 6.3 换主底模的线（用户原定，一分不降，不要擅自降低）

- **WAI 或 NoobAI 单人脸维中位数和画风维中位数同时比 Animagine 最好那组高 10 分以上**，才记为“明显更好”——那时也**不要直接换主底模**，先停下来向用户汇报，由用户决定要不要换。
- 只高一维、或高不到 10 分，记为“差不多”，主底模不变。
- 双人也要看：该臂双人串模张数比 Animagine 多、或两人同张脸同时 ≥70% 的张数比 Animagine 少，即使单人两维都高 10 分以上，也要把双人这笔账一起报给用户，不要只报单人分。
- **换主底模的代价（汇报时必须一起说）：** 男 LoRA 要在新底模上重训一遍（1,500–2,000 步，数据集用该臂阶段 1 生成的 15–20 张重筛一遍），Animagine 上训好的男 LoRA 作废；提示词方言、CFG、CLIP skip、负向全套换成新底模的；已跑过的 Animagine 双人测试结论不自动带到新底模上，双人要在新底模上重测（本文件 §4 就是重测的表）。**NoobAI 再加两条代价：** 男 LoRA 按许可证必须开源并分享配方；NoobAI 出的图将来不能商用（见 §1-B）。
- WAI 的旧升格条件（“只有 Animagine 单人全不过、且 W1 过了才升”）**已被本文件 §0 的决定取代**：测试门槛取消，WAI 不管 Animagine 过不过都测；换主的门槛仍是上面这条 10 分线，不降。

### 6.4 三档关口（四臂同一把尺子，Q4 §5）

| 档 | 条件 |
|---|---|
| 单人档（阶段 1，进双人/阶段 2） | 脸维中位数 ≥70，且 ≥70 的图至少 2/4 张；画风维中位数 ≥85；头发维、服装维中位数各 ≥70；换姿势后脸维中位数不掉到 60 以下 |
| 双人档（§4，与 v2 §5.3 逐字对齐） | (a) 4 张里至少 3 张零串模；(b) 每人脸维至少 2/4 张 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风维中位数 ≥85%；(d) 换一个并排姿势后，串模率不升到 2/4 以上；(e) 换女关口：换女后男脸维仍 ≥70% 且零串模 |
| 终图档（交付前，只对最终交付的那一张逐张算） | 该张脸维 ≥80（双人：两人脸维各 ≥80）；头发维、服装维各 ≥70；画风维 ≥90；该张零串模、零多余人、零明显崩坏；用户在手机上看了这张，说“要” |

- 不过怎么办：先看差值栏，差在哪一维就修哪一维，不要整条路线推倒重来。修完重测一轮，同提示词、同 seed、同打分表；新分数和上一轮并排记，不许覆盖旧分数。同一关口最多重测两轮；两轮还不过，停下来向用户汇报。
- 第三人模糊兜底（Q4 §5.5，四臂共用）：第三人只在边角背景、不占主画面、不和主角重叠、男女主角都对时，才局部模糊/重绘修掉；否则重抽，不要硬模糊。模糊后重新打串模和画风，交付时原图和修后图一起给用户看。

---

## 7. 给用户的对比（一句话版）

| 路线 | 优点 | 缺点 | 耗时（云端，相对） | 能达到什么效果 |
|---|---|---|---|---|
| Animagine 主方案（v2） | 离图 1 干净厚涂最近；1216×832 是原生尺寸；测试设计本来就是按它写的 | 可能不够厚涂；多人物是已知短板；LoRA 库小 | 最短，先跑 | 单人脸 ≥70、画风 ≥85 就能留任主底模 |
| Pony 平行方案 | LoRA 生态最大；构图服从性好；同档显存 | 画风离图 1 最远；FaceID 在 Pony 上可能很差；提示词方言全套要换；换主底模要重训男 LoRA | 比只跑 Animagine 多约一倍的组数 | 证明 Animagine 是不是真的不行；两维同时高 10 分以上才汇报换不换 |
| **WAI v16 平行方案（本文件）** | **细节最密、提示词服从最强；厚涂底子最厚；换底模成本最低（标准 Illustrious 工作流，无特殊节点）；8GB 卡实测已跑通；Illustrious LoRA 生态最大** | **容易过渲染、丢“干净”；版本多易抄错（只认 v16.0 文件名）；Civitai.com 下不到，要走 HF 镜像；升主底模要重训男 LoRA** | **比 Pony 臂略省（不用 CLIP skip 之外的特殊设置，步数 25 比 Pony 的 25 相同、比 NoobAI 的 28 少）** | **Animagine 不够厚涂时唯一的“细节密”答案；两维同时高 10 分以上才汇报换不换** |
| **NoobAI Eps 1.1 平行方案（本文件）** | **标签覆盖最深；自然语言提示词也能用（区域提示词可写句子）；厚涂感是四臂里底子最厚的；手部失败较少（单家说法）** | **V-pred 分支极易装错（本文件已排除，只用 Eps）；许可证禁商业化且衍生 LoRA 必须开源；e621 毛皮漂移要靠负向词防；Illustrious LoRA 互通的说法互相矛盾** | **与 WAI 同档（28 步比 WAI 的 25 步多 3 步，单张略慢）** | **WAI 也不过时的第三个答案；自然语言提示词省翻译成本；两维同时高 10 分以上才汇报换不换** |

---

## 8. 下载清单增量（比 v2 + Pony 多下多少）

v2 + Pony 的总账：云端约 25–27 GB（v2 的约 18–20 GB + Pony 约 6.9 GB）；LATER 确定项 2.8 GB（本地秋叶包）；DEFERRED 约 63.7 GB 不下。

**本文件两臂的增量只有两项：**

| # | 文件 | 大小 | 来源 | 备注 |
|---|---|---|---|---|
| W-M1 | `waiIllustriousSDXL_v160.safetensors`（以实际文件名为准；SHA256 见 §1-A，下载后核对） | **约 6.5–6.8 GB（已核实，Civitai JSON 6,775,430 KB）** | **HF 镜像 `onelevelstudio/WAI`**（不要走 Civitai.com；或 civitai.red，需注册 + 18+） | 放 `models/checkpoints/`，与 Animagine/Pony 同目录；VAE 已内置，不用另下 |
| N-M1 | `NoobAI-XL-v1.1.safetensors`（以实际文件名为准） | **7.11 GB（已核实，HF 镜像页）** | **HF `Laxhar/noobai-XL-1.1`**（主仓，打 NFAA 标签，下载当天核对是否需要登录/点通；不行走 Civitai 833294 或 CivArchive 镜像） | 放 `models/checkpoints/`；VAE 已内置，不用另下；**不要下 V-pred 1.0 文件**，除非 N-vpred 探索位要开（见 §3.4），且开之前先报一声 |

**增量总账：**

- 只加 WAI：云端约 25–27 GB + 约 6.5–6.8 GB = **约 32–34 GB**。
- 只加 NoobAI：云端约 25–27 GB + 7.11 GB = **约 32–34 GB**。
- 两臂都加：云端约 25–27 GB + 约 6.5–6.8 GB + 7.11 GB = **约 39–41 GB**（以实际下载页为准，不要把估算当成实测）。
- 不用另下的东西：VAE（两臂都已内置；共用的 `sdxl_vae.safetensors` 335 MB 已在 MUST-A 里）、CLIP-ViT-H、IPAdapter-Plus / Plus-Face / FaceID 文件、InstantID 文件、PuLID 文件、InsightFace `antelopev2`、EVA-CLIP、BiRefNet、ControlNet Union、face_yolov8m.pt——**全部是 SDXL/Illustrious 通用文件，四臂共用同一套，MUST-A/MUST-B 里已经有了，不要重复下。**
- 不要提前下的东西：任何 WAI/NoobAI 专属 LoRA（主底模未定之前不下专属 LoRA；LoRA 血统跟底模绑定，提前下只会占地方）；NoobAI V-pred 1.0 文件（除非 N-vpred 要开）；WAI v17（只认 v16.0，不要追最新版）。
- 200 GB 云盘绰绰有余；Stop/Destroy 的规矩不变（每天只 Stop，绝不 Destroy，直到备份完成）。

---

## 9. 仍未核实（不要当成已定）

1. WAI v16 的准确许可版本（RAIL-M 与 RAIL++-M 说法并存，见限制备忘 §6-2）**未核实**——以具体文件卡片为准；不影响本任务（两者都只禁未成年/非法内容）。
2. WAI 的 CLIP skip：Q5 写默认，2026 两份指南写 2，本文件先按 2 跑（见 §1-A）——**哪个对，由 W1 实测回答**；clip skip 默认对照只在 W1 明显低于预期时才开。
3. WAI 风格分支开多高才不“过渲染”**未核实**——先按 0.5 起步扫，画风维 <85 再按扫表试一档；过渲染是 Q5 引用的合并实验方向性说法，不是 WAI 单底模的实测分。
4. NoobAI V-pred 1.0 的文件大小、CFG rescale 具体数值**未核实**——本文件不测它，只留 N-vpred 探索位；开之前以指南当页为准。
5. NoobAI 上 Illustrious LoRA 到底好不好用，**说法互相矛盾**：Civitai 评论有人说“Illustrious loras work pretty good on NoobAI”，也有人说“LoRA trained on Illustrious applied to NoobAI results in poor quality”——**本文件不测 LoRA 互通**，阶段 2 只在各臂自己底模上训自己的男 LoRA，不跨底模搬 LoRA。
6. “NoobAI 手部失败比同类少约 30%”是 runlocalai 一家横评的说法（Q5 §6-3 同样标注），**不是多家对照实测**——只作排序参考，不作分数承诺。
7. FaceID / InstantID / PuLID 在 WAI/NoobAI 上的表现**未核实**——aiofm 的 ladder 只说 Illustrious 系第一优先是 FaceID，没有 WAI/NoobAI 单底模的实测数；W1/W2/W3、N1/N2/N3 就是为测这个而设的。
8. 两臂上每张跑多久、显存峰值**未核实**——WAI 底模本身有 lilting 的 8GB 卡实测（1024×1024 约 5.6GB 峰值），但加了 IPAdapter/FaceID/ControlNet 之后的两臂峰值是推算（§1-A），精确数云端实测后填表。
9. NoobAI 臂的男 LoRA 训练时间/显存**未核实**——只有该臂单人 + 双人都通过、且用户决定在它上面训时才训，训之前不要承诺时间；训之前先把许可 §III（必须开源）写进汇报。
10. HF 上 `Laxhar/noobai-XL-1.1` 的 NFAA 标签下载时是否需要登录/点通**未核实**——下载当天核对，不行就走 Civitai 833294 或 CivArchive 镜像，不要现猜。
11. 本文件不涉及 Q1 单图 LoRA 是否可行、Q3 云端 Python/Torch、Q4 验收量化的细节——打分表、锚点、关口与底模无关，换底模时同一张表重打、并排比，不要换尺子。

---

## 10. 来源

- 主方案 v2：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-final-plan-v2.md`（§3.1 底模、§3.5 提示词、§5.1–§5.4 测试分组、§7 验收、§8 下载清单）
- Pony 平行方案：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-pony-parallel.md`（格式、对照铁律、换主线、下载增量写法全仿照它）
- Q5 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue5-base-model.md`（§1-C WAI 正方、§2 攻击 C、§4 方言对照表、§5 WAI 升格条件、§6 未核实、§8 来源）
- 限制备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-restrictions-adult.md`（§2.1 WAI 下载门与 HF 镜像、§2.4 Civitai.com/.red、§6-2 WAI 许可版本）
- WAI v16.0 Civitai JSON 原数据（文件名、大小 6,775,430 KB、SHA256、baseModel Illustrious、nsfwLevel 60、下载量 106,351）：https://huggingface.co/Quiho/best-from-civitai/blob/main/waiIllustriousSDXL_v160.json
- WAI 8GB 卡实测（1024×1024 15.8 秒、峰值约 5.6GB、不用 --lowvram、25 步线条更稳、负向原文）：https://lilting.ch/en/articles/comfyui-local-rtx4060-wai-illustrious
- WAI 设置指南（Euler a 25–40 步、CFG 5–7、1216×832、Clip skip 2、VAE 内置、Danbooru 标签写法）：https://aiimagegeneratornsfw.com/wai-nsfw-illustrious-guide-2026/
- Illustrious 通用指南（Euler a 25–30 步、CFG 5–6、1216×832、Clip skip 2、WAI 易上手/NoobAI 标签最广）：https://aiimagegeneratornsfw.com/how-to-use-illustrious-models-nsfw-2026/
- WAI 推荐设置页（20 步、CFG 7、Euler a、VAE 内置）：https://loraai.io/loraai-models/8ba0d39f-d393-4f5c-aa89-89bc2f2c53d3
- NoobAI-XL-1.1 官方 README（底座、CFG 5–6、25–30 步、Euler a、1216×832、官方前缀与负向原文、FAPL + 禁商业化 + 衍生须开源）：https://huggingface.co/Laxhar/noobai-XL-1.1/blob/main/README.md
- NoobAI 2026 指南（Eps 与 V-pred 两分支、Eps 28 步 CFG 5–6、V-pred 须 ModelSamplingDiscrete + zsnr + Euler、CLIP skip 2、VAE 内置）：https://aiimagegeneratornsfw.com/noobai-xl-nsfw-guide-2026/
- NoobAI Civitai 页（833294；V-pred 1.0 须 v-prediction + zsnr、Euler、CFG 4–5、28–35 步）：https://civitai.com/models/833294/noobai-xl-nai-xl?modelVersionId=1165792
- Illustrious/NoobAI 指南（eps 与 v-pred 设置对照、V-pred 须 ModelSamplingDiscrete v_prediction + zsnr true）：https://github.com/ai-wuji/wuji-lobster-legion/blob/HEAD/.claude/skills/comicmaster/references/illustrious-xl-guide.md
- WAI 厚涂 / NoobAI 厚涂方向（WAI 高细节、Animagine 平色、NoobAI 厚涂）：https://civarchive.com/models/3060959?modelVersionId=3483616
- 脸锁 ladder（Pony/Illustrious 第一优先 FaceID；InstantID SDXL 首选；FaceID 0.85 / InstantID 0.8 + ControlNet 0.5）：https://aiofm.info/en/guides/consistent-ai-character
- 叠加配方表（Pony/Illustrious/NoobAI 行：FaceID-Plus-V2 0.30–0.45，PuLID 在风格化底模上采用率低）：https://github.com/cemini23/uncensored-image-gen-wiki/blob/HEAD/wiki/concepts/reference-plus-lora-stacking.md
- 脸锁 VRAM 开销（IP-Adapter +1–2GB、FaceID +2–3GB、InstantID +3–4GB）：https://github.com/harveypekar/plum/blob/HEAD/projects/rp/docs/research-image-generation.md
- SDXL LoRA 不跨血统：https://neverbiasu.github.io/posts/reprints/original-character-lora-sdxl-character-training.html
