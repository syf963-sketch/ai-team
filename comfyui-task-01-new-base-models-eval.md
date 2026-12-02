# ComfyUI 任务 01 — 新底模评估报告（5 个候选，文字评估）

- 日期：2026-12-02（温哥华）
- 范围：只做文字评估，未下载、未上机生成。
- 已评估/进行中、本报告不重做：Animagine XL 4.0 Opt（方案一，已实测出图）、Pony Diffusion V6 XL（方案二，正在跑）、WAI-Illustrious v16.0 与 NoobAI-XL 1.1（已有平行评估文件 `comfyui-task-01-wai-noobai-parallel.md`）。

## 评估基准（本任务的尺子）

| 项 | 锁定值 |
|---|---|
| 目标画风 | 与图 1 同系列：动漫/插画风、干净厚涂、细节密、国风宫廷题材 |
| 尺寸 | 1216×832 横版锁定 |
| 锁脸链路 | 现有 4 条路线全是 SDXL 生态插件：IPAdapter FaceID Plus v2 / FaceID / InstantID / PuLID；单张参考图锁脸 |
| 脸验收线 | insightface 相似度 ≥80 硬线；脸须好看、不变形 |
| 硬件 | RTX 5070 Ti 16GB（云端现机，之后本地同卡） |
| 环境 | ComfyUI 0.46/0.47 系 |

**先说清一个贯穿全篇的事实**：4 条现有锁脸路线是 SDXL 架构专属的。换到任何非 SDXL 架构（Qwen、Krea、FLUX），这 4 条路线都不能直接搬过去，必须改用该架构自己的角色一致性方案——这是下面每个候选的决定性问题。

---

## 1. Qwen-Image 2.1 Turbo（阿里 Qwen 团队）

| 项 | 内容 |
|---|---|
| 架构/来源 | 7B 单流 DiT（32 层），生成+编辑一体；Qwen-Image 2.1（2026-09-20）的官方蒸馏加速版，2026-10-09 发布。HF：`Qwen/Qwen-Image-2.1-Turbo` |
| 大小 | 完整下载约 32GB（大头是 Qwen3-VL 8B 文本编码器）；Comfy-Org 重打包：INT8 convrot 主干仅 6.8GB，另有 BF16、蒸馏 LoRA 三种形态 |
| 许可证 | **Qwen Research License——仅限研究/评估，商用须另向通义实验室取得授权**。这是硬伤，见结论 |
| 步数/速度 | 官方 8 步、CFG=1（采样表内置，改步数不生效）；多参考编辑在 RTX 4090 实测约 10–13 秒/张（来源：Stable Diffusion Art 教程） |

**ComfyUI 支持**：官方级。ComfyUI 核心 0.37.0（2026-09-21）起内置支持 2.1，Turbo 发布当日 Comfy-Org 同步上架重打包权重与官方模板工作流；我们现用的 0.46/0.47 系在版本线上高于 0.37，支持没有障碍。

**锁脸兼容性（重点）**：4 条 SDXL 路线**全部不能用**（异架构）。它自己的方案是**原生多参考编辑**：`TextEncodeQwenImage21` 节点可接入最多 10 张（节点上限 16 槽）参考图，官方明确把「人物身份保持」列为 2.1 的改进项（来源：Comfy-Org 官方文档、Musetta 的 ComfyUI 月度综述）。这条路是「编辑式保脸」，不是 FaceID 式特征注入：优点是零插件、官方维护；缺点是**没有任何公开实测证明它对动漫画风的脸能达到 insightface 80 线**——官方与教程的身份保持演示都是真人照片。动漫脸的 insightface 分数本来就比真人难拿（本任务方案一正在实测这个天花板），Qwen 这条路在动漫脸上的实际分数**未核实**，只能上机测了才知道。

**动漫风贴合**：底模默认偏写实。创作者实测（CivArchive 57 图风格 LoRA 对照实验）：Qwen Image 2.1 不点明动漫语域时出图偏照片感，提示词里写明媒介后动漫提示能接住风格；风格 LoRA 训练到 2000 步后风格成立。也就是说：**裸模直出干净厚涂国风动漫没有证据，靠提示词点名+可能要配风格 LoRA**。

**16GB 显存**：可行但要挑文件——用 INT8 主干（6.8GB）+ 编码器量化版，BF16 全套（主干约 14GB+编码器）塞不下。1216×832 不是它的原生 2K 尺寸，属非推荐桶位附近，质量影响未核实。

**结论**：**仅备用，且被许可证卡住**——原生多参考保脸是真本事、速度也快，但 Qwen Research License 非商用这一条与用户在意商用的要求直接冲突；动漫脸 80 线又无任何实测背书。除非先解决授权问题，不排队。

来源：[HF 模型卡转述与许可分析（mer.vin）](https://mer.vin/news/qwen-image-2-1-turbo-8-step-open-weight-image-generation/)、[Comfy-Org 官方教程](https://github.com/Comfy-Org/docs/blob/main/tutorials/image/qwen/qwen-image-2-1.mdx)、[ComfyUI 2026-10 综述（Musetta）](https://musetta.ai/blog/comfyui-news-october-2026)、[Stable Diffusion Art 实测教程](https://stable-diffusion-art.com/qwen-image-2-1/)、[CivArchive 四底模风格 LoRA 对照](https://civarchive.com/articles/38060/one-57-image-style-set-on-four-bases-anima-moss-image-krea-2-and-qwen-image-2-1)

---

## 2. Krea 2 Turbo（Krea）

| 项 | 内容 |
|---|---|
| 架构/来源 | 12.9B 单流 DiT（28 块）从零训练，文本编码器 Qwen3-VL 4B，VAE 用 Qwen-Image 的；2026-06-22 开放权重（与 RAW 版同日），Turbo 为 8 步蒸馏版。HF：`krea/Krea-2-Turbo`（需同意许可后下载） |
| 大小 | BF16 主干 24GB + 编码器 8.3GB ≈ 33GB；Comfy-Org 重打包有 fp8_scaled 版；社区 GGUF Q5_1 约 9.9GB、Q8_0 约 13.6GB |
| 许可证 | **Krea 2 Community License：年收入 100 万美元以下可商用，以上须企业授权**（另有内容安全方面的附加条件，以官方许可原文为准） |
| 步数/速度 | 8 步、CFG=1（或 CFG 0 蒸馏）；官方 API 基准约 2 秒/张（Artificial Analysis，托管环境）；5070 Ti 本地实测数未核实 |

**ComfyUI 支持**：可用但属「新架构追赶中」。Comfy-Org 已上架官方重打包权重（`Comfy-Org/Krea-2`，fp8_scaled）与官方模板；GGUF 路线需要 molbal 的 ComfyUI-GGUF 分叉（原版 city96 不支持），且要求 ComfyUI 核心已注册 krea2 架构——近期版本已注册，我们的 0.46/0.47 系大概率可用，但**最低版本要求未核实**，上机前要先验一遍能不能加载。

**锁脸兼容性（重点）**：4 条 SDXL 路线**全部不能用**；Krea 2 自己的开放权重目前只有文生图——**没有官方参考图生图/编辑版，没有 PuLID/IPAdapter 类脸部适配器，社区也没有成熟替代品（未发现）**。Krea 网页产品里的风格参考功能不等于开放权重具备单图锁脸。对本任务来说这条链路是断的：就算画风再好，锁不住脸就是锁不住。

**动漫风贴合**：官方定位是「美学多样性」，偏写实与欧美插画。创作者实测（Medium 39 提示词横评）给它的动漫/漫画项打 **2/5**，写实 5/5；CivArchive 的风格 LoRA 实验里 Krea 2（RAW）能吃下风格 LoRA，但那是训练后的结果，裸模动漫不是它的强项。对「干净厚涂国风动漫」这个具体方向，证据是负面的。

**16GB 显存**：紧。BF16 全套 33GB 不可能整载；必须用 fp8_scaled 主干或 GGUF Q5/Q8 + fp8 编码器并开部分卸载，能跑但没有余量。

**结论**：**直接出局**——不是画质问题，是锁脸链路不存在：无官方参考图能力、无脸部适配器生态，本任务的第一需求（单图锁脸到 80）在这个架构上目前无路可走。

来源：[Krea 2 规格与许可（Overchat）](https://overchat.ai/models/krea-2-turbo)、[创作者 39 提示词实测（Medium）](https://medium.com/@iamsupcat/krea-2-turbo-on-a-macbook-39-prompts-other-models-failed-redrawn-image-model-study-11-a5903021f370)、[GGUF 仓库的 ComfyUI 支持说明](https://huggingface.co/molbal/krea2-gguf)、[开放权重与许可说明（HaiAi）](https://www.haiai123.com/en/tool/1605-krea-2)

---

## 3. FLUX.2 Klein 4B（Distilled 蒸馏版，Black Forest Labs）

| 项 | 内容 |
|---|---|
| 架构/来源 | 4B 整流流（rectified flow）Transformer，生成+编辑统一架构，文本编码走 Qwen3 系；FLUX.2 [klein] 家族 2026-01-15 发布，4B 蒸馏版为 4 步出图。HF：`black-forest-labs/FLUX.2-klein-4B` |
| 大小 | 官方口径整机约 13GB 显存可跑（RTX 3090/4070 级）；另有 GGUF 量化版更小 |
| 许可证 | **Apache 2.0——完全开放，可商用、可改、可再分发**。5 个候选里许可最干净的一个（注意：同族 9B 版是非商用许可，别拿错） |
| 步数/速度 | 蒸馏 4 步、guidance 1.0；官方称消费级卡亚秒级生成/编辑（托管与高端卡数据），5070 Ti 在 1216×832 的本地实测未核实，但量级上是本批最快 |

**ComfyUI 支持**：官方级。BFL 与 Comfy-Org 同步提供 ComfyUI 工作流（文生图+单/多参考编辑模板），Diffusers 也有 `Flux2KleinPipeline`。我们的 0.46/0.47 系使用无障碍（FLUX.2 主线 2025-11 已进 ComfyUI 核心，klein 随后跟进；具体最低版本未逐字核实）。

**锁脸兼容性（重点）**：4 条 SDXL 路线**全部不能用**；FLUX.1 时代的 PuLID-FLUX 也不兼容 FLUX.2 架构（社区有「PuLID-FLUX II」的说法，未见官方仓库核实，按未核实处理）。它自己的方案是**原生多参考编辑**，与 Qwen 同类但更偏「编辑保真」：第三方对比实测（Lumenfall 竞技场）中，Klein 4B 在人物+车辆双图合成、给人物加头发等编辑题上被判「出色地保持了人物身份与发型服装」，身份保持是它被反复验证的强项；学术评测（KINESYS 项目页）也把它的身份保持列在开源编辑器前列。**但这些证据全是真人照片域**；动漫脸走编辑式保脸能否过 insightface 80 线，同样**没有公开实测**，且蒸馏 4 步版对细节的取舍比大模型更激进，动漫脸的五官锐度是风险点。

**动漫风贴合**：FLUX 系底色是写实，但 Klein 并非不能画动漫：VTracer 的实测里它能出 1990 年代少女漫画风的 cel  shading（平涂、腮红、线条干净），中文提示词可直读（Qwen3 编码器）。不过「干净厚涂、细节密的国风宫廷」恰好是 FLUX 家族相对 SDXL 微调系（Animagine/WAI）的传统弱项区——细节密度与厚涂质感大概率不如方案一/三的专用微调，这一点只能靠上机同图对比定罪或洗清。

**16GB 显存**：5 个里最宽松——约 13GB 整机占用，1216×832 无压力，还有余量叠工作流其他节点。

**结论**：**值得排队实测（本批第一优先）**——许可是 Apache 2.0 无后顾之忧、速度最快、显存最省、原生多参考保脸有真人域的硬证据；唯一悬念是动漫脸 80 线与厚涂质感，这正是「排队实测」要回答的问题，文字评估替代不了。

来源：[HF 官方模型卡](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)、[BFL 官方 GitHub（版本与许可表）](https://github.com/black-forest-labs/flux2)、[Lumenfall 编辑身份保持对比](https://lumenfall.ai/arena/compare/flux.2-klein-4b/gemini-2.5-flash-image)、[VTracer 动漫/矢量风实测](https://vtracer.app/kb/flux-vector-art)

---

## 4. FLUX.1-dev FP8（Kijai 版）

| 项 | 内容 |
|---|---|
| 架构/来源 | FLUX.1-dev 本体是 BFL 的 12B 整流流 Transformer（2024-08）；Kijai 版是社区 FP8 量化重打包（float8_e4m3fn / e5m2 两档），HF：`Kijai/flux-fp8`，已成社区事实标准（约 7 万下载） |
| 大小 | 量化主干约 11.9GB（BF16 原版约 24GB）；另需 T5-XXL 编码器（fp8 版约 4.6GB）+ CLIP-L + VAE |
| 许可证 | **随 FLUX.1-dev 本体：FLUX.1-dev Non-Commercial License——非商用，商用须向 BFL 单独购买授权**。Kijai 的量化不改变许可（个别转载页标注 Apache 2.0 是错的，以 BFL 官方模型卡为准） |
| 步数/速度 | 非蒸馏，常规 20–28 步、CFG 约 3.5；5070 Ti 上 1216×832 单张耗时未见公开实测，按 FP8 的一般水平估算为本批最慢一档（估算，未核实） |

**ComfyUI 支持**：最成熟的一档。ComfyUI 核心原生支持 FLUX.1 已久，Kijai FP8 文件是拖放即用的标准件，我们现用版本无任何障碍。

**锁脸兼容性（重点）**：4 条 SDXL 路线仍**不能直接用**（InstantID、SDXL 版 FaceID/PuLID 都是 SDXL 专属），但 FLUX.1 是非 SDXL 里**唯一有成熟自有脸锁生态**的：**PuLID-FLUX**（v0.9.1，ByteDance PuLID 的 FLUX 移植，ComfyUI 有专用节点包）、InstantX 的 **IP-Adapter FLUX**、以及腾讯 **InstantCharacter**（Apache 2.0，专为 FLUX.1-dev 做单图角色一致性，创作者评测中在动漫/手绘风上也有可用表现）。也就是说链路要重搭，但材料齐全、社区验证多。代价在显存：PuLID-FLUX 走 fp8+卸载的实测占用约 17GB（来源：2026 角色一致性生产指南），在 16GB 卡上会溢出到内存、能跑但慢；InstantCharacter 同样偏吃显存。这是它上机前必须先算清的一笔账。

**动漫风贴合**：FLUX.1-dev 裸模偏写实/半写实，动漫不是原生强项；社区有大量动漫 LoRA 与微调可补，但裸模对「图 1 式干净厚涂国风」的贴合度，预期低于 SDXL 的动漫专用微调系。优势在构图、光影与提示词服从度。

**16GB 显存**：主干 FP8 本身没问题（这正是 Kijai 版存在的意义）；叠 PuLID/编码器后贴近或略超 16GB，靠 ComfyUI 卸载能跑，速度再打折。

**结论**：**值得排队实测（本批第二优先）**——唯一「换架构但锁脸材料齐全」的候选，PuLID-FLUX 是被大量工作流验证过的真方案；扣分项是非商用许可（与 Klein 的 Apache 2.0 形成鲜明对比）和 16GB 显存贴边。上机顺序排在 Klein 之后：先验许可干净的，再验生态成熟的。

来源：[Kijai flux-fp8 仓库综述（AlphaSignal）](https://alphasignal.ai/model/kijai-s-flux-1-fp8-cuts-memory-in-half-to-fit-12gb-cards)、[PuLID/InstantID/FaceID 2026 对比（aiofm）](https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid)、[2026 角色一致性生产指南（GitHub）](https://github.com/seanwinslow28/anima/blob/HEAD/docs/Image-Model-DR-2026/prompt-2-perplexity.md)、[FLUX.1 本地运行与许可说明（vgoodslab）](https://www.vgoodslab.com/how-to-run-flux-1-locally-the-most-powerful-open-source-image-generation-model/)

---

## 5. SDXL 1.0 FP8

| 项 | 内容 |
|---|---|
| 架构/来源 | 就是 Stability AI 的 SDXL Base 1.0 本体（2.6B UNet+双 CLIP，2023-07）的 FP8 量化重打包；无单一官方 FP8 版，社区仓库多个（如 `wangkanai/sdxl-fp8`），多数量化只动 UNet、CLIP/VAE 保持 FP16 |
| 大小 | FP16 全量 6.9GB；FP8 版各仓库不一，约 4–6.5GB（未逐一核实） |
| 许可证 | 随 SDXL 本体：CreativeML Open RAIL++-M——可商用，带用途限制条款 |
| 步数/速度 | 与 FP16 版相同（30–50 步常规采样）；FP8 在 16GB 卡上没有速度优势可言 |

**ComfyUI 支持**：满分。它就是 SDXL，核心原生支持，FP8 文件当普通 checkpoint 加载。

**锁脸兼容性**：5 个里唯一**与现有 4 条路线全兼容**的——架构没变，FaceID / FaceID Plus v2 / InstantID / PuLID 的节点与权重原样可用（FP8 量化对适配器精度的影响未见公开实测，未核实，但量级上不是主要矛盾）。

**动漫风贴合**：这才是它出局的原因。SDXL Base 1.0 是**未微调的原味底模**，动漫表现就是 2023 年的原始水平，与 Animagine XL 4.0 这类动漫专用微调之间隔着一整代社区调教——方案一已经在用微调版了，换成原味 base 等于画风直接倒退。FP8 量化只会再轻微掉一点精度，不会带来任何东西。

**16GB 显存**：FP16 的 SDXL 微调版在 16GB 上本来就随便跑，FP8 省下的那点显存**解决的是一个不存在的问题**（FP8 的真实用户是 6–8GB 卡）。

**结论**：**直接出局**——不是不能用，是没理由用：锁脸全兼容是真，但底模画风比现役方案一倒退一代，FP8 在 16GB 卡上零收益。它的位置已经被 Animagine/WAI/NoobAI 这些同架构微调版完全覆盖。

来源：[wangkanai/sdxl-fp8 仓库](https://huggingface.co/wangkanai/sdxl-fp8)、[FP8 量化与原版输出对照（CivArchive 转载说明）](https://civarchive.com/models/1079554?modelVersionId=1212044)、[SDXL 在低显存卡的 FP8 定位（WillItRunAI）](https://willitrunai.com/image-models/workflows/low-vram)

---

## 总排序与一句话总建议

| 排名 | 底模 | 处置 | 一句理由 |
|---|---|---|---|
| 1 | FLUX.2 Klein 4B（Distilled） | **排队实测（Pony/WAI 之后第一顺位）** | Apache 2.0 无授权后患、4 步最快、显存最省、原生多参考保脸有硬证据，只剩动漫脸 80 线要上机验 |
| 2 | FLUX.1-dev FP8（Kijai） | **排队实测（第二顺位）** | 非 SDXL 里唯一有成熟脸锁生态（PuLID-FLUX/InstantCharacter），但非商用许可+16GB 贴边排在 Klein 后 |
| 3 | Qwen-Image 2.1 Turbo | 仅备用（先决条件：授权） | 原生多参考保脸+8 步速度都好，但 Qwen Research License 非商用，未解决授权前不排队 |
| 4 | Krea 2 Turbo | **出局** | 开放权重无任何锁脸链路（无参考图能力、无脸部适配器），动漫实测又弱（2/5），第一需求无路可走 |
| 5 | SDXL 1.0 FP8 | **出局** | 原味 base 画风比现役微调版倒退一代，FP8 在 16GB 卡上零收益，位置已被同架构微调版覆盖 |

**总建议**：Pony（方案二）与 WAI 之后，只值得再排两个：先 **FLUX.2 Klein 4B**（验它的原生多参考在动漫脸上能不能摸到 80 线，顺带验厚涂质感），再 **FLUX.1-dev FP8 + PuLID-FLUX**（验成熟脸锁生态在 16GB 上的真实速度与分数）；Qwen-Image 2.1 Turbo 留作备用、先谈授权；Krea 2 Turbo 与 SDXL 1.0 FP8 直接排除，不再投入时间。

> 说明：本报告所有「未核实」处均为公开渠道未查到可靠数据，未做推测填补；各候选的动漫脸 insightface 实际分数只能由上机实测得出，文字评估不代替实测。
