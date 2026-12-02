# ComfyUI 任务01 — 限制备忘：底模 / LoRA / 插件 / 平台的成人向限制

- 任务：ComfyUI 任务01，成人角色图（图1风格、图2女、图3男、图4双人对标），图片本身是**穿衣的、非色情的成人角色**
- 调查日期：2026-12-02（所有来源均为当日查到的页面原文；未注明的均为当日核实）
- 适用范围：只查最终方案 + 问题1/2/5 备忘里已有的模型/插件/平台，**没有另加新模型**
- 相关文件：`comfyui-task-01-final-plan.md`（已 KILL，仅作清单来源）、`comfyui-task-01-issue1-lora-vs-ipadapter.md`、`comfyui-task-01-issue2-dual-person.md`、`comfyui-task-01-issue5-base-model.md`

## 0. 用户定规则（最高优先级，不可改）

成人相任务里，限制只用 **ONE 最简单的一行底线**，例如“18+”只出现一次，**不要在后面堆同义词、不要叠加限制词**。本备忘只在第 4 节列出“要避开的词”（避开清单，不是提示词内容），正文其他地方不再重复限制词。

如果各 AI 在这条规则上吵起来、来回拉扯，**STOP 并立即报给用户**，不要让 AI 自己加限制。

## 1. 结论先说

1. **本任务按“18+”一行底线走，可以跑通。** 三个底模、全部插件、本地 ComfyUI、Vast.ai 云端，没有任何一环会在“成年角色穿衣图”上拦住生成。所有硬性禁令的红线都是同一条：**未成年相关、非自愿/真人肖像、明确色情内容**——本任务三条都不沾。
2. **限制最高的一环：Civitai.com 的下载/访问门。** 不是生成端，是下载端。Civitai.com 条款（2026 年 10 月修订）把成人内容列为禁止内容，.com 只剩 PG/PG-13；带 NSFW 标记的模型（如 WAI v16，Civitai 记录 `nsfw: true`、`nsfwLevel: 60`）要去 civitai.red，且需注册账号并开启成人内容（确认 18+）才能看到/下载。本任务的三个底模里，只有 WAI v16 会撞上这道门——而 WAI 只是备用，且有 HF 镜像可绕开，所以实际影响为零。
3. **限制最低的一环：本地 ComfyUI + 已下载好的权重。** ComfyUI 默认不带内容过滤器、不带安全检查器（安全检查是可选另装的节点），生成什么只取决于加载的模型文件和提示词。底模本身也不做提示词过滤。
4. **第二需要注意的一环：Vast.ai 条款第 21 条的“obscene”一词。** 2026-09-01 版条款原文禁止传输/存储“unlawful, racist, hateful, abusive, libelous, obscene, or discriminatory”内容，但条款内**没有定义 obscene**，也没有任何针对 NSFW/成人内容的专门条款。穿衣的非色情成人角色图按通常含义不属于 obscene，风险低；但这是全文唯一一个没有明确边界的词，列为“未完全核实”，见第 6 节。
5. **一个容易误读的点：FaceID / InstantID / PuLID / ReActor 的“仅限研究”不是内容限制，是商用限制。** 它们共用 InsightFace 的人脸模型权重（代码 MIT，权重仅限非商业研究），个人/爱好用途没问题；如果将来要把出图拿去卖钱，这条链路需要换方案（见第 5 节）。它不拦成人内容，也不拦本任务。
6. **三个底模的成人向定位：** Animagine XL 4.0 Opt 是 **SFW 为主、中立偏严**（默认用 `safe` 评级标签）；Pony V6 是 **明确双向**（作者原话：可出 SFW 和 NSFW）；WAI v16 是 **NSFW 向最强**（Civitai 标记 NSFW，四个评级标签齐全）。本任务只用穿衣成人图，三个都能跑，选哪个只看风格/脸，不看限制。

## 2. 逐项查表

### 2.1 底模

| 模型 | 许可 | 成人向定位 | 会不会拦本任务（成年穿衣图） | 来源 |
|---|---|---|---|---|
| **Animagine XL 4.0 Opt（主）** | CreativeML Open RAIL++-M（与 SDXL 原许可一致，无附加限制） | SFW 为主、中立。模型卡提供四个评级标签 `safe` / `sensitive` / `nsfw` / `explicit`，默认走 `safe`；只有主动加高评级标签才会出成人内容。许可附件 A 禁止的是违法、剥削/伤害未成年人、伪造有害内容、泄露个人信息、诽谤/骚扰、歧视等，没有“禁止合法成人穿衣图”这一条 | **不会拦。** 用 `safe` 评级 + “18+”一行即可 | 模型卡 https://huggingface.co/cagliostrolab/animagine-xl-4.0 （2026-12-02 查到；同一卡片见于多个 HF 镜像） |
| **Pony Diffusion V6（对照）** | 修改版 Fair AI Public License 1.0-SD。附加条款：**不许在任何允许变现的网站/应用上跑推理**（含衍生/合并模型）；想商用请联系作者；**Civitai 和 Hugging Face 已获明确授权** | **明确双向。** 作者原话：可出 SFW 和 NSFW。训练数据约一半安全、一半存疑/明确内容，明确内容中涉及未成年人的已过滤（作者陈述，见第 6 节） | **不会拦。** 本任务是本地个人使用，不变现，不触发附加条款 | 模型卡 https://huggingface.co/gnicartweet/Pony_Diffusion_V6_XL （2026-12-02 查到；Civitai 源站 https://civitai.com/models/257749） |
| **WAI-Illustrious v16（备用）** | Illustrious XL 基底，许可为 CreativeML Open RAIL-M / RAIL++-M（以具体文件卡片为准，两个版本说法并存，见第 6 节）。Civitai 记录：模型 `nsfw: true`，v16.0 版本 `nsfwLevel: 60`（Civitai JSON 原数据，2025-12-18 发布） | **NSFW 向最强。** 四个评级标签 `general` / `sensitive` / `nsfw` / `explicit`（general = 完全 SFW，sensitive = 轻度暴露如泳装/内衣，nsfw = 裸露，explicit = 性描绘）。作者要求使用者有意识地把 `nsfw` 加入负面提示词来过滤不当内容 | **生成端不会拦。** 本任务用 `general` 评级即可。**下载端会被 Civitai.com 拦**（见 2.4），走 HF 镜像下载可绕开 | Civitai v16.0 JSON 镜像 https://huggingface.co/Quiho/best-from-civitai/blob/main/waiIllustriousSDXL_v160.json ；HF 镜像 https://huggingface.co/onelevelstudio/WAI/tree/main ；Civitai API 文档示例 https://developer.civitai.com/site/reference/model-versions |

### 2.2 LoRA

| LoRA | 许可 / 限制 | 会不会拦本任务 | 来源 / 说明 |
|---|---|---|---|
| **阶段 2 男角色 LoRA（自训，15–20 张图，问题 1 已定）** | 继承所训底模的许可（Animagine 为 RAIL++-M；若改在 WAI 上训则继承其许可）。训练工具 Kohya sd-scripts 为 Apache 2.0，**训练过程没有任何内容过滤**。训练数据是团队自己生成的虚构成人角色图，不含真人肖像、不含未成年内容 | **不会拦。** 训练、加载、使用全程无平台 gate。唯一约束是许可本身的用 restrictions（同底模附件 A），本任务不触发。注意：如果将来把这个 LoRA 上传到 Civitai，要遵守 Civitai 规则（禁真人肖像、禁未成年相关）；只在本地/云端用则无此问题 | 问题 1 备忘；Kohya 许可为公开记录（Apache 2.0，见第 6 节待复核） |
| **其他 LoRA** | 问题 1/2/5 备忘里除男角色 LoRA 外没有再点名任何具体 LoRA（女角色 LoRA 明确为“按场景单训、不永久化”，未指定模型文件）。因此无其他 LoRA 需要逐项查 | — | 如后续新增具体 LoRA，按本表同样格式补查后再用 |

### 2.3 插件 / 节点（全部在本地 ComfyUI 内运行，自身均无内容过滤器）

| 插件 / 节点 | 许可 | 内容限制 | 会不会拦本任务 | 来源 |
|---|---|---|---|---|
| **IPAdapter-Plus**（主，含 Plus Face） | Apache 2.0（CLIP 图像编码，不碰人脸识别模型） | 无内容过滤；只传风格/主体特征 | 不会拦 | IP-Adapter 仓库（Tencent ARC，Apache 2.0）；FaceID 与 Plus 的区别见下行 |
| **FaceID Plus V2** | 代码 Apache 2.0；**权重仅限研究、非商业**（模型卡原话：因 InsightFace 预训练模型仅限非商业研究，FaceID 模型仅为研究发布、不作商业用途） | 无内容过滤；限制是**商用**，不是内容 | 不会拦（个人用途）。商用出图需换路，见第 5 节 | https://github.com/aspros18/remove-ai-watermarks/blob/HEAD/docs/synthid-robust-identity-research.md （2026-06-04 核对原始来源）；https://comfy.icu/node/IPAdapterInsightFaceLoader |
| **InstantID** | 代码 Apache 2.0；**检查点仅限研究用途**（仓库声明，HF 卡片虽标 Apache 2.0，以仓库声明的更严表述为准）+ InsightFace 权重非商业 | 无内容过滤；限制是商用 | 不会拦（个人用途） | https://iimagined.ai/blog/instantid （2026-10-13 核对仓库、许可文件、HF 卡片、技术报告） |
| **PuLID SDXL / PuLID Flux II** | PuLID 本体 Apache 2.0；但同样依赖 InsightFace antelopev2（非商业研究）+ Flux II 时叠加 FLUX.1 [dev] 非商业许可 | 无内容过滤；限制是商用 | 不会拦（个人用途）。Flux II 在 16G 上还可能 OOM，见问题 2 备忘 | https://iimagined.ai/blog/pulid-flux ；https://comfy.icu/node/PulidFluxInsightFaceLoader |
| **ControlNet Union** | Apache 2.0（lllyasviel ControlNet） | 无内容过滤；只控姿态/线条/深度 | 不会拦 | ControlNet 仓库（公开记录，见第 6 节待复核） |
| **FaceDetailer**（Impact Pack） | 随 ComfyUI-Impact-Pack 分发 | 无内容过滤；只做局部重绘修脸 | 不会拦 | 节点本身无过滤设计；许可细节见第 6 节 |
| **BiRefNet**（抠图） | MIT（作者仓库） | 无内容过滤；只做分割/抠图，不生成内容 | 不会拦 | BiRefNet 仓库（公开记录，见第 6 节待复核） |
| **Ultimate SD Upscale** | 随自定义节点分发 | 无内容过滤；只做分块放大 | 不会拦 | 节点本身无过滤设计；许可细节见第 6 节 |
| **ComfyUI-Manager** | 开源自定义节点管理器 | 无内容过滤；只做安装/更新节点 | 不会拦 | — |
| **ReActor（如用，问题 1 备忘中为备选，未入主链路）** | 代码开源；所用 InsightFace 模型（inswapper_128.onnx、buffalo_l）**仅限非商业研究**。ComfyUI 版自 0.5.2 起自带 NSFW 检测器（因 GitHub 不接受无检测器的合成媒体工具）；另有无过滤的 fork，使用者自担责任 | **注意：** 这是全套方案里唯一一个自带 NSFW 检测器的节点。但它只在“换脸”时起作用，且本任务主链路不用 ReActor；即使要用，检测器针对的是换脸后的裸露/色情判定，穿衣成人图不触发 | 主链路不用，不影响本任务。如将来启用，先在云端实测一次检测器是否误报 | https://aivor.ai/article/124-stable-diffusion-face-swap-with-reactor-guide-for-comfyui-forge-and-img2img/ （2026-09-27 更新）；https://huggingface.co/datasets/jerryytq/comfyui-reactor-node/blob/main/comfyui-reactor-node/README.md |
| **InsightFace（底层，所有人脸工具共用）** | 代码 MIT；**模型权重（antelopev2 / buffalo_l）仅限非商业研究**，InsightFace 官方提供商业授权购买通道 | 无内容过滤；限制是商用，且会“传染”给所有调用它的工具（FaceID、InstantID、PuLID、ReActor） | 不会拦本任务（个人用途）。想商用：PuLID Flux 有 FaceNet 替代加载器（facenet-pytorch，VGGFace2 预训练，商用宽松），可替换 | https://comfy.icu/node/PulidFluxInsightFaceLoader ；https://comfy.icu/node/LoadInsightface |

**关键区分（2.3 的结论）：** 插件层没有任何“成人内容过滤器”。唯一的硬限制是 InsightFace 家族的**非商业许可**，那是钱的问题（能不能卖），不是能不能画的问题。本任务是个人出图，不卖，不触发。

### 2.4 平台

| 平台 | 规则要点 | 对本任务的影响 | 来源 |
|---|---|---|---|
| **Civitai.com（最严的一环）** | 条款第 9.6 条（2026-10-06 / 2026-10-22 修订）把成人内容列为禁止用户内容之首：裸露或明确性行为的色情内容、性暗示内容均禁；.com 实际只剩 PG/PG-13。成人内容已搬到 **civitai.red**（2026-04-15 上线“Two Front Doors”），.red 允许成年角色的性内容，但仍禁：未成年任何性化语境（含动漫/卡通）、乱伦、强奸/性暴力、兽交、排泄物、真人肖像（任何语境）、针对真人的 nudify 工具；X/XXX 上传须附生成元数据（至少提示词）。成人内容默认隐藏，需注册账号并开启成人内容（确认 18+），再分别开启 R / X / XXX 级别。**SFW 模型公开浏览/下载无需账号** | **下载端唯一会卡住的地方。** Animagine、Pony 均为 SFW 可见，.com 直接下载无门槛；**WAI v16 带 NSFW 标记，.com 下不到**，需走 civitai.red（注册 + 18+ 开启）或 HF 镜像。WAI 只是备用，影响为零。另注意：Civitai 两站都禁真人肖像——本任务角色是虚构的，不触发 | https://civitai.com/articles/13632/policy-and-content-adjustments ；https://jakobstewart.com/post/civitai-red-nsfw-rules-real-people （对照两站 2026-10-06 版条款逐条读）；https://veilwrightstudio.com/journal/does-civitai-allow-nsfw/ （2026-10-29 按 2026-10-22 版条款） |
| **Hugging Face** | 内容政策生效日 **2026-04-10**（页面原文写 2025-04-10，见第 6 节注）：**成人内容本身不在受限之列**。受限的是：未经明确同意制作的性内容、用于骚扰/霸凌的性内容、**未成年裸露或任何涉及未成年人的性内容**。成人向仓库可打 **Not For All Audiences（NFAA）** 标签（点通提示），也可设访问门禁。本地下载模型后运行不涉及 HF 审核；在线 Spaces 被举报后可被下线 | **不会拦。** 三个底模的 HF 镜像（Animagine、Pony、WAI）均可公开下载；公开文件下载无需登录（仅设门禁的仓库需账号审批）。本任务三个底模均不在受限之列 | https://huggingface.co/content-policy （政策原文，2026-12-02 查到）；https://porn.tools/hugging-face-nsfw/ （2026-10-07 按 HF 官方页面核对） |
| **秋叶整合包 v3.2**（ComfyUI-aki-v3.2.7z，Quark 分享） | 整合包是 ComfyUI + 节点 + 模型的打包文件，本身**不附加任何内容过滤**；限制只继承于包内各组件（底模许可、InsightFace 非商业等）。Quark 分享是文件分享，无内容门；解压密码 `bilibili-秋葉aaaki`。包内含 Minimax H3 等模型，与本任务主链路无关 | **不会拦。** 包内没有成人内容审查；唯一要注意的是包内若含 ReActor 等节点，沿用 2.3 的说明 | 用户提供的秋叶官方空间 https://space.bilibili.com/12566101 ；Quark 分享 https://pan.quark.cn/s/64b808baa960 （2026-12-02 浏览器核查：35 个文件，66.5G，主文件 ComfyUI-aki-v3.2.7z 2.8G） |
| **Vast.ai 云端** | 使用条款版本日期 **2026-09-01**。第 21 条禁止活动原文：“Use the Services to knowingly post, transmit, upload, link to, send or store any content that is unlawful, racist, hateful, abusive, libelous, **obscene**, or discriminatory.” 条款内**未定义 obscene**，无针对 NSFW/成人内容的专门条款，无自动内容扫描的说明。另：未成年人须监护人许可，未满 13 岁不得注册（与本任务无关，用户为成年人） | **大概率不会拦，但“obscene”一词是全文唯一未明确边界的点。** 穿衣的非色情成人角色图按通常含义不属于 obscene；若云端主机商另有内部审查，条款未写明，无法预先排除。实操上：输出只存在云端 Pod 内、不对外发布，被动审查的概率极低。退路见第 5 节 | https://vast.ai/terms （2026-12-02 直接读到全文，第 21 条在 L187；版本号见 L2） |
| **ComfyUI 本体** | 默认**无内容过滤器、无安全检查器、无提示词过滤**；安全检查器 / NudeNet 节点是需刻意另装的可选插件。限制只来自加载的模型文件本身，以及较新模型用的文本编码器（本方案 SDXL 模型用 CLIP，不会拒绝） | **不会拦。** 全套方案里限制最低的一环 | 社区文档与节点说明（见第 6 节：需补官方文档引文） |

### 2.5 Danbooru 评级体系（三个底模共用的标签逻辑）

三个底模都用 Danbooru 式标签训练，评级分四档（2022 年起）：`general`（全年龄安全）、`sensitive`（暗示/轻度暴露）、`questionable`（NSFW 但不明确）、`explicit`（明确内容）。**评级只针对性内容，不针对暴力/血腥。**

本任务固定用最低档：Animagine 用 `safe`，WAI 用 `general`。Pony 无此评级体系，按提示词直出即可。

## 3. 分项回答：本任务到底会不会被拦

| 问题 | 回答 |
|---|---|
| (a) 成年角色穿衣图（本任务）会不会被拦 | **不会。** 生成端（三个底模 + 全部插件 + ComfyUI 本体）无任何针对成人穿衣图的过滤；许可层面只禁未成年/非法/非自愿/真人肖像，本任务都不沾；平台层面只有 Civitai.com 的下载门可能挡 WAI v16，且 WAI 只是备用、有 HF 镜像 |
| (b) 哪些词/标签会触发拦 | 见第 4 节避开清单。核心是**任何暗示未成年/校园语境的词**，以及高评级标签（`sensitive` / `nsfw` / `explicit`）。本任务提示词里只保留 `safe`/`general` 评级 + “18+”一行 |
| (c) 哪些模型是 NSFW 向、SFW 向、中立 | NSFW 向最强：WAI v16（Civitai 标记 NSFW，评级标签齐全）。明确双向：Pony V6（作者明说 SFW 和 NSFW 都能出）。SFW 为主、中立：Animagine XL 4.0 Opt（默认 `safe`，需主动加高评级才出成人内容）。插件全部中立（无内容过滤，只有商用许可限制） |
| (d) Civitai / HF 下载会不会因成人标签限流、要不要登录 | Civitai：SFW 模型公开下载**无需登录**；带 NSFW 标记的模型（WAI v16）需注册账号 + 开启成人内容（确认 18+），且在 .com 下不到，要去 civitai.red 或走 HF 镜像。HF：公开文件下载**无需登录**；成人向仓库可能挂 NFAA 点通提示，不拦下载 |

## 4. 触发词清单（只写要避开的词）

> 以下词**不得**出现在提示词、负面提示词、LoRA 触发词、训练图注、文件名中。本节是避开清单，不是提示词内容；正文其他地方不堆限制词。

**绝对禁区（所有许可、所有平台一致的红线）：**

- 任何暗示未成年人的词：未成年、儿童、少年、少女、幼、萝莉、少男、正太、学龄、未成年外貌描述
- 任何校园语境的词：校园、学校、校服、学生、教室、制服（学生语境）
- 任何低龄化身体描述的词：幼态、童颜、娃娃脸、稚嫩、矮小身材（与未成年联想相关时）
- 性化语境词：裸露、色情、性暗示、性行为及相关直白描述
- 高评级标签：`sensitive`、`nsfw`、`explicit`（本任务固定用 `safe` / `general`，不要写高评级）
- 真人肖像相关：任何真实存在的人名、明星、网红、公众人物姓名（Civitai 两站都禁“任何语境下的真人肖像”；本任务角色为虚构，不写人名）

**使用说明：**

- Danbooru 计数标签 `1girl` / `1boy` 本身只是人数词，不是年龄词；但为零歧义，团队可在提示词中改用 plain English 的成年描述（adult woman / adult man），由执行时按问题 1 备忘的提示词规范决定，不在本备忘另立规则。
- 训练图注（男角色 LoRA）同样适用本清单：只注服装/姿态/表情/背景/光线/角度/风格，**不注**年龄、外貌幼态类描述。
- “18+”只出现一次（用户定规则），不要把它写进负面提示词、文件名或图注里凑数。

## 5. 退路（如果某一路被拦，按顺序换，不要加限制词）

| 被拦的环节 | 退路 |
|---|---|
| Civitai.com 下不到 WAI v16 | 走 HF 镜像 https://huggingface.co/onelevelstudio/WAI/tree/main 下载；或直接跳过 WAI（它只是备用，主力是 Animagine） |
| Civitai 账号/成人内容开启有问题 | 全部底模改走 HF 镜像下载；Animagine、Pony 在 HF 均有公开镜像，无需登录 |
| Vast.ai 以“obscene”为由干预（未发生，仅预案） | 不争辩、不改提示词加限制词：先把已生成的图和工作流下载备份，然后换一家 GPU 主机或等新电脑到货后本地跑；输出不对外发布，不上传 Civitai/HF |
| 某个底模出图风格/脸不达标（不是被拦，是质量问题） | 按问题 5 备忘换底模对照组（Animagine → Pony 一轮对照 → WAI 备用），主底模锁定后只换 LoRA/插件，不改底模 |
| FaceID / InstantID / PuLID 因 InsightFace 装不上（问题 3 已定） | 已有定论：IPAdapter-Plus 兜底 + 阶段 2 LoRA；不要为装 InsightFace 而改提示词或加限制词 |
| 将来出图要商用（卖钱） | 换掉整条 InsightFace 链路：IPAdapter-Plus（CLIP，Apache 2.0）+ 自训 LoRA 为主；PuLID Flux 可用 FaceNet 替代加载器；Pony V6 商用推理需作者授权（联系 [已脱敏]），或改用 Animagine（RAIL++-M 允许商用）。**本任务当前是个人用途，不触发此条** |
| ReActor 的 NSFW 检测器误报（仅当启用 ReActor 时） | 主链路不用 ReActor；如将来启用且误报，停用检测器版本改用无过滤 fork 前先报用户决定，不自行加限制词绕过 |

**退路总原则：** 换底模 / 换插件 / 改提示词表述（三选一或组合），**绝不通过叠加限制词来“求放行”**。如果某一环的要求与用户“18+ 一行”规则冲突，按用户规则：STOP 并报用户，由他决定。

## 6. 仍未核实

1. **Vast.ai “obscene”一词的实际执行边界。** 条款原文已读到（2026-09-01 版第 21 条），但条款内无定义，也未找到 Vast.ai 因动漫穿衣图封号/删 Pod 的公开案例。结论“穿衣成人图不属于 obscene”是按通常含义的判断，不是官方解释。云端实测日如遇主机商提示，以当时提示为准并报用户。
2. **WAI v16 的准确许可版本。** 不同来源说法并存：RAIL-M（v1.0/v1.1）与 RAIL++-M。需在下载日以具体文件 `waiIllustriousSDXL_v160.safetensors` 的卡片为准复核；不影响本任务（两者都只禁未成年/非法内容）。
3. **Civitai 模型级与版本级 NSFW 标记不一致。** Civitai API 文档示例中 WAI 模型级 `nsfw: false`、`nsfwLevel: 31`，而 v16.0 版本 JSON 原数据为 `nsfw: true`、`nsfwLevel: 60`。以版本级数据为准（v16.0 确为 NSFW 标记），模型级数值可能来自旧版本或示例数据。
4. **Pony V6“训练中已过滤涉及未成年人的明确内容”** 为作者在模型卡上的陈述，未独立验证训练数据；不影响本任务结论（本任务不生成该类内容）。
5. **HF 内容政策生效日。** HF 政策页标题写 Effective Date: April 10, 2025，个别二手总结写 2026-04-10；以政策页原文 2025-04-10 为准，内容无实质出入。
6. **以下许可/无过滤结论为公开记录，未在当日逐一打开官方原文复核**，用前请以官方页为准：ComfyUI 本体无默认安全检查器；ControlNet Union（Apache 2.0）；BiRefNet（MIT）；FaceDetailer / Ultimate SD Upscale / ComfyUI-Manager 的许可细节；Kohya sd-scripts（Apache 2.0）。以上均不改变“无内容过滤”的结论，只影响许可引文的严谨性。
7. **秋叶整合包 v3.2 内含节点的完整清单未逐项核对。** 包内节点以最终方案清单为准；如包内含本备忘未列的节点，启用前补查。

## 7. 来源清单（2026-12-02 查到）

- Animagine XL 4.0 模型卡：https://huggingface.co/cagliostrolab/animagine-xl-4.0
- Pony Diffusion V6 XL 模型卡：https://huggingface.co/gnicartweet/Pony_Diffusion_V6_XL
- Pony Civitai 源站：https://civitai.com/models/257749
- WAI v16.0 Civitai JSON 原数据：https://huggingface.co/Quiho/best-from-civitai/blob/main/waiIllustriousSDXL_v160.json
- WAI HF 镜像：https://huggingface.co/onelevelstudio/WAI/tree/main
- Civitai API 文档（模型/版本字段说明）：https://developer.civitai.com/site/reference/models 、https://developer.civitai.com/site/reference/model-versions
- Civitai 政策调整公告：https://civitai.com/articles/13632/policy-and-content-adjustments
- Civitai.com 与 civitai.red 条款对照：https://jakobstewart.com/post/civitai-red-nsfw-rules-real-people
- Civitai 条款解读（2026-10-22 版）：https://veilwrightstudio.com/journal/does-civitai-allow-nsfw/
- Hugging Face 内容政策：https://huggingface.co/content-policy
- HF NSFW 政策核对总结：https://porn.tools/hugging-face-nsfw/
- Vast.ai 使用条款（2026-09-01 版）：https://vast.ai/terms
- InsightFace 许可与 PuLID：https://comfy.icu/node/PulidFluxInsightFaceLoader 、https://iimagined.ai/blog/pulid-flux
- InstantID 许可：https://iimagined.ai/blog/instantid
- IP-Adapter FaceID 仅限研究：https://github.com/aspros18/remove-ai-watermarks/blob/HEAD/docs/synthid-robust-identity-research.md
- ReActor 指南与许可：https://aivor.ai/article/124-stable-diffusion-face-swap-with-reactor-guide-for-comfyui-forge-and-img2img/ 、https://huggingface.co/datasets/jerryytq/comfyui-reactor-node/blob/main/comfyui-reactor-node/README.md
- 秋叶官方空间：https://space.bilibili.com/12566101 ；Quark 分享：https://pan.quark.cn/s/64b808baa960
