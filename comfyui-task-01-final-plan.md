# ComfyUI 任务 01 — 最终执行方案（文字定稿，停在 Gate 1）

- 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」
- 日期：2026-12-02（温哥华 2026-12-01 晚；本文件定稿 2026-12-02 13:13 CST 之后）
- 状态：**Gate 1 已完成，结论 KILL（2026-12-02 13:41 CST，豆包 Pro 首审）。方案作废，回到起点。Gate 2 未送，未租卡、未下载、未出图。详见 §6 和 comfyui-task-01-gate1-review.md。**
- **Gemini 模型铁律（用户 2026-12-02 13:30 CST，防 Auto 默认）：凡是 Gemini 网页版（Google AI Pro 订阅池）做的规划 / Gate 2 终审，必须手动选 Gemini 4 Neon（就是带 “New” 标志的那个最新模型），思考级别 High，绝不许用 Auto、绝不许用 Hydrogen。每次开新对话做规划/终审前，先确认模型选择器上显示的是 Neon，不是 Auto。** 2026-12-02 13:28 换岗后：Gate 1 首审 = 豆包 Pro（Ark API，实测通过），Gate 2 终审 = Gemini 网页版 Neon；GLM-5.3-Flash 因火山方舟未激活（豆包授权只认 +86 手机号）暂不使用，激活后再回 1号首审岗。
- 硬件：RTX 5070 Ti 16G，内存 64G。先在租来的同型号卡上跑通，再搬回本地同型号新电脑，全部文件须可搬运。
- 目标图：图1画风 + 图2（女，白发、琵琶、蓝白裙）+ 图3（男，黑白长发、白袍黑肩甲）统一出图；图4 为结果对标（别人模型已出的图），**只对标，不放进任何参考图节点**。新图第一张的场景/动作/表情文字由用户定，**本文件不编造**，等用户给第一句提示词再跑。
- 人物底线：提示词里只写一次「18+」，不叠加任何同义描述（见 §5）。
- 本文件依据：豆包初始草稿 `comfyui-task-01-doubao-draft.md`、深度调研 `~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md`、锁定选型 `comfyui-task-01-locked-selection.md`。与锁定选型冲突处以本文件为准，冲突裁决见锁定选型 §0。

---

## 1. 锁定版本 — 秋叶整合包 V3.2.7（最新版）

### 1.1 锁定的版本（用户 2026-12-02 ~13:13 CST 最终定调）

| 项目 | 锁定值 |
|---|---|
| 整合包 | **ComfyUI-aki-v3.2.7z**（用户称 V3.2.7；即包版本 v3.2，文件后缀 .7z，不是另一个 v3.2.7 版本号） |
| 包大小 / 日期 | **2.8G，2026-08-06 19:33** |
| ComfyUI 核心 | **v0.30.2** |
| Python | **3.13.11** |
| Torch | **2.13.0+cu130** |
| 更新内容 | 升级 Python 3.13、最新 Torch、最新 ComfyUI，支持目前所有最新模型，包括 Minimax H3；Minimax H3 模型已传网盘 |
| 下载 | 夸克 https://pan.quark.cn/s/64b808baa960，解压密码 `bilibili-秋葉aaaki` |
| 唯一来源 | 秋葉aaaki，Bilibili 空间 https://space.bilibili.com/12566101（UID 12566101）。只认他这个空间 / 置顶链接，不用第三方转载包、同名账号、改包 |
| 不要用的 | **v3.7z 在「旧版本」文件夹里，不是最新**（与 v1.6 / v1.7 / v2 同列）。用户 13:08 只看到 V3.7 和 V2.7，是因为他在看「旧版本」文件夹；复核确认 v3.2 在上一层 ComfyUI-aki 根目录，要上一层才看到 |

### 1.2 版本核实说明（诚实记录）

- 夸克分享页实查（browser，2026-12-02 13:05–13:07，复核 13:08–13:09，未下载/未登录/未付费）：分享者“秋*的分享”，**共 35 个文件 66.5G，永久有效**。主文件确为 `ComfyUI-aki-v3.2.7z`（2.8G），位于 ComfyUI-aki 根目录。
- **夸克页面本身没有任何版本说明、更新日志、ComfyUI / Python / Torch 版本文字。** v0.30.2 / Python 3.13.11 / Torch 2.13.0+cu130 只来自用户发来的更新文字，未在页面上核实到。以用户发来的这份更新文字为准，不用二次来源的 v1.7 / V3.7 / V8 / v9.5 等说法替代。
- 浏览深层文件夹时页面底部出现过“账号涉嫌违规已被封禁”提示，未影响文件列表读取，未尝试保存/转存/下载。

### 1.3 这个版本相对锁定选型改变了什么

| 项目 | 锁定选型之前的状态 | 本文件定稿 |
|---|---|---|
| 包版本 | v1.7 / V3.7 / V8 / v9.5 说法冲突，未锁定 | **锁定 v3.2（ComfyUI-aki-v3.2.7z），核心 v0.30.2** |
| 核心版本 | 二次调研里写过 ComfyUI v0.37 / Torch CUDA 13.0（那是 V3.7 那套的说法） | 以用户更新文字为准：**核心 v0.30.2，Torch 2.13.0+cu130**。不要再把 v0.37 当成本包的核心版本 |
| Python 3.13 风险 | 已知：ReActor / insightface 在 Python 3.13 下可能装不上 | **不变，且必须在 v3.2 这个确切版本上实测。** 主路线本来就不依赖 ReActor（见 §4），所以这个风险不堵死主路线，只影响“换脸收尾”这条备用路 |
| Minimax H3 | 只知道“模型已传网盘” | 实查确认在 models 文件夹里（见 §2），但**本次任务不用，列入 DEFERRED**（见 §3） |
| 下载策略 | “租卡前全部下好” | **改成分层：MUST（云端测试必需）/ LATER（本地或触发条件后才下）/ DEFERRED（本次不用）**，见 §3。用户现在不下任何东西，等新电脑到了才下本地包；云端只下 MUST 组 |

### 1.4 Python 3.13 / ReActor 风险与备用方案

- 风险：ReActor 依赖 insightface，insightface 0.7.3 在 Python 3.13 下编译有坑（`Python.h` 报错之类），秋叶 v3.2 正是 Python 3.13.11。**上云/上本地机第一件事就是实测 ReActor + insightface 能不能装**，装不上不算方案失败。
- 备用（已锁定，不用现想）：主路线用 **IPAdapter-Plus 主力 + FaceID Plus V2 加强**，本来就没有 ReActor 的位置。ReActor 只在“脸换错、FaceDetailer 修不好”的最后一步才用；它装不上时，改用**蒙版局部重绘**（该人物 FaceID / IPAdapter 分支，去噪 0.4–0.5，只重绘脸部蒙版），不整图重抽，不死磕安装。
- 云端注意：秋叶包是 **Windows 包**。Vast.ai 云端是 Linux Docker 官方 ComfyUI 模板（`vastai/comfy`，CUDA 13.2，端口 8188），**不能跑秋叶的 .exe 启动器**。云端做法：用 Vast 官方模板作底，用 ComfyUI-Manager 装同样的节点，按同样目录放同样的模型——**抄秋叶的节点清单和工作流，不搬秋叶 .exe 上 Linux**。本地新电脑（Windows）到了之后，才解压 v3.2.7z 原包跑。

---

## 2. 夸克分享页文件夹逐个讲清楚（实查内容，用 / 不用）

分享页根目录只有一个文件夹：**ComfyUI-aki**（4 项，2026-08-06 19:33）。

### 2.1 ComfyUI-aki 根目录（4 项）

| 文件夹 / 文件 | 内容 | 本次任务用不用 | 原因 |
|---|---|---|---|
| `ComfyUI-aki-v3.2.7z`（2.8G，2026-08-06 19:33） | **整合包本体，最新版** | **LATER — 本地新电脑到了才下** | 用户现在不下；云端 Linux 也跑不了它的 .exe。本地 Windows 机到了后解压到不含中文/空格的路径（例 `D:\AI_Tools\ComfyUI-AKI`，不要放 C 盘 / Program Files），双击 `绘世启动器.exe`，浏览器开 http://127.0.0.1:8188。包本身不带底模，装好后还要放 §3 的模型 |
| `models`（文件夹，5 项） | 见 2.2 | 部分 DEFERRED，见 2.2 | 里面 Minimax H3、SD1.5 ControlNet、anything-v5 都不是本次 SDXL 路线要用的；不要整文件夹照单全下 |
| `入门工作流`（文件夹，2 项） | `工作流-基础文生图.json`（44.4K）、`工作流-放大.json`（22.9K），均为 2024-01-17 | **参考，不直接用** | 可作起点对照；本次主工作流从秋叶包内 Workflow → Browse Templates → **文生图**起步，另存为 `char_style_unify_sdxl.json`，再按 §4 加 IPAdapter 分支。入门那两个是 2024 年的旧 JSON，不要直接当成本任务的工作流 |
| `旧版本`（文件夹，4 项） | 见 2.3 | **不用** | 旧包，只留作回退参考 |

### 2.2 models 文件夹（5 项）

| 文件夹 / 文件 | 内容（实查） | 本次任务用不用 | 原因 |
|---|---|---|---|
| `ControlNet`（14 项，均为 .safetensors，均为 689.1M，2024-01-17） | `control_v11p_sd15_ip2p`、`_shuffle`、`control_v11f1e_sd15_tile`、`control_v11f1p_sd15_depth`、`control_v11p_sd15_canny`、`_inpaint`、`_lineart`、`_mlsd`、`_normalbae`、`_openpose`、`_scribble`、`_seg`、`_softedge`、`control_v11p_sd15s2_lineart_anime` | **DEFERRED — 不用** | 全是 **SD 1.5** 的 ControlNet，不能用在 SDXL 上。本次 SDXL 只用一个 ControlNet Union SDXL 1.0（`diffusion_pytorch_model_promax.safetensors`，约 2.5G，HF 下，见 §3 MUST 组），不要下这 14 个（合计约 9.6G） |
| `diffusion_models`（1 项） | `minimax_h3_fl2va_pruned_int8_convrot.safetensors`，**19.5G**，2026-08-06 19:47 | **DEFERRED — 不用** | Minimax H3 是视频/新模型路线，与本次 SDXL Animagine 出静帧图的任务无关。19.5G 很大，下了也占云端磁盘和时间，不下 |
| `text_encoders`（1 项） | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`，**14.6G**，2026-08-06 19:47 | **DEFERRED — 不用** | Minimax H3 的配套文本编码器，同上，本次不用 |
| `vae`（3 项） | `flux-ae.safetensors`（319.8M）、`minimax_h3_audio_vae_fp32.safetensors`（577.2M）、`minimax_h3_video_vae_fp16.safetensors`（4.9G），均为 2026-08-06 | **DEFERRED — 不用** | flux-ae 是 Flux 的 VAE（Flux 只作对照组，且对照组用 `ae.safetensors`，见 §3 LATER 组，不用这个）；两个 minimax VAE 是 H3 视频/音频用的，本次不用 |
| `anything-v5-PrtRE.safetensors`（2G，2024-01-17） | SD 1.5 底模 Anything V5 | **DEFERRED — 不用** | SD 1.5，画质/分辨率上限低，图1 是 1536×1024 高清厚涂，SD 1.5 追不上；本次主路线是 SDXL，不下 |

### 2.3 旧版本文件夹（4 项，均为 .7z）

| 文件 | 大小 / 日期 | 用不用 |
|---|---|---|
| `ComfyUI-aki-v1.6.7z` | 3G，2026-01-19 | 不用 |
| `ComfyUI-aki-v1.7.7z` | 3.7G，2026-01-19 | 不用 |
| `ComfyUI-aki-v2.7z` | 3.3G，2026-08-06 19:29 | 不用 |
| `ComfyUI-aki-v3.7z` | 2.5G，2026-08-06 19:32 | **不用。不要把它当最新。** 它的日期比根目录的 v3.2（19:33）还早一分钟，且明确放在“旧版本”里 |

---

## 3. 下载清单（分 MUST / LATER / DEFERRED）

规则：**只下 MUST 组上云；LATER 组等触发条件；DEFERRED 组本次一律不下。** 全部文件放标准 ComfyUI 目录（`ComfyUI\models\…`），云端放在 `/workspace/ComfyUI/models/…`，本地与云端路径对应，方便搬运。工作流 JSON 与处理好的参考图（PNG）放包旁边的文件夹，随包一起拷，不要只放云端。

### 3.1 MUST — 云端租卡测试必需（租卡当天按此表下载）

| # | 文件（exact） | 大小（已核实 / 未核实） | 来源 | 放哪里 | 为什么必须 |
|---|---|---|---|---|---|
| M1 | `animagine-xl-4.0-opt.safetensors` | **6.94 GB（已核实）** | HF `cagliostrolab/animagine-xl-4.0` | `models/checkpoints/` | 主底模，见 §4 |
| M2 | `sdxl_vae.safetensors` | **335 MB（已核实）** | HF `stabilityai/sdxl-vae` | `models/vae/` | 条件必需：颜色发灰时才用，不要与内置 VAE 双开 |
| M3 | `CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors` | 未核实（以 HF 页为准；HF 原名 `models/image_encoder/model.safetensors`，下载后改名） | HF `h94/IP-Adapter` | `models/clip_vision/` | IPAdapter 的 CLIP Vision 编码器，没有它风格/人物分支都跑不起来 |
| M4 | `ip-adapter-plus_sdxl_vit-h.safetensors` | 未核实（以 HF 页为准） | HF `h94/IP-Adapter` `sdxl_models/` | `models/ipadapter/` | 人物 + 风格分支的主力模型 |
| M5 | `ip-adapter-plus-face_sdxl_vit-h.safetensors` | 未核实（以 HF 页为准） | HF `h94/IP-Adapter` `sdxl_models/` | `models/ipadapter/` | Face 模型，FaceID 分支用 |
| M6 | `ip-adapter-faceid-plusv2_sdxl.bin` + `ip-adapter-faceid-plusv2_sdxl_lora.safetensors` | 未核实（以 HF 页为准） | HF `h94/IP-Adapter-FaceID` | `models/ipadapter/` + `models/loras/` | FaceID Plus V2 加强（只在 InsightFace 认出脸时用，见 §4） |
| M7 | `diffusion_pytorch_model_promax.safetensors`（ControlNet Union SDXL 1.0） | **约 2.5 GB（已核实约数）** | HF `xinsir/controlnet-union-sdxl-1.0` | `models/controlnet/` | 唯一要用的 SDXL ControlNet（OpenPose / Canny / Depth 合一）；只在需要锁姿势时用 |
| M8 | `face_yolov8m.pt` | 未核实（MB 级） | Bingsu / adetailer，经 HF / Manager | `models/ultralytics/bbox/` | FaceDetailer 的脸检测器 |
| M9 | `4x-UltraSharp.pth`（只下这一个放大模型，不要同时下 M9 和 M10） | 未核实（以来源页为准） | HF / Civitai 放大模型 | `models/upscale_models/` | 2 倍放大用；备选 M10 只在 M9 效果差时换，不并行下 |
| M10（备选） | `4x_NMKD-Superscale-SP_178000_G.pth` | 未核实 | HF `4x_NMKD-Superscale-SP_178000_G` | `models/upscale_models/` | M9 的替代，二选一 |
| M11 | BiRefNet 模型 `BiRefNet-general` / `BiRefNet_toonout` | 未核实（以 HF 页为准） | HF `ZhengPeng7/BiRefNet` / `ViperYX/BiRefNet` | `models/BiRefNet/`（按插件要求） | 抠图：图2/图3 先抠干净再进 IPAdapter；动漫内容优先用 `BiRefNet_toonout` |
| M12 | InsightFace `antelopev2`（解压后的文件夹） | 未核实（以 HF 页为准） | HF `MonsterMMORPG/tools` | `models/insightface/models/antelopev2/` | FaceID / InstantID / PuLID 的人脸检测；认不出动漫脸也不堵死主路线（见 §4） |
| M13 | EVA-CLIP `EVA02_CLIP_L_336_psz14_s6B.pt` | 未核实（首次用 PuLID 时自动下载，或 HF `QuanSun/EVA-CLIP`） | HF `QuanSun/EVA-CLIP` / 自动下载 | 按包要求放 HF 缓存 / `models/clip/` | PuLID 要用；主路线先不用 PuLID 时可暂缓，但第一次 PuLID 测试前必须有 |

**MUST 组大小合计：已核实部分 6.94 + 0.335 + 约 2.5 = 约 9.8 GB；加上 M3–M6、M8、M9、M11–M13 这些未核实大小的文件，预计 MUST 组总计约 13–15 GB（以实际下载页为准，不要把估算当成实测）。** 加上 Vast 模板本身和输出空间，200G 盘绰绰有余。**不要下任何 Flux FP16、不要下 24G 工作流、不要下 SD 1.5 模型。**

节点（云端用 ComfyUI-Manager 装，装完核对，缺的再装；本地 v3.2 包内先核对是否已预装）：`ComfyUI_IPAdapter_plus`（cubiq）、`ComfyUI-Impact-Pack` + `Impact-Subpack`（FaceDetailer；Subpack 自 v8.0 起独立安装）、`comfyui_controlnet_aux`、BiRefNet / Rembg 抠图节点、`Ultimate SD Upscale`（可选）、`ComfyUI-Manager` 本身（没有就先装它）。

### 3.2 LATER — 不下上云，等触发条件或等本地新电脑

| # | 文件 | 大小 | 来源 | 放哪里 | 触发条件 |
|---|---|---|---|---|---|
| L1 | `ComfyUI-aki-v3.2.7z`（秋叶包本体） | **2.8G** | 夸克 https://pan.quark.cn/s/64b808baa960，密码 `bilibili-秋葉aaaki` | 本地新电脑，解压到不含中文/空格的路径 | **本地新电脑到了才下。** 云端不用它（Windows 包上不了 Linux） |
| L2 | `waiIllustriousSDXL_v160.safetensors` | 约 6–7 GB（未核实，以 Civitai 页为准） | Civitai 827184 v16.0 | `models/checkpoints/` | 备选 A：Animagine 出图太扁、太“干净动漫”、不够厚涂时，同提示词同 seed 各跑 4 张对照再定。不要用 v17 替代 v16 |
| L3 | `Illustrious-XL-v1.0.safetensors` | **6.94 GB** | HF `OnomaAIResearch/Illustrious-XL-v1.0` | `models/checkpoints/` | 备选 A 同上，二选一，先试 L2 再试 L3，不要两个同时下 |
| L4 | `ip-adapter.bin`（InstantID）+ `diffusion_pytorch_model.safetensors`（InstantID ControlNet，2.5 GB） | 1.69 GB + 2.5 GB | HF `InstantX/InstantID` | `models/instantid/` + `models/controlnet/` | 只在测试 InstantID 特写脸时下；主路线不用 InstantID 作主力 |
| L5 | `ip-adapter_pulid_sdxl_fp16.safetensors` / `pulid_v1.1.safetensors` | 984 MB | HF `guozinan/PuLID` | `models/pulid/` | 只在 PuLID SDXL 测试时下 |
| L6 | Flux 对照组：`flux1-dev-fp8.safetensors`（**11.9 GB Kijai 单 transformer 或 17.2 GB Comfy-Org 一体包——冲突，未核实，以实际 HF 仓库页为准**）+ `t5xxl_fp8_e4m3fn.safetensors`（4.89 GB）+ `clip_l.safetensors`（约 0.25 GB）+ `ae.safetensors`（约 0.34 GB）+ `pulid_flux_v0.9.1.safetensors`（1.14 GB） | 合计约 17–18 GB（按 Kijai 口径） | HF `Kijai/flux-fp8` / `Comfy-Org/flux1-dev` 等 | `models/diffusion_models/` / `models/text_encoders/` / `models/vae/` / `models/pulid/` | **只在 SDXL 两轮扫表仍达不到图1质量时才开 Flux 对照。** 不要一上来两条线并行烧卡。Flux FP16（约 23.8 GB）永远不下 |
| L7 | `FLUX.1-dev-Controlnet-Union`（InstantX，可选） | 未核实 | HF `InstantX/FLUX.1-dev-Controlnet-Union` | `models/controlnet/` | 只在开 Flux 对照且需要 ControlNet 时下 |

**LATER 组小计（只算一定会发生的 L1）：2.8 GB。** L2–L7 全部是条件触发的，触发一个才下一个，不要提前全下。

### 3.3 DEFERRED — 本次任务不用，不下

| # | 文件 / 文件夹 | 大小 | 来源 | 为什么不用 |
|---|---|---|---|---|
| D1 | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` | **19.5G** | 夸克 models/diffusion_models | Minimax H3 视频/新模型路线，与本次 SDXL 静帧出图无关 |
| D2 | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | **14.6G** | 夸克 models/text_encoders | Minimax H3 配套文本编码器，同上 |
| D3 | `minimax_h3_audio_vae_fp32.safetensors` + `minimax_h3_video_vae_fp16.safetensors` | 577.2M + **4.9G** | 夸克 models/vae | Minimax H3 音频/视频 VAE，本次不用 |
| D4 | `flux-ae.safetensors` | 319.8M | 夸克 models/vae | Flux 的 VAE；Flux 对照组用 L6 里的 `ae.safetensors`，不用夸克这个 |
| D5 | ControlNet SD1.5 14 个文件（`control_v11p_sd15_*` 等） | 各 689.1M，合计 **约 9.6G** | 夸克 models/ControlNet | 全是 SD 1.5 的，不能用在 SDXL 上 |
| D6 | `anything-v5-PrtRE.safetensors` | **2G** | 夸克 models | SD 1.5 底模，画质上限低，本次不用 |
| D7 | 旧版本 4 个包：v1.6（3G）+ v1.7（3.7G）+ v2（3.3G）+ v3（2.5G） | 合计 **12.5G** | 夸克 ComfyUI-aki/旧版本 | 旧包，不是最新；v3.7 不要当最新 |

**DEFERRED 组大小合计：约 63.7 GB（即夸克分享 66.5G 里除 v3.2.7z 2.8G 之外的全部；按单项加总约 64.1G，四舍五入差异来自各文件 MB/GB 换算，以上以分享页总数 66.5G 为准）。** 也就是说：夸克那个 66.5G 的分享，本次任务真正要的只有 **2.8G 的 v3.2.7z**，其余 63.7G 都不要下。

**三组总账（一句话）：MUST 约 13–15 GB（云端）+ LATER 确定项 2.8 GB（本地包）+ DEFERRED 约 63.7 GB（不下）。**

---

## 4. 锁定工作流（Animagine 主路线）

### 4.1 路线定稿

- **主路线：SDXL — Animagine XL 4.0 Opt，文生图从头生成，绝不用图2/图3作图生图源图，绝不训角色 LoRA。**
- 底模：`animagine-xl-4.0-opt.safetensors`，6.94 GB，HF `cagliostrolab/animagine-xl-4.0`。SDXL 1.0 重训，840 万张动漫图，干净厚涂现代动漫风，CreativeML Open RAIL++-M 许可，IPAdapter / InstantID / PuLID / ControlNet / FaceDetailer 全套可用，1024 级底图峰值约 8 GB，16G 卡有余量。
- 备选 A（同节点，只换底模）：WAI-Illustrious v16 / Illustrious XL v1.0（触发条件见 §3.2 L2/L3）。备选 B（只作对照）：Flux.1-dev FP8 + PuLID Flux II（触发条件见 §3.2 L6）。
- **Pony Diffusion V6 XL 不作主路线**（锁定选型 §0 裁决 1）：提示词口径不同（score 标签开头、CLIP skip 2），换到底模上易糊；只在 Animagine + Illustrious 都失败时才做一次对照测试。如用户最终坚持 Pony，§4.4、§5 须整套改回 Pony 口径（见 §6 开放决定 1）。
- **LoRA：主路线先不用任何 LoRA。** 角色 LoRA 不做（图2、图3各只有 1 张可用图，训练要 20–50 张，1 张只会过拟合到单张姿势和棋盘格/黑底上）。风格 LoRA 只在底模 + IPAdapter 仍不够像图1时才考虑，且只用明确标注 Illustrious / NoobAI / SDXL 的，权重 0.4–0.7 起步，单张测试、每档 0.1 往上加，禁止一次上 0.8。**没有找到经实测的、配 Animagine 4.0 Opt 的中式奇幻风格 LoRA，清单里不写具体 LoRA 名，不编造。** Pony 专属 LoRA 不得直接用到 Animagine / Illustrious 上。

### 4.2 预处理（生成之前，先把图处理干净）

0. 图2、图3用 **BiRefNet** 抠图（动漫内容用 `BiRefNet_toonout`；background Alpha，sensitivity 1，refine_foreground true），存 **PNG 带透明，绝不用 JPG**（JPG 没有 alpha，抠出来的图存成 JPG 会糊上黑底，棋盘格又回来）。
   - 产出：`A_face.png`、`A_full.png`、`B_face.png`、`B_full.png`（A = 图2 女，B = 图3 男）。脸图：紧裁正方形，脸居中、眼鼻口可见、头发不遮脸；全身图：全身抠图，放透明/中性底上。
   - 图1另存 `style_ref.png`（整幅，不要裁成脸；风格分支要的是整幅画）。
   - 图4 只作对标，**不放进任何参考图节点**。
   - 棋盘格如果还残留在发丝/薄纱/琵琶上：不要靠加 IPAdapter 权重盖过去；用蒙版把人物合成到纯色中性灰底上再进 IPAdapter，或对 FaceID / PuLID 只用紧裁脸图（背景在那不重要）。
1. 模板：秋叶包内 Workflow → Browse Templates → **文生图**，另存为 `char_style_unify_sdxl.json`；图生图模板只用于低去噪精修。

### 4.3 生成链路（一次只开一个变量，按顺序加分支）

| 步骤 | 内容 | 参数（锁定） |
|---|---|---|
| 加载器 | Checkpoint Animagine；CLIP Vision ViT-H；IPAdapter Unified Loader（plus）每分支一个；FaceID 用 Unified Loader FaceID（FACEID_PLUS_V2）；InsightFace 只在用 FaceID / InstantID / PuLID 时加载 | 文件名必须与 §3 完全一致，否则 Unified Loader 认不到 |
| 底图 | 先单人后双人：A 单人 → B 单人 → A+B 双人 → 加风格分支 → 加 FaceID | 每步只验证一步，不要一次全开 |
| 采样 | Euler a，25–28 步，CFG 5，底图 1216×832（双人）/ 832×1216（单人测试）/ 1024×1024（安全默认），batch 1，seed 先随机筛、定稿后固定 | 不要直接 1536×1024 出图（SDXL 在 1024 级训练，直接大图会出重复人物、构图怪） |
| 人物分支 | IPAdapter-Plus，图2/图3 抠图 | **0.75 起步，扫 0.65 / 0.75 / 0.85**；linear，start 0.0，end 0.8 |
| 风格分支 | IPAdapter-Plus，图1 整幅，单独分支 | **0.5 起步，扫 0.4 / 0.5 / 0.6**；weight_type style transfer，start 0.2，end 1.0 |
| FaceID 加强 | FaceID Plus V2，每人一条 | **0.7**，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；**只在 InsightFace 认出动漫脸时用，认不出就只用 IPAdapter-Plus，不算失败** |
| 双人 | IPAdapterRegional + 左右遮罩（每人一条分支，各控一边） | Plus 各 0.6–0.7，FaceID 各 0.6–0.7；没有 Regional 节点时，两条 Plus 分支各降到 0.5–0.6 串联，批量 8–12 个 seed 筛，锁定脸没换边的那个 seed |
| 叠加规则 | 一条脸分支 + 一条风格分支是经实测的组合，合计权重控制在约 1.3 以内；双人不得无遮罩堆四条满权重分支 | 风格压过人物时先把风格降到 0.4，再改词 |
| ControlNet（可选） | OpenPose 0.6–0.8 或 Union Canny / Depth 0.7，end 0.5–0.7 | 只在需要锁姿势时用；姿势图来自姿势草图或生成草稿的 DWPose，**不得从图2/3 生成**；没有姿势参考就跳过 |
| 精修 | 底图 → 2 倍放大 → FaceDetailer | 精修去噪 **0.35–0.5，先 0.4**；FaceDetailer guide_size 768，bbox_threshold 0.5，feather ≥5，force_inpaint false |
| 放大 | 4x-UltraSharp / NMKD 4× 再 0.5× 回缩（净 2×），或 Ultimate SD Upscale 分块（tile 1024，OOM 降到 384，去噪 0.2–0.35）；大图解码用 Tiled VAE | 1216×832 → 2432×1664；放大后不要再整图跑去噪 >0.5 的 KSampler |
| 修脸 | 脸换错只做蒙版局部重绘（该人物 FaceID / IPAdapter 分支，去噪 0.4–0.5），不整图重抽；手坏用 `hand_yolov8n.pt` 单独一遍，不加全局去噪 | ReActor 只作最后手段（见 §1.4） |
| 输出 | Save Image（PNG，工作流嵌在元数据里，拖回画布可还原）；每张保留图记日志：底模、seed、IPAdapter 权重、去噪、FaceDetailer 参数 | 工作流 JSON 与参考图 PNG 随包一起备份 |

### 4.4 显存（16G 卡）与 OOM 处理

- 主路线峰值约 11–13G，可跑；**不要同时开两个 InstantID + 两个 ControlNet + 放大**，分步跑。启动用默认 `--normalvram`，OOM 才用 `--lowvram`；batch 恒为 1；不要抄 8G 卡的 `--lowvram --use-pytorch-cross-attention --gpu-memory 7.0`。
- OOM 处理顺序：先降分辨率（1216×832 → 1024×768）→ 去掉风格分支 → 去掉 ControlNet → 再 `--lowvram`。
- Flux 对照组（如开）：PuLID 双分支各 0.6–0.8，FluxGuidance 2.5–3.5，Euler 20 步，CFG 1.0，1024 级，batch 1；OOM 则换 GGUF Q6/Q4 或加 `--lowvram`。PuLID-Flux 在 16G 卡上的显存说法冲突（12G vs 18G），按“可能 OOM”处理。

### 4.5 扫表与验收（锁定）

| 扫表 | 取值 | 说明 |
|---|---|---|
| 风格 × 人物 | 风格 0.4 / 0.5 / 0.6 × 人物 0.65 / 0.75 / 0.85，各 4 张 | 先定风格，再定人物 |
| 验收线 | **脸 80% 像 + 画风 90% 像** | 达标就停，不继续烧卡；或扫表跑完就停，然后汇报，不一直烧 GPU |
| 停表条件 | 脸 80% + 画风 90% 达标，或扫表跑完 | 用户是最终验收人：Muse 每轮只呈上最好的 2–3 张候选，不呈几十张 |

### 4.6 Muse 逐图复查循环（谁看图、谁调参数）

- **Muse 做逐图循环**：Muse 能看输出图，对照图1画风 + 图4对标，打分（风格 / 脸），按扫表调参数，跑下一批，任务进行中每 10 分钟巡查一次。
- API 文字审稿人（GLM-Flash 1号 Gate 1、豆包 Pro 4号 Gate 2）只审方案/参数/提示词的文字，看不到像素；Muse 把看图发现翻译成文字给他们。
- 执行在云端 GPU 上由 Muse 经 Vast / ComfyUI 浏览器 + 工作流 JSON 驱动；Antigravity / Cursor 只准备执行包，不直接跑云端 GPU。
- 常见翻车与修法：脸漂 → 人物权重降 0.05 或加 FaceID；画风漂 → 风格权重降到 0.4；服装变色 → 提示词里服装描述逐字复核，再把 Plus 加 0.05–0.1，不要一次跳到 1.0；手坏 → hand 检测器单独修，不加全局去噪；两人换脸换边 → 蒙版局部重绘，不要整图重抽。

---

## 5. 提示词结构（锁定，18+ 只写一次）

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

注意：**「18+」只出现一次，不加 `娃娃脸`、`少女` 等同义描述。** 不加 `1girl` / `1boy` 这类计数标签；服装词被忽略时只加权该词，如 `(dark blue dress with sheer white sleeves:1.2)`，不整体加权；左右顺序须与 IPAdapterRegional 遮罩 / PuLID 左右加载顺序一致。**新图第一张的场景/动作/表情文字由用户定，本文件不编造。**

---

## 6. Gate 1 状态 — 未通过（诚实记录，这是唯一卡住签字的事）

**Gate 1 没有通过，也没有“算通过”。本方案是“待首审”状态，不是“已通过”。**

### 6.1 四次调用结果（原文记录，未改写）

火山方舟账号 **[已脱敏]**，工具 `~/workspace/custom-connectors/custom.volcano-ark/bin/chat.py`：

1. **GLM-5.3-Flash（1号），`glm-5-3-flash-260828`：超时。** 60 秒超时，`urllib.error.URLError: <urlopen error timed out>`。未收到任何回复。
2. **GLM-5.3-Flash（1号），重试（更短提示词）：404 ModelNotOpen。** 返回原文：`Your account [已脱敏] has not activated the model glm-5-3-flash-260828. Please activate the model service in the Ark Console.`
3. **DeepSeek V4.1 Flash（2号），`deepseek-v4-1-flash-260910`：404 ModelNotOpen。** 同上，账号未开通该模型。
4. **豆包 Turbo（3号），`doubao-seed-2-1-turbo-260628`：404 ModelNotOpen。** 同上，账号未开通该模型。

结论：**1–3 号在 Ark 上都未开通，不是提示词问题，也不是方案被证伪。** 此前同账号上唯一验证通过的是豆包 Pro（`doubao-seed-2-1-pro-260915`，2026-12-02 测试通过，83 tokens）；Lite 同样是 ModelNotOpen。

### 6.2 为什么没用豆包 Pro 顶 Gate 1

任务指令明确：Gate 2 的豆包 Pro 这次先不送。用 Pro 做 Gate 1 等于让终审员审自己的初稿，Gate 2 就失去独立审稿人，所以宁可让 Gate 1 空着，也不当场偷换。也没有用 Grok（99%，12月6日重置）、Gemini 订阅、Gemini API 6号（最后防线，只在 Gate 2 且两个订阅都用完时用）。

### 6.3 等用户拍板的两个开放决定（签不了字就卡在这里）

1. **底模主选：Animagine 还是 Pony？** 本文件锁定 Animagine 主选、Pony 不作主路线（理由见 §4.1）。用户最后点头才算定；如用户坚持 Pony，则 §4、§5 须整套改回 Pony 口径（score 标签开头、CLIP skip 2、CFG 6–8）。
2. **Gate 1 怎么补？二选一，用户还没选：**
   - **A）在火山方舟控制台开通 GLM-5.3-Flash（1号，¥0.80/2.80），开通后重送本文件 §1–§5 做首审；同时建议顺手开通 DeepSeek V4.1 Flash（2号）和 Turbo（3号），否则备用梯队 1–3 号全是摆设，只有 4 号 Pro 能用。**
   - **B）批准用已开通的豆包 Pro 临时顶 Gate 1（审完即定稿），但 Gate 2 终审须另找人（例如开通 Kimi K3.1 Pro 5号，或等 Grok 12月6日重置），不能由 Pro 既审初稿又审终稿。**

在用户选 A 或 B 之前，**不要租卡、不要下载、不要出图**——这是用户定的顺序（见 §7）。

---

### 6.4 Gate 1 实际结果 — KILL（2026-12-02 13:41 CST，已跑完，不是未动）

- 审稿人：豆包 Pro（doubao-seed-2-1-pro-260915，Ark API），顶替未开通的 GLM。调用第1-2次因 helper 超时（60/120秒）失败，第3次改用流式调用、超时放宽到300秒，耗时247秒成功。用量 prompt 1,296 / completion 10,628 / 总计 11,924 tokens。完整报告见 `comfyui-task-01-gate1-review.md`。
- 结论：**KILL — 方案核心前提不符合技术事实，无局部修补空间。** 3个最强反对：(1)封禁单图 LoRA 是错误认知，IPAdapter+FaceID 天花板约60-70%达不到脸80%验收线；(2)双人静态左右遮罩匹配不了文生图随机站位，ID串模；(3)秋叶 v3.2 Python 3.13.11 与云端 Vast 模板版本对不上，仅抄节点清单跑不通。
- 关键主张核查10条：通过1条，存疑5条，不成立4条。
- 按对抗性审核规则：核心主张失败 = 否决整份草稿，不打补丁；停止，回到起点，向用户汇报，不要送去执行、不要租卡、不要下载。Gate 2 不送。
- 重启必须先回答的5个问题见 gate1-review.md §5：单图 LoRA 是否可行（实证）、双人同框用什么方法锁人、云端 Python/Torch 如何对齐 v3.2、验收线如何量化、底模 Animagine vs Pony 及分辨率选择需要可复现对照。
- 注意：审稿人部分数字（如60-70%天花板、14-16G峰值）本身无来源，重启时需实测验证，不能直接当事实引用；但 KILL 结论按规则不由协调员推翻。

## 7. 明天早上温哥华时间租卡准备顺序（用户定的顺序，一步都不能乱）

用户指令：**① 先把文字锁死（就是本文件）② 再租 GPU ③ 再下载；他会等到下载这一步做完再睡。** 明天早上他醒来叫 Muse，Muse 才开始，不要提前租、提前充、提前注册。

### 7.1 ① 文字已锁死（本文件）

- 版本：秋叶 v3.2（§1）；底模 Animagine 主选（§4.1）；LoRA 不用（§4.1）；节点清单（§3.1）；扫表与验收（§4.5）；提示词结构（§5）；Gate 1 待补（§6）。
- 仍缺用户点头的两件事：底模 Animagine vs Pony（§6.3-1）、Gate 1 选 A 还是 B（§6.3-2）。这两件没定之前，只做文字准备，不进入 ②。

### 7.2 ② 租 GPU（Vast.ai）

- 平台：**Vast.ai**，卡：**RTX 5070 Ti**，**on-demand（不要 spot）**，可靠性 **≥98%**（有条件选 ≥99% / DLPerf ≥75 的均衡款），磁盘 **200GB**，模板：官方 **ComfyUI 模板 `vastai/comfy`**（CUDA 13.2，ComfyUI-Manager 预装，工作区 `/workspace`，模型放 `/workspace/ComfyUI/models/`），端口 **8188**。
- 注册：邮箱 + 密码（或 Google / GitHub），**租之前必须先验证邮箱**，表格里没见到要手机号/身份证。**这一步要用户本人在场**（邮箱验证 + 付款），Muse 不能在他睡觉时替他租。
- 充值：Billing → Add Credit，**最低 $5**；信用卡经 Stripe / BitPay / Crypto.com，**没有 PayPal**。**首次充值建议 $20–30**（或 $10 + 自动续费）：按约 $0.24/小时算，24 小时连续跑约 $5.76/天，3 天约 $17.3，5 天约 $28.8；$10 只够约 41 小时连续跑。测试期每天约 4 小时的话，GPU 时间本身只要 $2–5，但不要赌“只跑 4 小时就关机”——留余额防忘关。
- 参考价（2026-12-02 实查，租时以当时列表为准）：最便宜带 200G 盘 $0.198/小时（中国 #58812150，98.1%，DLPerf 38.5，盘慢）；均衡款 $0.216/小时（韩国，99.48%）、$0.238/小时（加州，DLPerf 76.0）。
- **Stop 与 Destroy 的区别，记死：Stop = 暂停 GPU 计费，数据保留，存储仍计费，重启可能换到另一块卡；Destroy = 删掉一切。每天只 Stop，绝不 Destroy，直到备份完成。**

### 7.3 ③ 下载（按 §3 MUST 组，租好立刻下，不要上云后现想）

1. 先装节点：进 ComfyUI-Manager，核对 §3.1 的节点清单，缺的装上，重启。
2. 按 MUST 组 M1–M13 下载，文件名必须与 §3 完全一致（Unified Loader 只认这些名字），放 `/workspace/ComfyUI/models/…` 对应目录。
3. 先做预处理（§4.2）：图2/图3 BiRefNet 抠图存 PNG，图1 存 `style_ref.png`，工作流另存 `char_style_unify_sdxl.json`。
4. 先单人后双人，按 §4.3 顺序跑，**第一天先把 ReActor / insightface 在云端 Python 版本下能不能装测出来**（见 §1.4），装不上立刻走蒙版重绘备用路，不要死磕。
5. **每天下班前备份：工作流 JSON + 模型 + 当天出图，全部先下到本地再 Stop。** 不要等最后一天再备份，不要 Destroy 掉没备份的机器。

### 7.4 租卡之后的时间线（3–5 天测试期）

- 新电脑还没到，预计再等 3–5 天（用户说 2–3 天的工作量）。这几天只做测试/调试 ComfyUI，不上大模型（SDXL / Flux FP8  only），跑通的工作流/模型/出图直接搬回本地 5070 Ti 16G 卡复用。
- 每天流程：开机 → 按 §4.3 跑扫表 → Muse 逐图复查（§4.6）→ 只呈最好的 2–3 张给用户验收 → 备份 → Stop。

---

## 8. 未确认项（执行前必须逐项打勾）

- [ ] 用户点头：底模 Animagine 还是 Pony（§6.3-1）
- [ ] 用户选 A 还是 B：Gate 1 怎么补（§6.3-2）
- [ ] 用户给第一张图的场景/动作/表情文字（本文件不编造）
- [ ] InsightFace AntelopeV2 能否认出图2、图3的动漫脸（红眼睛、长发、发髻、严肃表情可能认不出；认不出就只用 IPAdapter-Plus，不算失败）
- [ ] ReActor + insightface 在 v3.2（Python 3.13.11）下能不能装（云端和本地各测一次）
- [ ] Flux FP8 文件与大小冲突：11.9 GB（Kijai）vs 17.2 GB（Comfy-Org），以实际下载的 HF 仓库页为准（只在开 Flux 对照时才需要核对）
- [ ] PuLID-Flux 在 16G 卡上的显存：12G vs 18G 说法冲突，按“可能 OOM”处理（只在开 Flux 对照时才需要核对）
- [ ] 部分文件大小未核实：CLIP-ViT-H、IPAdapter 各文件、FaceID 文件、face_yolov8m.pt、放大模型、BiRefNet、EVA-CLIP——下载时以 HF / Civitai 页为准
- [ ] Vast.ai 当天 5070 Ti 列表价格与可靠性（租时以当时列表为准，不要用 2026-12-02 的价当成明天的价）
- [ ] 许可：Flux dev 非商业、Pony 改版 Fair AI、InstantID 仅研究用途、InsightFace 非商业——商用前再核对，本次个人测试先注明

---

## 9. 来源

- 豆包草稿：`comfyui-task-01-doubao-draft.md`（同目录）
- 锁定选型：`comfyui-task-01-locked-selection.md`（同目录）
- 深度调研：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md`
- 秋叶官方：秋葉aaaki Bilibili 空间 https://space.bilibili.com/12566101（UID 12566101）；夸克分享 https://pan.quark.cn/s/64b808baa960（实查 2026-12-02 13:05–13:09，35 个文件 66.5G）
- 方舟 API 调用记录：见 §6.1（模型 ID、Request id、返回原文均已记录在锁定选型 §8）
- Vast.ai 准备检查：2026-12-02 11:40–11:44 CST，用户 Chrome 实查，未注册、未付费、未租卡
