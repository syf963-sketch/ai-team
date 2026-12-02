# ComfyUI 任务 01 — 豆包搜集 + 初始方案草稿（停在 Gate 1，不执行）

- 任务：AI 团队流程表 id 1，标题“ComfyUI 新图：图1画风 + 图2/3人物统一出图”
- 状态：**方案阶段已完成草稿，Gate 0 唱反调已做，Gate 1 一页大纲已写好、未送审。Gate 2 终审、执行、出图、租卡一律未做。明天早上温哥华时间显卡租好、上好之后再继续。**
- 日期：2026-12-02（温哥华 2026-12-01 晚）
- 硬件：RTX 5070 Ti 16G，内存 64G；本地新电脑未到；云端 GPU 明天早上才租，今天不租卡、不付费、不注册。
- 分工（本次已按用户最新指令调整）：
  - 规划层：GLM-5.3-Flash（1号首审员，方舟 API，¥0.80/2.80）——接手 Grok/Gemini 订阅的规划工作
  - 终审层：豆包 Pro（4号终审员，方舟 API，¥6/30，批量 ¥3/15）——Gate 2 才用
  - 编程执行层：Cursor（未启动）
  - 监工：Muse；干活层：WorkBuddy + 豆包/DeepSeek 免费网页
  - **不派活给 Grok（99%，12月6日重置）、不派活给 Gemini 订阅；Gemini API（6号，约 $10）是最后防线，本次不做首审/初稿，不用。**
- 人物底线：18+（只写一次，不叠加同义描述）

## 1. 图片盘点（已实测文件，非猜测）

| 图 | 文件 | 尺寸/格式 | 作用 | 观察 |
|---|---|---|---|---|
| 图1 风格基准 | `Image_20261202_022813_636_3fcbe1bc4d2a4d4eb2648f51c197cea6_01.png` | 1536×1024，RGB | **唯一风格标准**：质感、画风、光影、配色，新图放一起不能违和 | 两名成年女性，红衣长发 + 粉发猫耳旗袍，古风石台/法阵背景，暖光 + 青绿冷光对比，厚涂+细腻发丝，横构图 |
| 图2 人物素材A | `98001046.png` | 1292×2048，RGBA（透明底） | 抽人物：脸、服装、琵琶/乐器 | 白发女性，蓝白长裙，抱琵琶，竖构图全身；发质是蓬松散发、偏白，与图1的顺滑长发明显不同 |
| 图3 人物素材B | `8eda8229ca3248f2bf6eb2bdc22839532405a20b742cf839bd10b151c88d2310.png` | 1088×1440，RGBA（透明底） | 抽人物：脸、服装 | 黑白长发男性，白袍+黑肩甲+金穗，竖构图全身；画风偏线条感，与图1厚涂感不同 |
| 图4 结果对标 | `Image_20261202_121803_772_97c72ed54cd347f890995545b3971b09_01.jpg` | 1536×1024，RGB | **结果长什么样**：别人模型已出的图，对标用 | 图3男 + 图2女同框，宫殿/水面背景，横构图；女方服装/发型已按图1风格统一过，男方基本保留图3造型 |

关键事实：图2、图3是**透明底竖图单人全身**，图1、图4是**横图双人场景**。所以“直接把图2/3塞进去”不可能，必须先裁脸/裁服装、再在新场景里重组。图2女性的琵琶在图4对标里没有出现——新图要不要乐器，须由文字提示决定，不能默认带上。

## 2. 搜集到的实测经验（带来源，抄作业用）

### 2.1 秋叶整合包（B站 秋葉aaaki）
- 来源：https://article.juejin.cn/post/7698942018626289707 ；横评：https://post.smzdm.com/p/a0326pr0/
- 查到的版本：ComfyUI-aki-V3.7，ComfyUI 核心 v0.37.0（2026-09-21），Python 3.13，Torch CUDA 13.0，21 个预装节点（精简后），完全汉化，Windows 用户开箱即用。
- 用法（查到的，不是猜的）：解压到不含中文/空格的路径 → 双击启动器（绘世启动器）→ 一键启动 → 浏览器打开 127.0.0.1:8188；模型按目录放：`models/checkpoints` 底模、`models/loras`、`models/embeddings`、`models/vae`、`models/controlnet`；先装 ComfyUI-Manager，再用它装/更新节点。
- **大坑（Gate 0 重点）：秋叶包是 Windows 包。明天云端是 Vast.ai Linux Docker 官方 ComfyUI 模板（`vastai/comfy`，CUDA 13.2，端口 8188），不能直接跑秋叶的 .exe 启动器。** 云端正确做法是：用 Vast 官方模板作底，再用 ComfyUI-Manager 装同样节点、按同样目录放同样模型——“抄秋叶的节点清单和工作流”，不是“把秋叶包原样搬上 Linux”。这一点明天上云前必须核对。

### 2.2 风格统一：IPAdapter Plus（SDXL 路线）
- 来源：https://freakyjolly.com/comfyui-ipadapter-guide/ （2026-11 核对过 cubiq README/源码）；https://github.com/eehrich/scarabhive/blob/HEAD/config/comfyui_workflows/WORKFLOWS_README.md
- 安装：ComfyUI Manager 搜 `ComfyUI_IPAdapter_plus`（cubiq）→ 安装 → 重启。**注意：该包 2025-04-14 起仅维护模式，仍可用，别等新功能。**
- **关键限制：IPAdapter Plus 只支持 SD 1.5 / SDXL / Kolors，不支持 Flux / Qwen-Image / Z-Image。** 这是选 SDXL 为主路线最硬的一条理由。
- 文件（必须改名成统一加载器认的名字，位置不能错）：
  - CLIP Vision：`models/clip_vision/CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors`（来源 h94/IP-Adapter）
  - IPAdapter 模型：`models/ipadapter/ip-adapter_sdxl_vit-h.safetensors`；基础版 `ip-adapter_sdxl.safetensors`（~671 MB）
- 用法：Load Checkpoint → IPAdapter Unified Loader（预设 PLUS）→ IPAdapter → KSampler；起步 weight 0.8；要只抄风格不用构图，用 IPAdapter Advanced，weight type 选 **style transfer**。
- 权重经验（多来源一致）：风格 0.5 轻微、0.7 明显（推荐起步）、0.9 很贴近原图；多图叠加时用 IPAdapterCombine：风格图（图1）scale 0.8 + 人物图 scale 0.6，分开给。
- 图生图对照：denoise 0.87 几乎贴原图、0.75 平衡、0.60 较自由、0.40 只剩配色提示（ScarabHive README）。

### 2.3 人物一致性：InstantID（SDXL） vs PuLID（Flux）
- 来源：https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid ；https://aiofm.info/en/guides/instantid-tutorial ；https://iimagined.ai/blog/pulid-flux ；https://iimagined.ai/blog/instantid ；https://github.com/genesisnorth/photogenerator/blob/HEAD/COMFYUI_SETTINGS.md
- **InstantID（SDXL 专用）**：脸部相似度最高的一档。链路 = InsightFace 找脸 → 512 维 ArcFace  embedding + 5 点关键点 ControlNet（IdentityNet）。文件：`models/instantid/ip-adapter.bin`、`models/controlnet/` 下 IdentityNet（`diffusion_pytorch_model.safetensors` 改名 `controlnet_instantid.safetensors`）、`models/insightface/models/antelopev2/`。节点：ComfyUI_InstantID（cubiq，同样 2025-04-14 起仅维护）。参数起步：strength 0.8，start 0.0，end 1.0，CFG 4–5（比常规 SDXL 低，InstantID 自带引导），步数 30，采样器 `dpmpp_2m_sde` / `dpmpp_2m_karras`。实测经验：ControlNet strength 0.80 起步，脸跑偏再加到 0.85–0.90；IP weight 0.75 起步；img2img denoise 0.60 是甜点（0.55 保背景、0.65 易偏色、0.70+ 背景/服装会漂）。
- **PuLID（Flux 专用）**：ByteDance，免训练，脸 + CLIP 视觉双路，对比损失保提示词跟随。文件 `pulid_flux_v0.9.1.safetensors`（`models/pulid/`），节点 ComfyUI-PuLID-Flux-Enhanced 等。VRAM：fp8 + offload 在 24G 卡 <17G，16G 卡把人脸模型放 CPU 可 <15G，12G 卡约 11G 但很慢；fp8 会丢一点脸部细节。作者原话：PuLID 脸只能做到“接近”，要精确像必须再跟一轮精修/换脸，别把 fidelity 拧到 32 死磕。
- **对比结论（查到的数，不是猜的）**：脸部相似度 InstantID ~0.62（FaceID Plus V2）、PuLID SDXL ~0.69、PuLID-Flux ~0.72；但 InstantID 只支持 SDXL，PuLID-Flux 在 16G 卡上峰值 18G（4090 实测，含 ControlNet 时）——**16G 卡上 Flux + PuLID + ControlNet 很可能爆显存，必须 offload + 单张 + 低分辨率先跑**。
- **双人是硬伤**：InstantID / PuLID / FaceID 都是“一次一张脸”。图4是双人同框，单次注入做不到两张脸都锁死。查到的可行抄法有三条（按推荐度排序）：
  1. **先出图、后换脸（最稳）**：先用 IPAdapter 风格 + 文字提示出双人场景（脸可以先不像），再用 ReActor（`inswapper_128.onnx`，`models/insightface/`，face_restore 用 GPEN-BFR-512，visibility 0.7–0.8）逐人换脸，最后 FaceDetailer（Impact Pack）修脸。来源：https://comfyuitemplates.com/listings/face-swap-workflow-reactor-facedetailer/ ；https://www.aitechgurl.com/comfyui-face-swap-reactor/
  2. 分开生成再合成：男女各单人出图（各锁一张脸），再用蒙版/局部重绘拼成双人场景——工作量大，接缝难藏。
  3. 逐人 InstantID 分支 + 蒙版混合：节点最复杂，16G 卡上最容易 OOM，首版不推荐。
- **注意**：ReActor 的 insightface 在 Python 3.13 上编译有坑（`Python.h` 报错，insightface 0.7.3 未跟上 3.13），秋叶 V3.7 正好是 Python 3.13——**明天上云第一件事就是核对 ReActor / insightface 在云端 Python 版本下能不能装**，装不上就改用方案 2 或只用 InstantID 单人版。

### 2.4 底模：SDXL 还是 Flux FP8
- 来源：https://www.serverman.co.uk/ai/comfyui/best-models-comfyui-2026/ ；https://computingforgeeks.com/best-gpu-for-stable-diffusion-comfyui/ ；https://cloudgpu.app/en/guides/how-to-run-flux-1-dev-in-comfyui-on-a-cloud-gpu ；https://www.vgoodslab.com/how-to-run-flux-1-locally-the-most-powerful-open-source-image-generation-model/
- **SDXL**：底模 ~6.5G，8G 卡就能跑，1024×1024 原生，LoRA/微调生态最大。二次元/插画首选微调：
  - **Pony Diffusion V6 XL**（Civitai，https://civitai.com/models/257749/pony-diffusion-v6-xl ）：SDXL 微调，角色/二次元最强生态（10 万+ LoRA），必须 **clip skip 2**，否则出低质量色块；作者推荐 Euler a、25 步、1024px；提示词开头要带完整 score 链 `score_9, score_8_up, score_7_up, score_6_up, score_5_up`；缺点是偶尔出难去掉的伪签名。
  - 备选：Illustrious / NoobAI（同为 SDXL 二次元微调，线条更干净、新概念更多），或中性底 `sd_xl_base_1.0.safetensors` + `sd_xl_refiner_1.0.safetensors`（Hugging Face stabilityai）。
- **Flux.1-dev FP8**：12B 模型，fp8 单文件 `flux1-dev-fp8.safetensors` 17.25G（Comfy-Org，不用过 HF 门禁）或分体 fp8（`flux1-dev.safetensors` 23.8G + `t5xxl_fp8_e4m3fn_scaled.safetensors` 5.2G + `clip_l.safetensors` 0.25G + `ae.safetensors` 0.34G，约 34G 全套）。官方说法 fp8“画质略降一点”。16G 卡实测：Flux fp8 20 步 1024×1024 约 37 秒/张，峰值显存 15,749 MiB（16G 卡刚好贴线）；全精度 FP16 要 24G+，**本次不用**。CFG 1.0，guidance 约 3.5，20–25 步，Euler。
- **本次推荐：主路线 A = SDXL，备选路线 B = Flux FP8（云端 A/B 各跑一小批再定）**。理由见 Gate 0。

### 2.5 其他配套节点（查到的）
- ComfyUI-Manager（装节点用）；ComfyUI Impact Pack（FaceDetailer，脸/手修）；ComfyUI ControlNet 辅助（OpenPose 控姿势、Depth/Canny 控构图，ControlNet 结束步 0.4–0.6）；Ultimate SD Upscale（放大 1.5× 到 1536，再修细节）；VAE：SDXL 用底模自带或 `sdxl_vae.safetensors`，Flux 用 `ae.safetensors`，开 Tiled VAE 防 OOM。
- 启动参数（ComfyUI v0.18+ 默认 Dynamic VRAM，`--lowvram` 会被忽略；16G 卡不用加 `--lowvram`，用默认 + `--fp8_e4m3fn-text-enc`（T5 fp8）即可；batch size 恒为 1，InstantID 下严禁批量）。

## 3. 可行路线初稿（参数草稿，明天上云实测，不等于定稿）

### 路线 A（主推）：SDXL + IPAdapter 风格 + InstantID 锁脸 + ReActor 换脸收尾
1. 环境：Vast.ai 官方 ComfyUI 模板（`vastai/comfy`，CUDA 13.2，端口 8188，200G 盘）+ ComfyUI-Manager 装节点；不跑秋叶 .exe。
2. 底模：先试 **Pony Diffusion V6 XL**（clip skip 2，Euler a，25 步，CFG 7，1024×1536 竖图先单人、1536×1024 横图再双人）；若 Pony 的伪签名/风格太冲，换 Illustrious 或 SDXL base + refiner。
3. 风格分支：图1 → CLIP Vision（ViT-H）→ IPAdapter Unified Loader（PLUS）→ IPAdapter Advanced，weight type = style transfer，weight 0.7 起步（0.5–0.9 扫一轮），start 0.0 / end 1.0。
4. 人物分支：图2、图3先裁脸（见 §4），各 1024×1024，正面、光线好、脸占 30–40% → InstantID Face Analysis → Apply InstantID，strength 0.8，ControlNet 0.5–0.8，CFG 降到 4.5–5，步数 30，`dpmpp_2m_karras`。
   - **双人处理**：第一版先按“场景先出、脸后换”做——先用风格 + 提示词出双人场景（脸不求像），再用 ReActor 逐人换脸（男 0 号脸、女 1 号脸，`input_faces_index` 按从左到右数），face_restore GPEN-BFR-512，visibility 0.7–0.8，最后 FaceDetailer 修脸（步数 ≥20）。
5. 提示词结构（示例方向，文字由用户定场景后填）：正向 = `score_9, score_8_up, …`（Pony 才用）+ 场景/动作/表情 + `18+`（只一次）+ 画风锚词（按图1：厚涂、细腻发丝、暖冷光对比、古风）；负向 = `lowres, bad hands, bad anatomy, blurry, watermark, signature, deformed face` 等。
6. 输出：1536×1024（与图1/图4同尺寸），batch 1，seed 固定一组（每组 4 张扫参数，留 seed 记录）；放大：Ultimate SD Upscale 1.5× 到 2304×1536 再回缩，或直接 1536 出图不放大（首版推荐后者，省显存）。
7. 显存预算（SDXL 路线）：底模 6.5G + InstantID 适配器 1.69G + ControlNet 2.5G + IPAdapter 0.67G + VAE/激活 ≈ 11–13G，16G 卡可跑，留 3G 余量；**不要同时开两个 InstantID + 两个 ControlNet + 放大**，分步跑。

### 路线 B（备选/对照）：Flux FP8 + PuLID
1. 文件：`flux1-dev-fp8.safetensors`（17.25G，`models/checkpoints/`）或分体 fp8 + `t5xxl_fp8_e4m3fn_scaled.safetensors` + `clip_l.safetensors` + `ae.safetensors`。
2. 链路：DualCLIPLoader（flux）→ Load Diffusion Model（fp8，weight_dtype `fp8_e4m3fn`）→ PuLID Apply（weight 1.0 起步，fidelity 8，insightface 放 CPU）→ KSampler（Euler，20 步，CFG 1.0，guidance 3.5）→ VAE Decode（Tiled）。
3. 风格：Flux 没有 IPAdapter Plus，风格靠 **Kontext Dev**（`flux1-dev-kontext_fp8_scaled.safetensors`，11.9G，20 步，guidance 2.5，图+文同输）做风格参考，或只靠提示词 + 图1做 img2img（denoise 0.6）——**风格控制力弱于路线 A，这是 B 路线最大的短板**。
4. 显存：fp8 + offload、人脸模型放 CPU 时 <15G，勉强能跑；**不要同时开 PuLID + ControlNet Union + 放大**，先单人 1024×1024 测通再说。
5. 何时用 B：A 路线出图“AI 味重/提示词跟随差/脸总是不像”时，在云端各跑 8 张对照，再由 Gate 2 决定换不换。不要一上来两条线并行烧卡。

### 不选的方案（已排除，写清原因）
- Flux FP16 / 全精度：23.8G 权重 + 9.8G T5，16G 卡装不下，排除。
- SD 1.5（Anything V5 等）：画质/分辨率上限低，图1是 1536×1024 高清厚涂，SD 1.5 追不上，排除。
- 只用 IPAdapter FaceID，不用 InstantID/ReActor：脸相似度低一档，双人更难，排除（可作快速草稿，不作终稿）。
- 训练角色 LoRA：图2/图3各只有 1 张可用图，LoRA 训练至少要 50–150 张同角色图，数据不够，排除。

## 4. 图片预处理（明天上云前必须做好的清单，不是执行步骤）
- 图2、图3：RGBA 透明底 → 先拼到纯白/中性灰底，再裁脸 1024×1024（正面、光线好、脸占 30–40%，头发不要遮脸）；另裁一张服装/全身 1024×1024 备用（给 IPAdapter 人物分支用）。
- 图1：裁一张 1024×1024 风格切片（取暖光人脸+红衣区域，不要带太多背景法阵，避免 IPAdapter 把法阵构图也抄走）。
- 图4：只作对标，不放进任何参考图节点（防止模型直接抄图4的构图/姿势）。
- 文件命名：`ref_style_fig1.png`、`ref_face_female_fig2.png`、`ref_face_male_fig3.png`、`ref_outfit_female_fig2.png`、`ref_outfit_male_fig3.png`，放 `ComfyUI/input/`。

## 5. Gate 0 清单（豆包自查 + DeepSeek 唱反调前置）

### 核心假设（每条都要能被证伪）
1. 图1的画风可以用 SDXL + IPAdapter style transfer 在 0.7 权重下复现到“放一起不违和”的程度。
2. 图2、图3的人物脸可以用 InstantID（SDXL）或 PuLID（Flux）锁住，且换到新场景后仍认得出是同一个人。
3. 双人同框可以用“先出场景、后逐人换脸”解决，不用训练 LoRA。
4. 16G 卡能同时跑底模 + IPAdapter + InstantID + ControlNet + FaceDetailer（分步，不并行）。
5. 秋叶包的节点清单/工作流可以直接搬到 Vast.ai Linux 官方模板上。

### 关键事实 + 来源
- IPAdapter Plus 不支持 Flux（freakyjolly 2026-11 核对）；InstantID 只支持 SDXL（aiofm 2026）；PuLID-Flux fp8 + offload 在 16G 卡 <15G（iimagined 2026-10，PuLID 仓库数据）。
- Pony V6 XL 必须 clip skip 2，Euler a 25 步，1024px（Civitai 官方页）。
- Flux fp8 20 步 1024×1024 在 16G 卡约 37 秒/张，峰值 15,749 MiB（computingforgeeks 2026-11 实测）。
- ReActor insightface 在 Python 3.13 上编译失败（atlascloud 2026 教程）；秋叶 V3.7 是 Python 3.13。

### 反方观点（先自己拆台）
- 图1的“厚涂+发丝”可能不是底模风格，而是原画师的手绘质感，IPAdapter 只能抄配色/氛围，抄不到笔触——新图可能“像但不像”。
- 图2、图3是 AI 生成的二次元图，InstantID/PuLID 在 AI 生成角色上效果好、在真人照片上差，反过来也一样：图2/3的脸本身就是 AI 脸，锁脸后可能越锁越“AI 脸”，失去图1的真人感。
- 双人换脸的接缝、光影不统一是常见翻车点，ReActor 换完脸常有“贴上去”的感觉，FaceDetailer 只能修脸修不了光影。

### DeepSeek 唱反调：最可能错的 3 个地方
1. **最可能错：秋叶包能直接上云。** 秋叶是 Windows 包，Vast 是 Linux Docker；insightface / ReActor 在 Python 3.13 下很可能装不上，首版工作流里 ReActor 那一步最可能在云端第一天就卡住。应对：明天上云第一件事先装 ReActor + insightface，装不上立刻改方案 2（分开生成再合成），不要死磕。
2. **最可能错：SDXL + IPAdapter 能同时保住“图1画风”和“图2/3的脸”。** 风格权重和人物权重是互相抢的：风格 0.7 以上脸会漂，人物 0.8 以上画风会被人物原图带偏（图2/3的发质、线条会漏进来）。应对：云端必须做权重扫表（风格 0.5/0.7/0.9 × 人物 0.6/0.8 各 4 张），不要只跑一组参数就定稿；接受“脸 80% 像 + 画风 90% 像”就是合格线，不要追求 100%。
3. **最可能错：Flux FP8 一定比 SDXL 好。** Flux 提示词跟随好，但没有 IPAdapter，风格只能靠提示词/Kontext，图1那种特定画风很可能抄不准；而且 PuLID-Flux 在 16G 卡上峰值接近爆显存，加 ControlNet 就 OOM。应对：Flux 只作对照组，SDXL 先行；如果 SDXL 出图已经“放一起不违和”，就不要为了追 Flux 再烧一轮卡。

## 6. Gate 1 一页大纲 / 关键主张（给 API 终审层看的小稿，未送审）

> **本稿状态：草稿已写好，未发送给 GLM-5.3-Flash（1号）或豆包 Pro（4号），未做 Gate 2。等明天云端租好、参数扫表有实测图之后，再由 Muse 派送。**

**主张（3 条，终审时逐条证伪）：**
1. 主路线应为 **SDXL（Pony V6 XL 首选）+ IPAdapter 风格（图1，0.7）+ InstantID 锁脸 + ReActor 逐人换脸**，因为 IPAdapter/InstantID 只支持 SDXL，16G 卡上 SDXL 显存余量最大，且二次元 LoRA 生态最全。
2. **Flux FP8 + PuLID 只作对照组**，不作主路线，因为 Flux 没有 IPAdapter、风格控制弱，且 PuLID + ControlNet 在 16G 卡上接近 OOM。
3. **双人同框用“先出场景、后换脸”**，不训练 LoRA（数据只有各 1 张，不够 50 张），不并行双 InstantID。

**终审时请重点挑：**（a）秋叶 Windows 包搬 Linux 是否成立？（b）风格 0.7 / 人物 0.8 的权重会不会互相抢、导致脸漂或画风漂？（c）Pony V6 XL 的伪签名、clip skip 2 是否已在方案里写死？（d）ReActor 在 Python 3.13 下装不上的备用方案是否充分？

**验收标准（用户原话转述）：** 新图与图1放一起不违和（画风、质感、光影一致）；图2、图3的人物脸、服装能认出来；场景/动作/表情按文字提示走；与图4对标，质量不低于图4。

## 7. 明天上云前待核对清单（未确认项，实测前必须逐项打勾）

- [ ] 秋叶包版本：到底用 V3.7（ComfyUI v0.37 / Python 3.13 / Torch CUDA 13.0）还是更新的 V8/V9.5？以 B站秋葉aaaki 最新动态为准，**不要用第三方转载包**。
- [ ] 云端环境：Vast.ai 官方 `vastai/comfy` 模板里 ComfyUI 版本、Python 版本、CUDA 版本是多少？与秋叶包是否冲突？
- [ ] ReActor + insightface 在云端 Python 版本下能不能装？（Python 3.13 风险最高）
- [ ] 底模定稿：Pony V6 XL vs Illustrious vs SDXL base+refiner——云端各跑 4 张同提示词对照再定，**今天不能定死**。
- [ ] 模型下载清单（大小、来源、是否要 HF token / Civitai 登录）：
  - SDXL：`sd_xl_base_1.0.safetensors`（~6.5G，HF stabilityai）、`sd_xl_refiner_1.0.safetensors`、Pony V6 XL（~6.5G，Civitai）、`sdxl_vae.safetensors`
  - IPAdapter：`CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors`、`ip-adapter_sdxl_vit-h.safetensors`（HF h94/IP-Adapter）
  - InstantID：`ip-adapter.bin`（HF InstantX/InstantID）、IdentityNet ControlNet、`antelopev2`（HF）
  - ReActor：`inswapper_128.onnx`、`GPEN-BFR-512`（`models/facerestore_models/`）
  - Flux（对照组才下）：`flux1-dev-fp8.safetensors`（17.25G，Comfy-Org，不用门禁）、`t5xxl_fp8_e4m3fn_scaled.safetensors`、`clip_l.safetensors`、`ae.safetensors`、`pulid_flux_v0.9.1.safetensors`（HF guozinan/PuLID）
  - ControlNet（SDXL）：OpenPose / Depth / Canny（按需，只下 OpenPose 先）
- [ ] 磁盘：200G 是否够？上面清单全下约 60–80G，加上秋叶包/缓存，200G 够，但**每天下好就备份，不要等最后一天**。
- [ ] 许可：Flux dev 非商业许可、Pony 改版 Fair AI、InstantID 仅研究用途、InsightFace 非商业——商用前再核对，本次个人测试先注明。
- [ ] 提示词：新图第一张的场景/动作/表情文字由用户定，**今天没有，方案里不能编**；等用户给第一句提示词再跑。
- [ ] Gemini API 测试：仍未验证（上次批准超时），**本次不用它**，明天如需 Gate 2 再由 Muse 重新走批准测试。

## 8. 来源（按出现顺序）
- https://article.juejin.cn/post/7698942018626289707
- https://post.smzdm.com/p/a0326pr0/
- https://freakyjolly.com/comfyui-ipadapter-guide/
- https://github.com/eehrich/scarabhive/blob/HEAD/config/comfyui_workflows/WORKFLOWS_README.md
- https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid
- https://aiofm.info/en/guides/instantid-tutorial
- https://iimagined.ai/blog/pulid-flux
- https://iimagined.ai/blog/instantid
- https://github.com/genesisnorth/photogenerator/blob/HEAD/COMFYUI_SETTINGS.md
- https://civitai.com/models/257749/pony-diffusion-v6-xl
- https://www.serverman.co.uk/ai/comfyui/best-models-comfyui-2026/
- https://computingforgeeks.com/best-gpu-for-stable-diffusion-comfyui/
- https://cloudgpu.app/en/guides/how-to-run-flux-1-dev-in-comfyui-on-a-cloud-gpu
- https://www.vgoodslab.com/how-to-run-flux-1-locally-the-most-powerful-open-source-image-generation-model/
- https://comfyuitemplates.com/listings/face-swap-workflow-reactor-facedetailer/
- https://www.aitechgurl.com/comfyui-face-swap-reactor/
- https://www.atlascloud.ai/zh/blog/tips/comfyui-face-swap

---
*本文件是豆包搜集 + 初始方案草稿，停在 Gate 1，未送审、未执行、未出图、未租卡。*
