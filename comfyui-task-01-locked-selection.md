# ComfyUI 任务 01 — 锁定选型清单（文字阶段收口，停在 Gate 1）

> ⛔ SUPERSEDED — Gate 1 KILL, 2026-12-02 13:41 CST (Dec 1, 21:41 Vancouver PST). 豆包 Pro 首审否决整份方案：10 条关键主张只通过 1 条（4 条不成立、5 条存疑）。按用户批准的对抗性规则不打补丁，方案作废，不租卡、不下载、不送 Gate 2。以下选型仅作重启讨论的参考底稿，不再是锁定结论。审稿分工也已变：Gate 1 = 豆包 Pro（已审完），Gate 2 = Gemini 网页版 Neon；GLM-5.3-Flash 因未开通暂不使用。详见 comfyui-task-01-gate1-review.md 和 comfyui-task-01-final-plan.md §6。（本行 2026-12-02 05:48 UTC 补记，防误读。）

- 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」
- 日期：2026-12-02（温哥华 2026-12-01 晚）
- 状态：**文字已收口，选型已锁定（见下），Gate 1 首审未完成（原因见 §8），Gate 2 未送，未租卡、未下载、未出图。**
- 硬件：RTX 5070 Ti 16G，内存 64G；先租卡跑通，再搬回同型号本地卡，全部文件须可搬运。
- 人物底线：提示词里只写一次「18+」，不叠加任何同义描述（见 §6）。
- 秋叶包版本（锁定，用户 2026-12-02 13:04 发来并指示“版本有很多，就选最新版本”，夸克页实查 13:05–13:07）：**整合包最新版 ComfyUI-aki-v3.2（主文件 ComfyUI-aki-v3.2.7z，2.8G，2026-08-06），内含 ComfyUI 核心 v0.30.2，Python 3.13.11，Torch 2.13.0+cu130**。v3.7z 在“旧版本”文件夹里，不要当最新。更新内容：升级 Python 3.13、最新 Torch、最新 ComfyUI，支持目前所有最新模型包括 Minimax H3，Minimax H3 模型已传网盘（实查：diffusion_models/minimax_h3_fl2va_pruned_int8_convrot.safetensors 19.5G，text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors 14.6G）。下载：夸克 https://pan.quark.cn/s/64b808baa960（共35个文件66.5G），解压密码 bilibili-秋葉aaaki。注意：v0.30.2 / Python / Torch 这几个数只来自用户发来的更新文字，夸克页面本身没有任何版本说明文字，未在页面上核实到。来源唯一：秋葉aaaki B站空间 https://space.bilibili.com/12566101（UID 12566101）。工作流按此版本锁死；ReActor / insightface 在 Python 3.13 下能否装，仍须在此版本上实测，装不上就按 §0 裁决 2 的备用方案走。
- 审稿分工：规划层 GLM-5.3-Flash（1号），终审层豆包 Pro（4号，Gate 2 才用）。Grok（99%，12月6日重置）、Gemini 订阅、Gemini API 6号（最后防线）本次一律不用。

## 0. 两份方案冲突裁决总表

| # | 冲突点 | 豆包草稿 | 深度调研 | 裁决（锁定） | 理由 |
|---|---|---|---|---|---|
| 1 | 底模主选 | Pony Diffusion V6 XL | Animagine XL 4.0 Opt | **Animagine XL 4.0 Opt 主选** | Pony 提示词口径不同（score 标签开头、CLIP skip 2），换到底模上易糊；Animagine 是 SDXL 重训的干净厚涂动漫底，许可最宽松，IPAdapter/InstantID/PuLID/ControlNet/FaceDetailer 全套生态可用。Pony 降为「不作主路线」，只在 Animagine + Illustrious 都失败时才做一次对照测试。 |
| 2 | 人物一致性主方法 | InstantID 0.8 + ReActor 换脸收尾 | IPAdapter-Plus 主力，FaceID 加强，InstantID 只作特写备用，ReActor 最后手段 | **IPAdapter-Plus 主力；FaceID Plus V2 加强（能认出脸才用）；InstantID 备用；ReActor 只修脸** | InstantID 锁姿势、拖画风最重，且只支持 SDXL；ReActor 在 Python 3.13 下 insightface 可能装不上（草稿 Gate 0 风险 1），不能当主路线收尾。IPAdapter-Plus 没有人脸检测器，对动漫脸最稳。 |
| 3 | 风格分支权重 | IPAdapter 风格 0.7 起步 | 风格 0.4–0.6，style transfer，start 0.2 | **风格 0.5 起步，扫 0.4 / 0.5 / 0.6** | 草稿的 0.7 偏高，容易把图1构图/法阵也抄进来；调研的 0.4–0.6 是创作者实测的风格迁移区间。 |
| 4 | 人物分支权重 | InstantID strength 0.8，ControlNet 0.5–0.8 | IPAdapter-Plus 0.65–0.85，先 0.75 | **Plus 0.75 起步，扫 0.65 / 0.75 / 0.85；FaceID 0.7** | 两份都同意人物权重高于风格权重；扫表用风格 0.4/0.5/0.6 × 人物 0.65/0.75/0.85。 |
| 5 | 出图分辨率 | 直接 1536×1024（双人） | 底图 1216×832，再 2 倍放大 | **底图 1216×832，2 倍放大到 2432×1664** | SDXL 在 1024 级分辨率训练，直接 2048 级出图会出重复人物、构图怪；不要直接大图出。 |
| 6 | 采样器/CFG | Pony：Euler a 25 步 CFG 7；InstantID：dpmpp_2m_karras 30 步 CFG 4.5–5 | Euler a 25–28 步 CFG 5 | **主路线 Euler a 25–28 步 CFG 5；InstantID 分支（如启用）才用 dpmpp_2m_karras 30 步 CFG 4.5–5** | 底模换了，CFG 跟底模走，不跟旧草稿走。 |
| 7 | 精修去噪 | img2img 0.60 甜点（InstantID 链路） | 精修 0.35–0.5 | **精修 0.35–0.5，先 0.4** | 0.60 已接近换场景，脸会漂；两份对「精修」定义不同，锁定用调研的 0.35–0.5。 |
| 8 | FaceDetailer 顺序 | ReActor 换脸后修脸 | 先放大再 FaceDetailer（guide 768） | **底图 → 2 倍放大 → FaceDetailer** | 小脸在 1024 图里修不准，放大后脸像素多，修得准。 |
| 9 | 秋叶包上云 | 未写明 Linux 做法 | 秋叶是 Windows 包，云端用 Vast 官方模板 + Manager 装同样节点 | **抄节点清单和工作流，不搬秋叶 .exe 上 Linux** | 两份一致的结论，写死。 |
| 10 | Flux 定位 | Flux FP8 是备选路线 B（PuLID + ControlNet） | Flux FP8 + PuLID 只作对照，显存说法冲突（12G vs 18G） | **Flux 只作对照，不作主路线、不并行烧卡** | SDXL 出图已「放一起不违和」就不再开 Flux；Flux 没有 IPAdapter，风格控制弱。 |

## 1. 底模（锁定）

### 主选：Animagine XL 4.0 Opt
- 文件：`animagine-xl-4.0-opt.safetensors`，6.94 GB
- 来源：Hugging Face `cagliostrolab/animagine-xl-4.0`
- 放：`ComfyUI\models\checkpoints\`
- 参数起步：Euler a，25–28 步，CFG 5，底图 1216×832（双人）/ 832×1216（单人测试）/ 1024×1024（安全默认），batch 1，seed 先随机筛、定稿后固定。
- 为什么：SDXL 1.0 重训，840 万张动漫图，干净厚涂现代动漫风，CreativeML Open RAIL++-M 许可（同类中最宽松），IPAdapter / InstantID / PuLID / ControlNet / FaceDetailer 全套可用，1024 级底图峰值约 8 GB，16G 卡有余量。
- 提示词口径：角色、系列、评级、通用标签在前，质量标签在后；`masterpiece, best quality, absurdres`；负向含 `low score, bad score, average score, worst quality, low quality, lowres, bad anatomy, bad hands`。**不要用 Pony 的 score_9 开头那套，不要设 CLIP skip 2。**

### 备选 A（SDXL，同节点，只换底模）：WAI-Illustrious v16 / Illustrious XL v1.0
- `waiIllustriousSDXL_v160.safetensors`，约 6–7 GB（大小未核实，以 Civitai 页为准），Civitai 827184 v16.0，步骤 20，CFG 5–7，Euler a，VAE 已内置，hires 放大 1.5×、去噪 0.35–0.5。不要用 v17 替代 v16。
- `Illustrious-XL-v1.0.safetensors`，6.94 GB，HF `OnomaAIResearch/Illustrious-XL-v1.0`。
- 启用条件：Animagine 出图太扁、太「干净动漫」、不够厚涂时，同提示词同 seed 各跑 4 张对照再定。

### 备选 B（只作对照）：Flux.1-dev FP8 + PuLID Flux II
- 文件见 §4 D 组。CFG/guidance：FluxGuidance 2.5–3.5，Euler，20 步，CFG 1.0，PuLID 双分支各 0.6–0.8。
- 启用条件：SDXL 两轮扫表仍达不到图1质量时才开；不要一上来两条线并行烧卡。
- 不用：Flux FP16（`flux1-dev.safetensors` 约 23.8 GB，16G 卡装不下）、任何 24G 工作流、SD 1.5（Anything V5 等，画质上限低）。

## 2. LoRA（锁定）

- **主路线先不用任何 LoRA。** 底模 + IPAdapter 风格 + IPAdapter 人物先跑，够了就不叠 LoRA。
- **角色 LoRA：不做。** 图2、图3各只有 1 张可用图，角色 LoRA 训练要 20–50 张（SDXL）/ 15–30 张（Flux），1 张训出来只会过拟合到单张姿势和棋盘格/黑底上。两份方案一致否决。
- **风格 LoRA：只在底模 + IPAdapter 仍不够像图1时才考虑，且只用明确标注 Illustrious / NoobAI / SDXL 的 LoRA，权重 0.4–0.7 起步。** 未验证：没有找到经实测的、配 Animagine 4.0 Opt 的中式奇幻风格 LoRA，也没有配 Flux 的经实测中式奇幻动漫 LoRA——清单里不写具体 LoRA 名，不编造。Pony 专属 LoRA 不得直接用到 Animagine/Illustrious 上。
- 风格 LoRA 如启用，必须先单张测试，权重每档 0.1 往上加，禁止一次上 0.8。

## 3. 插件 / 节点清单（锁定，秋叶包内先核对，缺的用 ComfyUI-Manager 装）

| 插件 / 节点 | 用途 | 备注 |
|---|---|---|
| ComfyUI-Manager | 装节点、装缺失节点、模型管理 | 先确认在包里，没有就先装它 |
| ComfyUI_IPAdapter_plus（cubiq） | IPAdapter Unified Loader / FaceID、IPAdapter Advanced、Prep Image For ClipVision | 主力节点；2025-04-14 起仅维护，仍可用 |
| ComfyUI-Impact-Pack + Impact-Subpack | FaceDetailer（`face_yolov8m.pt`）、手修（`hand_yolov8n.pt`） | Subpack 自 v8.0 起独立安装 |
| comfyui_controlnet_aux | DWPose / OpenPose、Depth Anything V2、Canny 预处理 | 预处理器与 ControlNet 模型是分开的 |
| PuLID_ComfyUI（cubiq，SDXL）/ ComfyUI_PuLID_Flux_ll（Flux） | PuLID SDXL v1.1 / Flux v0.9.1 | Flux 用 lldacing 分支，老版 alpha 自 2024-10 未更新 |
| ComfyUI_InstantID | InstantID 备用（特写脸） | 只在需要时装 |
| ComfyUI-BiRefNet / Inspyrenet-Rembg | 抠图：BiRefNet-general，动漫内容用 BiRefNet_toonout | 背景 Alpha，sensitivity 1，refine_foreground true；存 PNG，绝不用 JPG |
| Ultimate SD Upscale | 分块放大（tile 1024，OOM 则降到 384，去噪 0.2–0.35） | 可选；或用 Upscale Image (using Model) 4× 再 0.5× 回缩，净 2× |
| ControlNet Union SDXL 1.0 | 姿势/构图控制（OpenPose / Canny / Depth 合一） | 只在需要锁姿势时用；不要拿图2/3 生成 ControlNet 图 |

## 4. 模型下载清单（租卡前全部下好，禁止上云后现下）

### A 组 — 主路线 SDXL（必需）

| # | 文件（exact） | 大小 | 来源 | 文件夹 |
|---|---|---|---|---|
| 1 | `animagine-xl-4.0-opt.safetensors` | 6.94 GB | HF `cagliostrolab/animagine-xl-4.0` | `models/checkpoints/` |
| 2 | `sdxl_vae.safetensors` | 335 MB | HF `stabilityai/sdxl-vae`（仅在颜色发灰时用，不要与内置 VAE 双开） | `models/vae/` |
| 3 | `CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors` | 未核实，以 HF 页为准 | HF `h94/IP-Adapter`（`models/image_encoder/model.safetensors` 改名） | `models/clip_vision/` |
| 4 | `ip-adapter-plus_sdxl_vit-h.safetensors` | 未核实 | HF `h94/IP-Adapter` `sdxl_models/` | `models/ipadapter/` |
| 5 | `ip-adapter-plus-face_sdxl_vit-h.safetensors` | 未核实 | HF `h94/IP-Adapter` `sdxl_models/` | `models/ipadapter/` |
| 6 | `ip-adapter-faceid-plusv2_sdxl.bin` + `ip-adapter-faceid-plusv2_sdxl_lora.safetensors` | 未核实 | HF `h94/IP-Adapter-FaceID` | `models/ipadapter/` + `models/loras/` |
| 7 | `diffusion_pytorch_model_promax.safetensors`（ControlNet Union SDXL 1.0） | 约 2.5 GB | HF `xinsir/controlnet-union-sdxl-1.0` | `models/controlnet/` |
| 8 | `face_yolov8m.pt` | 未核实（MB 级） | Bingsu/adetailer，经 HF / Manager | `models/ultralytics/bbox/` |
| 9 | `4x-UltraSharp.pth` | 未核实 | HF / Civitai 放大模型 | `models/upscale_models/` |
| 10 | `4x_NMKD-Superscale-SP_178000_G.pth`（9 的替代） | 未核实 | HF `4x_NMKD-Superscale-SP_178000_G` | `models/upscale_models/` |
| 11 | BiRefNet 模型 `BiRefNet-general` / `BiRefNet_toonout` | 未核实 | HF `ZhengPeng7/BiRefNet` / `ViperYX/BiRefNet` | `models/BiRefNet/` |
| 12 | InsightFace `antelopev2`（解压后的文件夹） | 未核实 | HF `MonsterMMORPG/tools` | `models/insightface/models/antelopev2/` |
| 13 | EVA-CLIP `EVA02_CLIP_L_336_psz14_s6B.pt` | 未核实 | 首次用 PuLID 时自动下载，或 HF `QuanSun/EVA-CLIP` | 按包要求放 HF 缓存 / `models/clip/` |

主路线已核实大小合计约 10–13 GB（不含包体约 4 GB）；Flux 对照组另加约 17–18 GB；200G 盘够，但每天下好就备份。

### B 组 — 备选 A（只换底模，节点不变）
- `waiIllustriousSDXL_v160.safetensors`（Civitai 827184 v16.0，大小未核实）
- `Illustrious-XL-v1.0.safetensors`，6.94 GB，HF `OnomaAIResearch/Illustrious-XL-v1.0`

### C 组 — InstantID / PuLID SDXL（只在测试 §3.5 时下）
- `ip-adapter.bin`（InstantID），1.69 GB，HF `InstantX/InstantID` → `models/instantid/`
- `diffusion_pytorch_model.safetensors`（InstantID ControlNet），2.5 GB，HF `InstantX/InstantID` `ControlNetModel/` → `models/controlnet/`（部分模板要求改名 `instantid_controlnet.safetensors`）
- `ip-adapter_pulid_sdxl_fp16.safetensors` / `pulid_v1.1.safetensors`，984 MB，HF `guozinan/PuLID` → `models/pulid/`

### D 组 — Flux 对照组（只在开 Flux 时下）
- `flux1-dev-fp8.safetensors`，**11.9 GB（Kijai，单 transformer）或 17.2 GB（Comfy-Org，一体包）——冲突，未核实**，HF `Kijai/flux-fp8` / `Comfy-Org/flux1-dev` → `models/diffusion_models/`
- `t5xxl_fp8_e4m3fn.safetensors`，4.89 GB → `models/text_encoders/`
- `clip_l.safetensors`，约 0.25 GB → `models/text_encoders/`
- `ae.safetensors`（Flux VAE），约 0.34 GB → `models/vae/`
- `pulid_flux_v0.9.1.safetensors`，1.14 GB，HF `guozinan/PuLID` → `models/pulid/`
- `FLUX.1-dev-Controlnet-Union`（InstantX，可选，大小未核实）→ `models/controlnet/`

## 5. 工作流（锁定，秋叶包内顺序）

0. 预处理：图2、图3用 BiRefNet 抠图，存 `A_face.png`、`A_full.png`、`B_face.png`、`B_full.png`（PNG 带透明，绝不用 JPG）；图1另存 `style_ref.png`（整幅，不要裁成脸）；图4只作对标，**不放进任何参考图节点**。
1. 模板：秋叶包内 Workflow → Browse Templates → **文生图**，另存为 `char_style_unify_sdxl.json`；图生图模板只用于低去噪精修。
2. 加载器：Checkpoint 用 Animagine；CLIP Vision 用 ViT-H；IPAdapter Unified Loader（plus）每分支一个；FaceID 用 Unified Loader FaceID（FACEID_PLUS_V2）；InsightFace 只在用 FaceID/InstantID/PuLID 时加载。
3. 底图生成（先单人后双人，一次只开一个变量）：
   - A 单人 → B 单人 → A+B 双人（IPAdapterRegional + 左右遮罩；没有 Regional 节点时，两条 Plus 分支各降到 0.5–0.6 串联，批量 8–12 个 seed 筛）→ 加风格分支 → 加 FaceID。
   - IPAdapter-Plus（人物）：0.75 起步，linear，start 0.0，end 0.8。
   - IPAdapter-Plus（风格，图1）：0.5 起步，weight_type style transfer，start 0.2，end 1.0。
   - FaceID Plus V2：0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）。
   - 叠加规则：一条脸分支 + 一条风格分支是经实测的组合，合计权重控制在约 1.3 以内；双人不得无遮罩堆四条满权重分支。
   - ControlNet（可选）：OpenPose 0.6–0.8 或 Union Canny/Depth 0.7，end 0.5–0.7；姿势图来自姿势草图或生成草稿的 DWPose，**不得从图2/3 生成**；没有姿势参考就跳过。
4. 修脸：底图 → 2 倍放大 → FaceDetailer（denoise 0.35–0.5，先 0.4；guide_size 768；bbox_threshold 0.5；feather ≥5；force_inpaint false）。脸换错只做蒙版局部重绘（该人物 FaceID/IPAdapter 分支，去噪 0.4–0.5），不整图重抽。手坏用 `hand_yolov8n.pt` 单独一遍，不加全局去噪。
5. 放大：4x-UltraSharp / NMKD 4× 再 0.5× 回缩（净 2×），或 Ultimate SD Upscale 分块；大图解码用 Tiled VAE；放大后不要再整图跑去噪 >0.5 的 KSampler。
6. 输出：Save Image（PNG，工作流嵌在元数据里，拖回画布可还原）；每张保留图记日志：底模、seed、IPAdapter 权重、去噪、FaceDetailer 参数。

### 扫表（锁定，验收线：脸 80% 像 + 画风 90% 像）
- 风格 0.4 / 0.5 / 0.6 × 人物 0.65 / 0.75 / 0.85，各 4 张；先定风格，再定人物。
- 停表条件：脸 80% + 画风 90% 达标，或扫表跑完；达标就停，不继续烧卡。
- Flux 对照组（如开）：PuLID 双分支各 0.6–0.8，FluxGuidance 2.5–3.5，Euler 20 步，CFG 1.0，1024 级，batch 1；OOM 则换 GGUF Q6/Q4 或加 `--lowvram`。

### 显存（16G 卡）
- 主路线：底模 6.5G + InstantID 适配器 1.69G（如用）+ ControlNet 2.5G + IPAdapter 0.67G + VAE/激活 ≈ 11–13G，可跑；**不要同时开两个 InstantID + 两个 ControlNet + 放大**，分步跑。
- 启动：16G 用默认 `--normalvram`，OOM 才用 `--lowvram`；batch 恒为 1；不要抄 8G 卡的 `--lowvram --use-pytorch-cross-attention --gpu-memory 7.0`。
- OOM 处理顺序：先降分辨率（1216×832 → 1024×768）→ 去掉风格分支 → 去掉 ControlNet → 再 `--lowvram`。

## 6. 提示词结构（锁定，18+ 只写一次）

正向（整块复制进 CLIP Text Encode）：

```
masterpiece, best quality, absurdres, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, 18+
adult woman with long white silver hair in a bun, red eyes, holding a pipa Chinese lute, dark blue dress with sheer white sleeves and gold jewellery, standing on the left, gentle expression
adult man with long black hair with white streaks, stern expression, white robe with black shoulder armour and gold tassels, black belt, standing on the right, calm confident pose
the two adults together in a bright palace hall, facing each other, natural poses, consistent faces, hair and costumes, warm lighting on skin and fabric
```

负向：

```
lowres, bad anatomy, bad hands, text, error, missing fingers, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry, deformed face, swapped face, duplicate person, checker background, black background, glitch, artefacts, plastic skin, 3d render, photorealistic
```

注意：不加 `1girl` / `1boy` 这类计数标签；服装词被忽略时只加权该词，如 `(dark blue dress with sheer white sleeves:1.2)`，不整体加权；风格分支压过人物时先把风格权重降到 0.4，再改词；左右顺序须与 IPAdapterRegional 遮罩 / PuLID 左右加载顺序一致。新图第一张的场景/动作/表情文字由用户定，**本文件不编造**，等用户给第一句提示词再跑。

## 7. 未确认项（租卡/下载前必须逐项打勾）

- [ ] 秋叶包当前版本：v1.7 / V3.7 / V8 / v9.5 说法冲突，以 B站秋葉aaaki 最新动态为准，不用第三方转载包；包内节点清单（IPAdapter-plus、ControlNet Aux、Impact Pack 等是否预装）以 Manager 核对为准。
- [ ] InsightFace AntelopeV2 能否认出图2、图3的动漫脸（红眼睛、长发、发髻、严肃表情可能认不出）。认不出就只用 IPAdapter-Plus，不算失败。
- [ ] Flux FP8 文件与大小冲突：11.9 GB（Kijai）vs 17.2 GB（Comfy-Org），以实际下载的 HF 仓库页为准。
- [ ] PuLID-Flux 在 16G 卡上的显存：18 GB（4090，FP16）vs 约 12 GB（8-bit 构建）说法冲突，按「可能 OOM」处理。
- [ ] ReActor + insightface 在云端 Python 版本下能否装（Python 3.13 编译风险最高；秋叶 V3.7 正是 Python 3.13）。本锁定方案已把 ReActor 降为最后手段，不依赖它。
- [ ] 底模定稿：Animagine vs WAI-Illustrious vs Illustrious XL——云端同提示词各跑 4 张对照再定，今天不能定死；用户点头才算定（见 §8）。
- [ ] 部分文件大小未核实：CLIP-ViT-H、IPAdapter 各文件、FaceID 文件、face_yolov8m.pt、放大模型、BiRefNet、EVA-CLIP——下载时以 HF/Civitai 页为准。
- [ ] 许可：Flux dev 非商业、Pony 改版 Fair AI、InstantID 仅研究用途、InsightFace 非商业——商用前再核对，本次个人测试先注明。

## 8. Gate 1 首审（1号 GLM-5.3-Flash）——未完成，原因如实记录

### 送审内容
2026-12-02 向方舟 API 发送的 Gate 1 一页大纲即本文件 §1–§6 的主张：主路线 SDXL Animagine + IPAdapter 风格 0.5 + 人物 0.75 + FaceID 0.7 加强 + IPAdapterRegional 双人 + 低去噪精修 + FaceDetailer + 2 倍放大；备选 WAI-Illustrious；Flux 只作对照；Pony 被否掉；角色 LoRA 不做。

### 三次调用结果（原文记录，未改写）

**第 1 次 — GLM-5.3-Flash（1号），`glm-5-3-flash-260828`：超时。**
- 工具：`~/workspace/custom-connectors/custom.volcano-ark/bin/chat.py`，60 秒超时，`urllib.error.URLError: <urlopen error timed out>`。未收到任何回复，未扣费可查（无返回体）。

**第 2 次 — GLM-5.3-Flash（1号），`glm-5-3-flash-260828`，重试（更短提示词）：404 ModelNotOpen。**
- 返回原文：`{"http_status": 404, "body": "{\"error\":{\"code\":\"ModelNotOpen\",\"message\":\"Your account [已脱敏] has not activated the model glm-5-3-flash-260828. Please activate the model service in the Ark Console. Request id: 0217961870683696a00aaadbf856d05e5e786a533a14422dddef5\",\"param\":\"\",\"type\":\"Not Found\"}}"}`
- 结论：**火山方舟账号 [已脱敏] 没有开通 GLM-5.3-Flash。** 1号首审员目前在 Ark 上不可用，不是提示词问题。

**第 3 次 — DeepSeek V4.1 Flash（2号），`deepseek-v4-1-flash-260910`（同提示词，替补审稿）：404 ModelNotOpen。**
- 返回原文：`{"http_status": 404, "body": "{\"error\":{\"code\":\"ModelNotOpen\",\"message\":\"Your account [已脱敏] has not activated the model deepseek-v4-1-flash-260910. Please activate the model service in the Ark Console. Request id: 02179618712082846c14d470d092c1c2bed457a462426b27acfdd\",\"param\":\"\",\"type\":\"Not Found\"}}"}`
- 结论：2号也未开通。

**第 4 次 — 豆包 Turbo（3号），`doubao-seed-2-1-turbo-260628`（替补审稿）：404 ModelNotOpen。**
- 返回原文：`{"http_status": 404, "body": "{\"error\":{\"code\":\"ModelNotOpen\",\"message\":\"Your account [已脱敏] has not activated the model doubao-seed-2-1-turbo-260628. Please activate the model service in the Ark Console. Request id: 021796187125936ba9f922dd9222ae26d697747c3d02688fe8f16\",\"param\":\"\",\"type\":\"Not Found\"}}"}`
- 结论：3号也未开通。此前同账号上唯一验证通过的是豆包 Pro（`doubao-seed-2-1-pro-260915`，2026-12-02 测试通过）；Lite（`doubao-seed-2-1-lite-260915`）同样是 ModelNotOpen。

### 我的回应（未采纳的替代方案，写清为什么没做）
- **没有用豆包 Pro 顶 Gate 1。** 任务指令明确：Gate 2 的豆包 Pro 这次先不送，等用户看完锁定清单再说。用 Pro 做 Gate 1 等于让终审员审自己的初稿，Gate 2 就失去独立审稿人，所以宁可让 Gate 1 空着，也不当场偷换。
- **没有用 Grok / Gemini 订阅 / Gemini API 6号。** Grok 99% 至 12月6日，Gemini 订阅无额度，6号是最后防线，只在 Gate 2 且两个订阅都用完时用。
- **没有因此改动锁定选型。** 三次失败都是「模型未开通」，不是方案被证伪；锁定清单的结论仍是 §0–§6 的版本，未经首审，状态为「待首审」，不是「已通过」。

### 等用户拍板的两件事
1. **底模主选：Animagine 还是 Pony？** 本文件锁定 Animagine 主选、Pony 不作主路线（理由见 §0 第 1 行）。用户最后点头才算定；如用户坚持 Pony，则 §1、§5、§6 须整套改回 Pony 口径（score 标签开头、CLIP skip 2、CFG 6–8）。
2. **Gate 1 怎么补？二选一：**
   - A）在火山方舟控制台开通 GLM-5.3-Flash（1号，¥0.80/2.80），开通后重送本文件 §1–§6 做首审；同时建议顺手开通 DeepSeek V4.1 Flash（2号）和 Turbo（3号），否则备用梯队 1–3 号全是摆设，只有 4 号 Pro 能用。
   - B）批准用已开通的豆包 Pro 临时顶 Gate 1（审完即定稿），但 Gate 2 终审须另找人（例如开通 Kimi K3.1 Pro 5号，或等 Grok 12月6日重置），不能由 Pro 既审初稿又审终稿。

## 9. 来源
- 豆包草稿：`comfyui-task-01-doubao-draft.md`（同目录）
- 深度调研：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md`（§1 秋叶包、§2 底模对比、§3 人物一致性、§4 风格统一、§5 完整工作流、§6 下载清单、§7 踩坑、§8 提示词；未核实项见该报告「Could not verify」）
- 方舟 API 调用记录：见 §8（模型 ID、Request id、返回原文均已记录）
