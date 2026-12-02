# ComfyUI 任务 01 — v5 准备核实备忘（先核实，不许硬写）

- 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」
- 核实日期：2026-12-02
- 背景：v4 被 Gate 1 第四次重审 KILL（报告 `comfyui-task-01-gate1-review-v4.md`，豆包 Pro，306.5 秒，14 条主张通过 4、不成立 5）。用户 2026-12-02 15:21 CST 已补完整授权：**实测未达 80 就换栈或停，不降线**（70/75–79/70–74 协商档位全部删除）。
- 本文件性质：**只做核实，不写 v5 方案。** 每条写“已核实 / 未核实 / 不可行 + 依据 + 来源链接 + v5 该怎么写”。凡写“未核实”的，v5 不得把它写成定论；凡写“不可行”的，v5 不得假装可行。
- 核实方式：三路并行，各自独立查官方仓库/文档原文（GitHub、PyPI、HuggingFace、官方文档），版本号与 commit 均读自原文，未查到的写“未核实”，无编造。

---

## 1. InsightFace 的替代依赖：MediaPipe / YuNet 能不能喂给 InstantID / PuLID / FaceID

### 1.1 结论先行

| 路线 | 无 InsightFace 能否全量运行（现成 ComfyUI 节点，不改代码） | 判定 |
|---|---|---|
| B0 / B1 IPAdapter-Plus（非 FaceID） | 可行 | **已核实**：只用 CLIP Vision，不调用 InsightFace |
| B2 IPAdapter-FaceID Plus V2 | 不可行 | **不可行**：硬编码要求 insightface 对象，缺失即抛错；要的是 512 维 ArcFace embedding，不是检测框 |
| B3 InstantID | 不可行 | **不可行**：同时要 512 维 embedding + 5 点 kps 图；ComfyUI 节点无外部 embedding 输入口 |
| PuLID（SDXL，cubiq） | 不可行 | **不可行**：同样要 512 维 ArcFace embedding（`face.embedding`），再与 EVA-CLIP 拼接；节点无外部 embedding 输入口 |

**总体判定：部分可行（仅限检测层 + 模型层理论注入），作为现成 ComfyUI 节点路径的替代依赖：不可行。** Gate 1 v4 审稿人要求的“MediaPipe/YuNet 作替代，配套 InstantID/PuLID 适配规则，确保无 InsightFace 环境下仍可全量运行”——按字面写进 v5 是假的。

**关键区分（v5 必须写清的三层）：**
1. **检测 ≠ 识别。** MediaPipe / YuNet 只能做检测（框+关键点），给不出 512 维人脸 embedding，而 B2/B3/PuLID 要的正是这个向量。
2. **模型层可注 ≠ 节点层可接。** 在 diffusers / 原始 IPAdapter / PuLID 的 Python 类层面，三者都接受一个现成的 512 维张量作参数；但在任务实际用的 ComfyUI 现成节点层面，没有一个节点暴露这个输入口，它们都在内部调用 `insightface.get()`。
3. **换 ArcFace 权重 ≠ 摆脱 InsightFace。** 唯一在接口维度上对得上的替代权重是 AuraFace-v1（同为 ResNet100 ArcFace、`glintr100.onnx`、112×112 对齐输入、512 维输出），但它官方示例仍经 `insightface.app.FaceAnalysis(name="auraface")` 调用，包本身死了它也死；其向量与 antelopev2/buffalo_l 不在同一训练空间，不可直接互换，喂给 InstantID/PuLID/FaceID 的保真度未核实；其仓库仍捆绑 InsightFace 的 SCRFD 检测权重。

### 1.2 逐条依据（读到的原文）

**InstantID（B3）——要 `embedding` + `kps`，两者都来自 `FaceAnalysis`**
- 官方 InstantID README / `infer.py`（InstantX/InstantID）：`from insightface.app import FaceAnalysis`；`app = FaceAnalysis(name='antelopev2', ...)`；`face_emb = face_info['embedding']`；`face_kps = draw_kps(face_image, face_info['kps'])`；`pipe(..., image_embeds=face_emb, image=face_kps, ...)`。来源：https://raw.githubusercontent.com/wswld/InstantID/main/README.md
- ComfyUI 节点 cubiq/ComfyUI_InstantID `InstantID.py`：`from insightface.app import FaceAnalysis`；`extractFeatures(insightface, image, ...)` 内部调 `insightface.get(...)`；`InstantIDFaceAnalysis.load_insight_face` 写死 `FaceAnalysis(name="antelopev2", ...)`；`ApplyInstantID` 的 `face_embed is None` 时 `raise Exception('Reference Image: No face detected.')`。节点输入是 `FACEANALYSIS` 对象，没有任何 `face_embed / EMBEDS` 输入口。来源：https://github.com/cubiq/ComfyUI_InstantID

**PuLID（SDXL，cubiq）——要 `face.embedding`（512 维）+ EVA-CLIP，另有 facexlib 对齐**
- 官方 PuLID `pulid/pipeline.py`（ToTheBeginning/PuLID）：`self.app = FaceAnalysis(name='antelopev2', ...)`；`id_ante_embedding = face_info['embedding']`；兜底 `self.handler_ante.get_feat(align_face)` 仍是同一个 InsightFace 权重 `glintr100.onnx`；`id_cond = torch.cat([id_ante_embedding, id_cond_vit], dim=-1)`。来源：https://github.com/ToTheBeginning/PuLID
- ComfyUI 节点 cubiq/PuLID_ComfyUI `pulid.py`（928 行全读）：`from insightface.app import FaceAnalysis`；`PulidInsightFaceLoader` 写死 `FaceAnalysis(name="antelopev2", ...)`；`ApplyPulid` 必填输入含 `face_analysis: ("FACEANALYSIS",)`；`iface_embeds = torch.from_numpy(face.embedding).unsqueeze(0)`。内部确实另有一套 facexlib/RetinaFace 对齐（用于 EVA-CLIP 的裁剪/解析），但它只解决“对齐后的人脸图”，不产生 `iface_embeds`；`id_cond` 的前 512 维仍必须来自 InsightFace。来源：https://raw.githubusercontent.com/cubiq/PuLID_ComfyUI/main/pulid.py

**IPAdapter-FaceID（B2）——要 `normed_embedding`（512 维）+ `kps` 对齐裁剪；节点硬抛错**
- 官方 tencent-ailab/IP-Adapter FaceID 模型卡：`app = FaceAnalysis(name="buffalo_l", ...)`；`faceid_embeds = torch.from_numpy(faces[0].normed_embedding).unsqueeze(0)`；FaceID-Plus 另需 `face_image = face_align.norm_crop(image, landmark=faces[0].kps, image_size=224)`。来源：https://huggingface.co/h94/IP-Adapter-FaceID
- ComfyUI 节点 cubiq/ComfyUI_IPAdapter_plus `IPAdapterPlus.py`：`ipadapter_execute()` 开头 `if is_faceid and not insightface: raise Exception("insightface model is required for FaceID models")`；FaceID 路径内部现算 `face[0].normed_embedding` 和 `face_align.norm_crop(..., landmark=face[0].kps, ...)`。即使走 `IPAdapterEmbeds`（预计算 EMBEDS）也绕不过——`raise` 在处理 `pos_embed` 之前就执行。`get_image_embeds_faceid_plus(face_embed, clip_embed, ...)` 本身接受任意 512 维张量，但节点层没有把它暴露为输入。来源：https://github.com/cubiq/ComfyUI_IPAdapter_plus

**B1 IPAdapter-Plus（非 FaceID）——确实不需要 InsightFace（已核实）**
- 同一文件 `IPAdapterPlus.py`：`raise` 只在 `is_faceid` 时触发；Plus 路径用 `encode_image_masked(clipvision, image).penultimate_hidden_states`（CLIP Vision），不触 InsightFace。第三方说明佐证：comfy.icu 的 IPAdapter InsightFace Loader 页写明“CLIP-based Plus Face / Full Face adapters don't touch InsightFace”。

**MediaPipe / YuNet 的输出格式——只有框+关键点，没有 embedding（已核实）**
- MediaPipe Face Detection（BlazeFace）：每脸输出像素框、置信度、6 个归一化关键点（左眼、右眼、鼻尖、嘴、左耳屏、右耳屏）；明确“Any form of surveillance or identity recognition is explicitly out of scope”。来源：https://developers.google.com/edge/mediapipe/solutions/vision/face_detector
- YuNet（OpenCV `cv2.FaceDetectorYN`）：每脸输出 `N × 15` 数组 `[x, y, w, h, 5 × (x, y), score]`，5 点为右眼/左眼/鼻/右嘴角/左嘴角。来源：https://huggingface.co/pollen-robotics/face_detection_yunet_2023mar
- 5 点在数量上与 InsightFace 的 `kps`（5 点）对得上，但左右顺序是否一致**未核实**；MediaPipe 是 6 点，需取子集/映射，**未核实**。
- 有无公开项目把 MediaPipe/YuNet 喂进 InstantID/PuLID/FaceID 并跑通：**未找到**（多组查询检索，返回的只是许可证讨论、人脸门禁项目、各自的检测文档）。写“未核实”而不是“不存在”——但 v5 不能把它当作已验证的预案。

**能产 512 维向量的替代编码器——逐个核实，均非“即插即用”（已核实）**
- **AuraFace-v1**（fal/AuraFace-v1）：ResNet100 ArcFace，输入 112×112 对齐脸，输出 512 维；文件含 `glintr100.onnx`（261 MB）、`scrfd_10g_bnkps.onnx`——仍是一个 InsightFace 模型包（`auraface`），只是识别权重换成商业数据训练版。官方示例仍经 `FaceAnalysis(name="auraface")`。向量与 antelopev2/buffalo_l 不在同一训练空间，喂给本任务三条路线后的保真度**未核实**。来源：https://huggingface.co/fal/AuraFace-v1
- **FaceNet**（`facenet-pytorch`，VGGFace2）：仅见于第三方 PuLID-Flux（FLUX.1）节点包 `lldacing/comfyui_pulid_flux_ll` 的 `PulidFluxFaceNetLoader`，README 未给出任何与 ArcFace 对照的保真度/相似度数据。其向量能否喂给 SDXL PuLID、InstantID、FaceID**未核实**；本任务是 SDXL，该路径不适用。来源：https://github.com/lldacing/comfyui_pulid_flux_ll
- **OpenCV SFace**（YuNet+SFace）：`FaceRecognizerSF` 产 **128 维**向量，而 `ProjModelFaceIdPlus` 要求 `id_embeddings_dim=512`、PuLID 按 512 维拼接——**维度直接不匹配，无法喂入**。来源：https://comfy.icu/node/CV_SFaceEmbeddings
- **`buffalo_l` ↔ `antelopev2` 互换不是自由替换**：`buffalo_l` 识别权重是 `w600k_r50.onnx`（ResNet50），`antelopev2` 是 `glintr100.onnx`（ResNet100，Glint360K）。FaceID 官方用 `buffalo_l`，InstantID/PuLID 官方用 `antelopev2`。两者都是 InsightFace 包，换包 = 换 embedding 空间；InstantID/PuLID 若改喂 `buffalo_l` 向量，效果**未核实**。

**InsightFace 安装失败的真实形态（v5 必须分开写，已核实）**
- PyPI insightface 2.1（2026-10-03）：“Python 3.10 or newer is required”；“The optional `face3d` extension is not compiled by default, so ordinary installation does not require a C++ compiler.”来源：https://pypi.org/project/insightface/2.1/
- 历史上最常见的“`pip install insightface` 要 Visual Studio 编译 `face3d`”在新版可能已不存在；但本任务的两个具体环境（Vast.ai Python 3.12、本地秋叶 Python 3.13.11）上 `pip install insightface` 是否一次成功，**本次核实未实际安装，未核实**。v5 不能把“新版已修”当作已验证事实。
- 另一层：`glintr100.onnx` 等本身是普通 ONNX 文件，可由 `onnxruntime` 直接跑（输出 `[1, 512]`）。即若死的只是 `insightface` 这个 Python 包，权重文件本身仍可被 `onnxruntime` 直接加载——但这需要自写检测+对齐+推理代码，现成 ComfyUI 节点不支持；且若死的是权重文件下载/缺失，这条路也死。

### 1.3 v5 该怎么写（诚实表述，建议逐字写入 v5 §5）

> 1. **B0/B1（IPAdapter-Plus 非 FaceID）不依赖 InsightFace，可全量运行。**
> 2. **B2 FaceID、B3 InstantID、PuLID（SDXL）在现成 ComfyUI 节点下硬依赖 InsightFace，无法用 MediaPipe/YuNet 替代。** 三者要的不是检测框，而是 InsightFace ArcFace 编码器输出的 512 维人脸 embedding（FaceID 用 `normed_embedding`，InstantID/PuLID 用 `embedding`；InstantID 另需同一来源的 5 点 `kps` 画 ControlNet 图；FaceID-Plus 另需 `kps` 做 `norm_crop` 对齐裁剪）。MediaPipe（BlazeFace：框+6 点+置信度）与 YuNet（框+5 点+置信度）只给检测，不给 embedding；检索未找到任何把二者输出喂进 InstantID/PuLID/FaceID 并跑通的公开项目。
> 3. **MediaPipe/YuNet 在本任务中仅可用于检测/对齐辅助**（如提供人脸框、供 ControlNet kps 图或 CLIP/EVA-CLIP 裁剪用的关键点），不能作为 B2/B3/PuLID 的 InsightFace 替代；其 5 点顺序与 InsightFace 是否一致尚未核实。
> 4. **模型层存在理论注入点，但节点层没有。** diffusers 的 InstantID（`image_embeds=`）、IPAdapter-FaceID（`faceid_embeds=`）、PuLID（`image_embedding=` / `IDEncoder`）在 Python 类层面接受现成 512 维向量；但任务所用的 cubiq 现成节点均无此输入口，内部硬编码调用 `FaceAnalysis(name="antelopev2"|"buffalo_l").get()`。要利用注入点须改写节点代码，本次未验证。
> 5. **AuraFace-v1、FaceNet、SFace 均不是已验证的即插即用替代。**（见 §1.2。）
> 6. **若 InsightFace 全死（包无法安装/导入且权重文件缺失），B2/B3/PuLID 确实测不了。** 此时不降线、不改测法、不把 B1 的结果冒充为 B2/B3 的结果；按以下顺序处理：① 停下该三条路线，记录为“InsightFace 环境失败，未测”，不记 0 分也不记通过；② 先走预案（a）固定版本/预编译 wheel/降级、（b）预下载并校验 `antelopev2` 与 `buffalo_l` 两套模型包；③ 只有在该环境修好后才补测；若云端与本地均修不好，报用户决定是换环境重测还是砍掉该三条路线，不得用 MediaPipe/YuNet 的检测结果代替身份锁分数。
> 7. **本节结论的核实边界：** 以上均以 2026-12-02 读到的官方仓库/README/代码原文为准；`insightface` 在 Vast.ai Python 3.12 与本地秋叶 Python 3.13.11 上的实际安装结果、AuraFace/FaceNet 向量喂给本任务三条路线后的 face 分数，均未核实，须实测后才能写入执行步骤。

**预案只能写这三条（按优先级），不要写“MediaPipe/YuNet 兜底全量运行”：**
- （a）**版本/安装层：** 固定可用的 `insightface` / `onnxruntime(-gpu)` 版本组合（Vast Python 3.12 与本地秋叶 Python 3.13.11 分别验证）；若 `pip install insightface` 失败，先用预编译 wheel 或降级到有 wheel 的 Python/InsightFace 版本。
- （b）**模型包层：** 预下载并校验 `antelopev2`（`scrfd_10g_bnkps.onnx`、`glintr100.onnx`、`2d106det.onnx`、`1k3d68.onnx`、`genderage.onnx`）与 `buffalo_l`（`det_10g.onnx`、`w600k_r50.onnx` 等）两套包，放进 `ComfyUI/models/insightface/models/<包名>/`；核对包名与节点硬编码一致（InstantID/PuLID 要 `antelopev2`，FaceID 默认 `buffalo_l`），避免“自动下载放到错误子目录”这一已知常见故障。
- （c）**权重直跑层（仅作研究性预案，非现成节点路径）：** 若 `insightface` 包本身无法导入，但 `glintr100.onnx` 等权重文件在手，可用 `onnxruntime` 直接加载权重 + 自写对齐/推理代码，再经模型层注入点喂给生成器。这需要新增代码，未在本任务中验证，不可写成“已验证的 v5 步骤”。

---

## 2. 本地云端 Python 对齐：本地强制复刻 Python 3.12 是否可行

### 2.1 结论先行

| 方向 | 结论 | 推荐 |
|---|---|---|
| A) 本地强制复刻 Python 3.12（在秋叶包内把 3.13.11 换成 3.12） | **不可行**（作为 Gate 1 v4 要求的强制规则） | 否 |
| B) 云端装 Python 3.13.11（Vast.ai 官方 ComfyUI 模板另建 py313 venv） | **可行（有条件）** | **是，唯一推荐方** |

**推荐：B。** 对齐点改为本地秋叶的版本（Python 3.13.11 + Torch 2.13.0+cu130），云端向本地对齐；本地秋叶包不动。Gate 1 v4 要求的“本地必须独立搭建与云端完全一致的 Python 3.12 环境，禁止直接使用秋叶启动器默认的 Python 3.13 环境”这一条作废。

细微处说清楚：**在秋叶包旁边另建一个独立 Python 3.12 venv、指向同一套 ComfyUI/custom_nodes/models 跑 `main.py`，按通用 ComfyUI 手动安装文档在技术上是能搭起来的。但这不是“A（秋叶包内复刻 3.12）”，它是绕过秋叶启动器和秋叶 python_embeded、另建一个手动版 ComfyUI，与用户“用秋叶包本身”的要求相冲突，所以不计为 A 可行。** 详见 §2.4。

本次核实未经过实机安装验证（未租 Vast、未动本地秋叶包），所有“可行”均指“有公开依据支撑、可按步骤实测”，不是“已跑通”。

### 2.2 逐条依据 + 来源

**本地版本三元组已核实（v3.2），v3.2.7 后缀未核实**
- 阿里云开发者社区文章原文：“秋叶aaaki ComfyUI 2026年8月整合包v3.2正式发布！全面升级Python 3.13.11、PyTorch 2.13.0+cu130及ComfyUI v0.30.2……解压即用，无需环境配置。”来源：https://developer.aliyun.com/article/1765587
- 因此背景里的 Python 3.13.11 / Torch 2.13.0+cu130 / ComfyUI v0.30.2 属实（对应 v3.2）。但文件 `ComfyUI-aki-v3.2.7z` 里的“.7”后缀，读到的资料里没有独立佐证，写**未核实**，v5 不应断言 v3.2.7 = v3.2。秋叶 B 站空间（https://space.bilibili.com/12566101）与 Quark 盘（https://pan.quark.cn/s/64b808baa960）本次未成功打开原文核对，也列为未核实。

**秋叶包的结构：python_embeded + 启动器只认包内解释器（A 不可行的核心，已核实）**
- “秋叶整合包 = 官方原版内核 + 独立便携 Python 环境 + 启动器 + 预装插件 + 国内网络优化”，“使用官方嵌入式便携版 python_embeded，不写入系统注册表、不写入系统 PATH，完全独立文件夹运行。”来源：http://www.xn.1xn1.com/userblog/onenews.aspx?blog_news_nodeuuid=17633109840330000003000
- 启动脚本原文逻辑：“`set PATH=%~dp0python_embeded;%~dp0python_embeded\Scripts;%PATH%`”、“`set PYTHONNOUSERSITE=1`”、“最后只调用本地内嵌的python.exe启动ComfyUI `python_embeded\python.exe main.py`”、“系统里装再多 Anaconda、Python3.12，程序只会调用文件夹里的解释器。”、“秋叶 GUI 启动器只调用内嵌环境的 pip，不会调用全局 pip”。（同上链接）
- 另一篇教程：“进入根目录，双击 `A绘世启动器.exe`，程序将自动唤醒虚拟环境、校验依赖完整性”，“内置独立 Python 虚拟环境，无需本地安装 Python、CUDA、Pytorch”，“预装90%以上常用自定义节点”。来源：https://jishuzhan.net/article/2093929762935459842
- 推论（有依据）：在本地装一个系统 Python 3.12 对秋叶启动器毫无作用——启动器根本不看它。想让秋叶启动器跑 3.12，唯一办法是动 `python_embeded` 本身。

**没有任何创作者实测过“在秋叶包里换 Python 小版本”（未核实）**
- 以“秋叶 更换 Python 版本 / python_embeded 替换 3.12 / 秋叶包外另建 venv”等多组中文关键词检索，返回的都是上述结构原理解释，没有一篇秋叶官方或第三方实测记录讲“把秋叶包 python_embeded 从 3.13 换成 3.12 并跑通、节点无损”。查不到 = 写“未核实”，v5 不能把这条写成已验证步骤。

**通用 ComfyUI 本身支持“另建 venv 跑同一套代码”（已核实，这是 B 的依据）**
- ComfyUI 官方 README 原文：“Python 3.13 is very well supported and 3.14 works, though some custom nodes may have issues. torch 2.7 is minimally supported and cu130 or above is required on Nvidia 20 series and above”，手动安装即 `git clone https://github.com/Comfy-Org/ComfyUI.git` → `pip install -r requirements.txt` → `python main.py`。来源：https://raw.githubusercontent.com/Comfy-Org/ComfyUI/master/README.md
- ComfyUI Wiki 原文：“Python 3.13 is very well supported and recommended”、“Python 3.12 is a good fallback if you have trouble with some custom node dependencies on 3.13”、“The Windows portable build currently comes with Python 3.13 and PyTorch CUDA 13.0.”来源：https://comfyuiwiki.com/installation/system_requirements
- Windows 安装指南原文：手动安装（Git + Venv）步骤为克隆仓库 → `python -m venv .venv` → 安装 cu130 Torch → `pip install -r requirements.txt` → `python main.py`；并注明“秋叶 ComfyUI 启动器是一个由社区创建的第三方启动器——并非 ComfyUI 官方产品”。来源：https://comfyui-wiki.com/zh/install/install-comfyui/install-comfyui-on-windows
- 注意方向：官方把 3.13 定为推荐、3.12 定为“出问题时的回退”，Gate 1 v4 要求从 3.13 回退到 3.12 与官方推荐方向相反，且官方从未说过要在整合包内做这种回退。

**云端模板的底座确实是 py312 + Torch 2.10（任务背景属实），且模板支持另建 venv（已核实）**
- Vast.ai 官方 ComfyUI 镜像 Dockerfile 第一行：`ARG PYTORCH_BASE=vastai/pytorch:2.10.0-cu128-cuda-12.9-mini-py312-2026-11-20`，构建全程用 `. /venv/main/bin/activate` 和 `uv pip install`，ComfyUI 从 `/opt/workspace-internal/ComfyUI` 克隆。来源：https://github.com/vast-ai/base-image/blob/HEAD/derivatives/pytorch/derivatives/comfyui/Dockerfile
- 同一 Dockerfile 里 Vast 自己就为 API wrapper 另建了一个 venv：`uv venv -p 3.12`——这是 Vast 官方镜像内“另建一个不同 Python 小版本的 venv”的直接先例，B 的做法与之同构，只是把 `-p 3.12` 换成 `-p 3.13`。（同上链接）
- Vast.ai base-image README 原文：“Each base image variant is available with Python 3.7 through 3.14.”、“Miniforge/Conda, uv package manager, pre-configured `/venv/main` environment”、“All applications are managed by Supervisor with configs in `/etc/supervisor/conf.d/`.”来源：https://github.com/vast-ai/base-image/blob/HEAD/README.md
- Vast.ai ComfyUI 模板说明原文：“Terminal access with root privileges for installing additional software”、“Set the `PROVISIONING_SCRIPT` environment variable … and we'll run your setup script on first boot!”、“Easy commands: `supervisorctl status`, `supervisorctl restart comfyui`”、“Images are tagged with the CUDA version they were built against (e.g. `v0.8.2-cuda-12.9-py312`)”。来源：https://github.com/vast-ai/base-image/blob/HEAD/derivatives/pytorch/derivatives/comfyui/README.template.md
- 推论（有依据）：云端是 root 权限的 Linux 容器、uv 已装、Supervisor 可改、provisioning 脚本可在首次启动时执行——没有任何模板层面的锁阻止另建 py313 venv。未核实的一点：`/opt/supervisor-scripts/comfyui.sh` 的逐行启动命令本次没有读到原文，所以步骤里把它列为“先打开核对”的步骤，不虚构其内容。

**Torch 两边都支持 Python 3.13（B 的 Torch 对齐可行，已核实）**
- PyTorch 2.10 + CUDA 12.8：“Python versions >=3.10, <=(3.14, 3.14t experimental)”，index `https://download.pytorch.org/whl/cu128`。来源：https://referencesource.org/gpu-cuda-pytorch-compatibility/pytorch-2-10-with-cuda-12-8/
- PyTorch 2.13 兼容矩阵原文：“| 2.13 | >=3.10, <=(3.15, 3.15t experimental) | … | CUDA 12.6 …, CUDA 13.0 … |”，即 2.13 官方支持 Python 3.13，cu130 是稳定 CUDA 构建。来源：https://raw.githubusercontent.com/jysh1214/riscv64-pytorch/main/RELEASE.md
- 另有对照表：“| 2.13.0 | 12.6, 12.9, 13.0, 13.2 | … | 3.10, 3.11, 3.12, 3.13, 3.14, 3.15 |”。来源：https://torch-compat.danielhou.me/
- 结论：B 有两档可选——B-minimal（py313 + Torch 2.10 cu128，只对齐 Python）与 B-full（py313 + Torch 2.13.0 cu130，Python 与 Torch 同时与本地秋叶一致）。推荐 B-full，B-minimal 只作 cu130 装不上的降级备案。

**InsightFace：v1 KILL 理由 3 已过时，但 Linux 上的 0.7.3 仍是 B 的唯一未验证关口（已核实，本次核实最关键的修正）**
- (a) 官方 PyPI 的 insightface 0.7.3 从来没有任何 wheel（不限于 3.13）：PyPI 0.7.3 发布文件页只有 “Source distribution (sdist) | insightface-0.7.3.tar.gz | 439.5 kB | Apr 2, 2023”，Built distribution 一栏为空。来源：https://pypi.org/project/insightface/0.7.3/#files 。所以“3.13 没有预编译 wheel”这个表述本身就是错的：0.7.3 在任何 Python 版本上走 PyPI 都是源码构建，需要 CMake/C++ 编译器（issue 原文报错即 `AssertionError: Could not find cmake executable!`）。来源：https://github.com/deepinsight/insightface/issues/2451
- (b) Windows 的 cp313 预编译 wheel 存在（社区版），Linux 的 cp313 轮子没找到：Wonderful Launcher 文档（Windows）：“On Windows, the community commonly uses pre-built wheels from the ReActor ecosystem.”，表中 3.13 行为 `python -m pip install https://github.com/Gourieff/Assets/raw/main/Insightface/insightface-0.7.3-cp313-cp313-win_amd64.whl`，并明确标注 “These are third-party files, not wheels published by the official InsightFace PyPI project.”来源：https://www.wonderfullauncher.com/docs/comfyui-insightface-missing 。Gourieff issue 原文：“Currently README mentions only Python ≤3.12 support for `insightface`. But it works on Python 3.13 too with this prebuilt wheel …”，同时提醒 “Python 3.13 is supported but using 3.12 is recommended because some custom nodes and their dependencies might not support it yet.”来源：https://github.com/Gourieff/ComfyUI-ReActor/issues/163 。Linux 社区轮子仓库只列到 cp312：iwr-redmond/linux-wheels 有 `insightface-0.7.3-cp310/cp311/cp312-cp312-linux_x86_64.whl`，无 cp313 Linux 版；thezet/whl 的 Linux 版同样只到 cp312，cp313 只有 win_amd64 版。来源：https://huggingface.co/iwr-redmond/linux-wheels/tree/main 、https://huggingface.co/thezet/whl/tree/main 。写“未找到”，不是“不存在”：不排除有人私下编译过 cp313 Linux 轮子，但公开检索中没有，不能编一个出来。
- (c) 官方新版 insightface 2.1（2026-10-03）有纯 Python wheel，但能否替代 0.7.3 未核实：PyPI 2.1 原文：“Python 3.10 or newer is required.”，发布文件为 `insightface-2.1-py3-none-any.whl`；“The optional `face3d` extension is not compiled by default, so ordinary installation does not require a C++ compiler.”来源：https://pypi.org/project/insightface/2.1/ 。这只能作为 B 的备选实验，不能作为已验证结论：任务节点（ReActor / IPAdapter-FaceID / InstantID / PuLID）是否兼容 insightface 2.1 的 API，没有读到依据，不得断言可平替。
- (d) 即使装上，py313 下 InsightFace 的 CUDA 加速仍有已知风险：Gourieff Discussion #90 原文：py313 用户反馈 “on newest Comfy version with python 3.13 and pytorch 2.8.0+cu129 and the wheel you suggested, onnxruntime 1.22.1 and onnxruntime_gpu 1.22.0, the reactor node works but does not use cuda. Instead it uses the cpu and takes way longer”，解决办法涉及先装 `onnx-weekly` 再手动替换 dist-info 等 hack 步骤。来源：https://github.com/Gourieff/ComfyUI-ReActor/discussions/90 。该报告是 Windows 的，Linux 是否同样出现未核实；B 的验证关必须包含“`FaceAnalysis` 实际检出 CUDAExecutionProvider 且 ReActor/FaceID smoke test 走 GPU”，不能只以 `import insightface` 成功为准。onnxruntime-gpu 的版本/CUDA 配对也须注意：较新版（1.27+）按 CUDA 13 构建，CUDA 12 环境须用 1.26.0。

### 2.3 推荐方 B 的具体步骤与风险清单

**步骤（在 Vast.ai 官方 ComfyUI 模板实例上执行；每步都要留验收输出，任何一步失败即停，不跳步）**
0. **选机与基线记录。** 租实例后先执行 `nvidia-smi`（记录驱动版本；B-full 的 cu130 要求驱动支持 CUDA 13，Vast 文档称 cuda-13.x 镜像需驱动 ≥580——低于此则 B-full 不可直接上，改走 B-minimal）、`/venv/main/bin/python --version`（应为 3.12）、`pip list | grep -E '^(torch|insightface|onnxruntime)'`，并把 `/workspace/ComfyUI` 的 ComfyUI commit 与 custom_nodes 清单（N1–N11）原样记录。另打开 `/opt/supervisor-scripts/comfyui.sh` 与 `/etc/supervisor/conf.d/comfyui.conf` 核对启动命令原文（本次未读到，不得按想象改文件）。
1. **停掉模板自带的 ComfyUI，保留回滚。** `supervisorctl stop comfyui`；备份上述两个 supervisor 文件与 `/venv/main` 的 `pip freeze`。**`/venv/main` 全程不动**，作为回滚环境。
2. **新建 py313 venv。** 用镜像自带的 uv 创建（Vast 自己的 Dockerfile 就用 `uv venv -p 3.12` 建过第二个 venv，见 §2.2）：`uv python install 3.13.11`（如 uv 在该实例上不能精确取到 3.13.11，以实测输出为准，记录实际 patch 版本）后 `uv venv -p 3.13.11 /venv/py313`；验收 `/venv/py313/bin/python --version` 输出 3.13.11。
3. **装 Torch（B-full 优先）。** 在新 venv 内 `pip install torch==2.13.0 torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu130`；验收 `python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"` 应为 2.13.0+cu130 / 13.0 / True。**若 cu130 失败或驱动 <580**：改走 B-minimal，`pip install torch==2.10.0 … --index-url https://download.pytorch.org/whl/cu128`，并在运行记录里明确标注“Torch 未对齐（云 2.10 cu128 / 本地 2.13.0 cu130）”，Stage 1 基线必须在该环境上重测，不得沿用 v2 的数值。
4. **装同一套 ComfyUI 与节点。** 复用 `/workspace/ComfyUI` 的代码（与模板同步来的同一份，不另克隆不同版本；如需克隆，按 Dockerfile 的做法以同一 `COMFYUI_REF` checkout），在新 venv 内按 Dockerfile 的做法安装 `requirements.txt`（先剔除其中 torch 系 pin，避免冲掉第 3 步的 Torch），再逐个安装 N1–N11 custom_nodes 及其 `requirements.txt`；逐个记录 `import` / 节点加载是否成功。
5. **InsightFace 验证关（B 的生死关，不可跳过、不可偷换）。** 先装构建工具（cmake、C++ 编译器，具体 apt 包名以实例实际为准）；在新 venv 内尝试从源码装 `insightface==0.7.3`；再按 CUDA 配对装 onnxruntime-gpu（cu130 用 ≥1.27 的 CUDA 13 构建；cu128 用 1.26.0），卸载掉 CPU 版 onnxruntime 避免共存；验收三项缺一不可：① `python -c "import insightface; print(insightface.__version__)"` 成功；② `FaceAnalysis` 实际可用 provider 含 `CUDAExecutionProvider`；③ 一个 ReActor/FaceID smoke workflow 能跑通且走 GPU（不是 CPU 慢跑）。**若 0.7.3 源码构建失败**：可另起一次实验装 insightface 2.1（py3-none-any wheel），但须单独验证各 face 节点 API 兼容性，通过前不得把 2.1 写进 v5 定稿；**若两条路都失败，B 在此节点上失败，停在 Gate 1，如实上报，不得改用 MediaPipe/YuNet 冒充 InsightFace 跑分**（那是另一个待验证事项，不在本核实范围内）。
6. **改 Supervisor 指向新 venv 并重启。** 把第 0 步核对过的启动脚本里的解释器路径由 `/venv/main/bin/python` 改为 `/venv/py313/bin/python`（只改解释器路径，不改端口/参数；模板默认 ComfyUI 参数为 `--disable-auto-launch --enable-cors-header --port 18188`），`supervisorctl reread && supervisorctl update && supervisorctl restart comfyui`，验收 `supervisorctl status` 与 18188 端口响应、`ps` 确认进程确为 py313。
7. **冒烟与冻结记录。** 先跑 Q1 单人 B1 一张图冒烟（不是批量），通过后再做 Stage 1；最后冻结记录：`python --version`、`pip freeze`（torch / insightface / onnxruntime / 各节点版本）、ComfyUI commit、custom_nodes 清单，存入运行记录。建议把跑通的这套做成 Vast 自定义模板保存（模板文档原文：“Templates can't be changed directly, but you can easily make your own version! … save it as your own template.”），避免每次重租都重建。

**风险清单（B）**
1. **InsightFace 0.7.3 在 Linux py313 上无公开预编译轮子**，须源码构建；构建可能因 onnx 构建依赖 cmake 而失败，或装上后 onnxruntime-gpu 与 CUDA 配对错误导致 ReActor 回落 CPU（Gourieff #90 的 Windows 前例）。这是 B 唯一可能导致整体失败的点。
2. **cu130 的驱动门槛**：宿主机驱动 <580 时 B-full 不成立，只能退 B-minimal，Torch 仍分歧。
3. **Supervisor 启动脚本原文未读**：若其启动逻辑不止一行 python 命令（如含 wrapper、环境变量、API wrapper 联动），第 6 步须按原文调整，不可硬套。
4. **Provisioning 时序**：若用 `PROVISIONING_SCRIPT` 在首次启动时建 venv，须确认它在 ComfyUI 服务启动前/后执行，否则会出现“建好了但服务仍跑旧 venv”或端口冲突；稳妥做法是先停服务再建（第 1 步）。
5. **节点逐个兼容**：ComfyUI 官方只保证本体对 3.13“very well supported”，N1–N11 每个节点在 py313 下须逐个验收，某个节点缺 cp313 轮子时不得全局降级。
6. **数值可比性**：Torch 2.13 vs 2.10 即使都跑通，生成数值也可能有细微差异；Stage 1 基线必须在 B 环境上重测，不得把 v2（py312/Torch 2.10）云端跑过的分数直接当作 B 环境的分数。
7. **时间与费用**：全新 venv + Torch + 全部节点是一次性重装（数 GB 下载 + 编译），发生在按小时计费的 GPU 实例上；做成自定义模板保存是一次性止血办法，未做之前每次重租都重复花这笔钱。
8. **操作面优势（也是选 B 的理由之一）**：云端全程是 Muse 可控的 root 容器操作；本地 A 则要求用户本人在新电脑上动手术，而用户已确认基本只在手机上用 Muse、不会自己登录操作软件——B 不依赖用户动手。

### 2.4 不可行一方 A 的具体原因

1. **启动器写死的是路径，不是版本选择。** 秋叶启动器（`A绘世启动器.exe`）只调用 `python_embeded\python.exe` 及其 pip。本地另装 Python 3.12 不会改变启动器的行为；“本地必须独立搭建 Python 3.12 环境”若理解为“装个 3.12 就行”，在秋叶包上是无效动作。
2. **包内换版本 = 重建整个环境，且无人验证过。** `python_embeded` 是嵌入式 Python，`Lib\site-packages` 里所有编译扩展（torch 2.13.0+cu130、onnxruntime、insightface cp313 轮子等）都是按 cp313 编译的。把解释器换成 3.12 而不清空 site-packages，会直接坏掉；清空后等于重装 Torch 及全部节点依赖，且须把 cu130 的 Torch 换成 3.12 可用的构建、把全部 cp313 轮子换成 cp312 版、把秋叶捆绑的 CUDA 运行库一并换掉。检索到的资料里没有任何秋叶官方说明或第三方实测讲过这条路跑通过，v5 不能把“未验证的重建”写成强制要求。
3. **旁路 venv（A2）不等于“用秋叶包”。** 另建 py312 venv、指向同一套 ComfyUI/custom_nodes/models 跑 `main.py`，通用文档上能搭，但代价是：彻底绕过 `A绘世启动器.exe` 和 `python_embeded`（启动器的环境修复、节点安装、可视化管理全部写到错误的 3.13 环境里，造成双环境漂移）；用户此后每次装节点、修环境都要分清“装进哪个环境”，而用户已确认不会自己登录操作软件——这条路在操作上不可持续，且与“用秋叶包本身”的用户要求直接冲突。
4. **方向与官方推荐相反。** ComfyUI 官方把 3.13 定为推荐、3.12 定为回退。Gate 1 v4 要求把一个官方推荐、秋叶已锁定的 3.13 环境强行降回 3.12，收益只是“与云端旧模板一致”，成本是摧毁本地唯一已验证可用的环境。既然云端可以动（B），就没有理由动本地。
5. **秋叶包内预装节点的 3.12 兼容性未核实。** 秋叶包预装 90%+ 常用节点，这些节点的要求是按 py313/Torch 2.13 装的；降级后逐个节点是否能 import、是否有 cp312 轮子，均无资料支撑，须逐个实测——而 v5 不能在“逐个实测通过”之前就先写死“必须 3.12”。

### 2.5 v5 该怎么写这条对齐规则（推荐写法，采用 B 之后，v5 正文直接用）

> 1. 基准版本 = 本地秋叶 ComfyUI-aki v3.2：Python 3.13.11、Torch 2.13.0+cu130、ComfyUI v0.30.2（“v3.2.7”后缀待用户确认文件版本后补写，核实中未独立证实，暂不写入）。
> 2. 本地禁止任何环境手术：不得替换、降级或重建秋叶包的 `python_embeded`，不得在本地另建 Python 3.12 环境跑任务；本地秋叶包只负责按原样启动、出图对照。
> 3. 云端 Vast.ai 官方 ComfyUI 模板必须新建独立 venv `/venv/py313`（Python 3.13.11、Torch 2.13.0+cu130），跑同一 ComfyUI commit、同一套 custom_nodes（N1–N11）、同一批模型；模板自带的 `/venv/main`（Python 3.12 / Torch 2.10）原样保留作回滚，不得删除、不得覆盖；Supervisor 启动命令仅把解释器路径改为 `/venv/py313/bin/python`。
> 4. 前置验证关（Gate 1 的一部分）：InsightFace 0.7.3 必须在云端 py313 上装通，且 `FaceAnalysis` 实际检出 `CUDAExecutionProvider`、ReActor/FaceID smoke test 走 GPU；未通过则停在 Gate 1，不得降级、替换或绕过。
> 5. 唯一允许的降级是 B-minimal：若宿主机驱动 <580 导致 Torch cu130 无法运行，云端可退为 Python 3.13.11 + Torch 2.10 cu128，但须在 v5 运行记录中明确标注 Torch 分歧（云 2.10 cu128 / 本地 2.13.0 cu130），且 Stage 1 全部基线在该环境上重测，不得沿用 v2 分数。
> 6. 冻结记录：每次云端运行须记录 `python --version`、完整 `pip freeze`、ComfyUI commit、custom_nodes 清单；两边版本号不一致时，任何跨边数值比较须标注版本分歧为已知因素。

**如果两边都不可行，v5 的诚实写法（备用，本次核实未触发，但按任务要求给出）：**
> 经核实：本地秋叶包无法在包内复刻 Python 3.12（启动器只认包内 `python_embeded`，换版本无创作者实测、无官方说明）；云端 Python 3.13.11 亦因 InsightFace 0.7.3 无法在 Linux py313 上装通（无公开 cp313 Linux 预编译轮子，源码构建失败 / 或 2.1 替代未通过兼容性验证）而不可行。因此 v5 不宣称两边 Python 已对齐：本地如实记录为 Python 3.13.11 / Torch 2.13.0+cu130，云端如实记录为 Python 3.12 / Torch 2.10 cu128；Stage 1 所有结论须标注“版本分歧为已知混杂因素”，不得以“已对齐”为前提做跨边数值比较；环境对齐转为独立任务，待 InsightFace 替代方案验证通过后再议，不得为赶进度而偷换评分口径。

---

## 3. 节点版本锁定：N1–N11 当前最新版本核实表

核实日期：2026-12-02（GitHub 各仓库主页抓取时间 2026-12-02 07:22 UTC，即北京时间 15:22；PyPI 页 2026-12-02 07:23 UTC；HuggingFace xinsir 页抓取于 2026-11-24）。以下所有版本号 / commit 均读自原文，未查到的一律写“未核实”，无编造。

| 编号 | 节点 | 仓库 | 最新版本号（release tag） | 最新 commit 哈希（查看日期 2026-12-02） | 安装方式 | 备注 |
|---|---|---|---|---|---|---|
| N1 | ComfyUI-Manager | https://github.com/Comfy-Org/ComfyUI-Manager | 无 GitHub Release（Releases: 0，Tags: 156）；PyPI 最新 **4.5**（2026-11-30 发布）；GitHub main 分支 pyproject.toml 写 **3.44**（与 PyPI 不一致） | `c9c5aef804c2` | Manager 内置 / `pip install comfyui-manager==4.5`；git clone：`git clone https://github.com/ltdrdata/ComfyUI-Manager comfyui-manager`（README 仍写 ltdrdata 地址，实际仓库已迁至 Comfy-Org） | PyPI 要求 Python ≥3.10；GitHub pyproject 写 requires-python ≥3.9，两处不一致。V4.0 起改为 pip 安装，不再用 git clone 装进 custom_nodes。旧 ltdrdata 地址为重定向。 |
| N2 | ComfyUI_IPAdapter_plus | https://github.com/cubiq/ComfyUI_IPAdapter_plus | 无 Release / 无 Tag；pyproject.toml / Comfy Registry 均为 **2.0.0** | `a0f451a5113c` | Manager 搜 “ComfyUI IPAdapter plus”；或 `git clone https://github.com/cubiq/ComfyUI_IPAdapter_plus` 进 `custom_nodes/` | 作者 2025-04-14 声明进入 maintenance-only。README：“IPAdapter always requires the latest version of ComfyUI”。FaceID 需 insightface + 对应 LoRA。 |
| N3 | comfyui_controlnet_aux | https://github.com/Fannovel16/comfyui_controlnet_aux | 无 Release / 无 Tag；pyproject.toml **1.1.6** | `c2655d2970d8` | Manager 搜 “comfyui_controlnet_aux”；或 `git clone https://github.com/Fannovel16/comfyui_controlnet_aux` 后 `pip install -r requirements.txt` | 含 DWPose / OpenPose 预处理器。仓库未声明 ComfyUI/Python 版本要求——未核实。ONNXRuntime：CUDA ≤11.x 用 onnxruntime-gpu，CUDA 12.x 需专用源。 |
| N4 | ComfyUI_InstantID | https://github.com/cubiq/ComfyUI_InstantID | 无 Release / 无 Tag；pyproject.toml **1.0.0** | `72495e806bc2` | Manager 搜 “ComfyUI InstantID (Native Support)”；或 `git clone https://github.com/cubiq/ComfyUI_InstantID` | 作者 2025-04-14 起 maintenance-only。仅 SDXL。需 insightface + onnxruntime(-gpu)，InsightFace 模型是 **antelopev2**（非 buffalo_l），主模型放 `models/instantid`，ControlNet 放 `models/controlnet`。 |
| N5 | PuLID_ComfyUI | https://github.com/cubiq/PuLID_ComfyUI | 无 Release / 无 Tag；pyproject.toml **1.0.1** | `93e0c4c226b8` | Manager 搜 “PuLID_ComfyUI”；或 `git clone https://github.com/cubiq/PuLID_ComfyUI` | 作者 2025-04-14 起 maintenance-only。**此仓库是 SDXL 版，不是 Flux 版**——v4 写“PuLID SDXL + PuLID Flux II”有误，Flux 版是另外的包（balazik / lldacing 等，未核实）。需 facexlib、insightface（antelopev2）、EVA02-CLIP-L-14-336（自动下载）。 |
| N6 | ComfyUI-Impact-Pack | https://github.com/ltdrdata/ComfyUI-Impact-Pack | 无 GitHub Release（Tags: 107）；pyproject.toml（Main 分支）**9.4**；Comfy Registry 显示 8.28.3（2026-04-19，已过时） | `d95fdd33b7cb`（主分支名为 `Main`，注意大小写） | Manager 安装（推荐）；或 `git clone https://github.com/ltdrdata/ComfyUI-Impact-Pack comfyui-impact-pack` 后 `pip install -r requirements.txt` + 运行 `install.py` | V8.24 要求 ComfyUI ≥0.3.63；SAM3 需 ComfyUI ≥v0.21.0。UltralyticsDetectorProvider 不在本体包内，需另装 Impact Subpack。 |
| N7 | ComfyUI-KJNodes | https://github.com/kijai/ComfyUI-KJNodes | 无 GitHub Release / 无 Tag；pyproject.toml **1.5.6**（Comfy Registry 同为 1.5.6，更新于 2026-11-26） | `a3e7a0ed74d8` | Manager 搜 “ComfyUI-KJNodes”；或 `git clone https://github.com/kijai/ComfyUI-KJNodes.git` 后 `pip install -r requirements.txt` | 含 SetLatentNoiseMask 等。支持 Nodes 2.0 与子图。仓库未声明 Python 版本要求——未核实。依赖仅 pillow / color-matcher / matplotlib。 |
| N8 | ComfyUI-BiRefNet（v4 所写 gokayfem 版） | https://github.com/gokayfem/ComfyUI-BiRefNet | **未核实——该仓库不存在** | **未核实** | — | **2026-12-02 打开该地址返回 HTTP 404**。gokayfem 是真实 GitHub 用户，但其名下无 BiRefNet 仓库（检索亦无任何相关结果）。v4 的 N8 仓库地址错误，PROVISIONING_SCRIPT 不能按此地址安装，必须改选下行已核实的替代仓库之一。 |
| N8-替1 | ComfyUI_BiRefNet_ll（lldacing，同步 BiRefNet 最新模型） | https://github.com/lldacing/ComfyUI_BiRefNet_ll | 无 Release / 无 Tag；pyproject.toml **1.1.4** | `5443a2aa16cf` | Manager 搜 “ComfyUI_BiRefNet_ll”；或 `git clone https://github.com/lldacing/ComfyUI_BiRefNet_ll.git` 后 `pip install -r requirements.txt` | 节点：AutoDownloadBiRefNetModel / LoadRembgByBiRefNetModel / RembgByBiRefNet 等；模型自动下载到 `models/BiRefNet`。依赖 numpy / opencv-python / timm。 |
| N8-替2 | ComfyUI-BiRefNet（viperyl，最早的通用版） | https://github.com/viperyl/ComfyUI-BiRefNet | 无 Release / 无 Tag；pyproject.toml **1.0.0** | `484c90b74c52` | Manager 搜 “ComfyUI-BiRefNet”；或 `git clone https://github.com/viperyl/ComfyUI-BiRefNet.git` 后 `pip install requirements.txt` | 模型需用 git lfs 从 https://huggingface.co/ViperYX/BiRefNet 拉取。另：v4 提到的 “huchenlei/ComfyUI-BiRefNet”同样查无此仓库——huchenlei 是 PuLID 模型转换作者，不是 BiRefNet 节点作者。另有 MoonHugo/ComfyUI-BiRefNet-Hugo 存在，但本次未核实其版本/commit。另注意：2026-05 起 ComfyUI 核心已内置 BiRefNet（`birefnet.safetensors`，见 Comfy-Org/BiRefNet），v5 需确认是否还需自定义节点。 |
| N9 | insightface（pip 包） | https://pypi.org/project/insightface/ | **PyPI 最新 2.1**（2026-10-03 发布，文件 insightface-2.1.tar.gz 1.1 MB + insightface-2.1-py3-none-any.whl 1.2 MB）——**v4 写的 2.1 存在且就是最新版，核实通过** | 不适用（PyPI 包，无 commit；GitHub 源码仓 deepinsight/insightface 本次未核对 commit） | `pip install insightface==2.1`（Windows 需注意：官方为源码分发，历史做法是用预编译 wheel；2.1 提供 py3-none-any wheel） | 要求 Python ≥3.10。版本沿革：0.7.3（2023-04-02）→ 1.0 / 1.0.1（2026-05-22/23）→ 2.0（2026-09-08）→ 2.1（2026-10-03）。2.x 新增 PersonAnalysis 等，FaceAnalysis 默认仍为 buffalo_l；antelopev2 需手动下载。 |
| N10 | ControlNet Union SDXL 1.0（模型，非节点） | https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/tree/main | 无版本号（模型仓库无 release/tag 概念） | 最新 commit `801a4a3`（内容为 Update README.md；日期未核实，页面抓取于 2026-11-24；仓库共 18 个 commit，1 位贡献者） | HF 下载：`diffusion_pytorch_model_promax.safetensors`（**2.51 GB**）+ `config_promax.json`；同仓另有 `diffusion_pytorch_model.safetensors`（**2.51 GB**）+ `config.json`，仓库总计 5.07 GB | v4 写“约 2.5GB”核实通过（实测 2.51 GB）。promax 版与普通版各 2.51 GB，需在脚本中明确只下载 promax 版（+ 对应 config_promax.json），否则会多下 2.51 GB。lllyasviel 仓库的对应文件本次未核实。 |
| N11a | Kohya ss GUI（bmaltais/kohya_ss） | https://github.com/bmaltais/kohya_ss | 最新 Release **v26.0.0**（Releases 页首位；发布日期未核实） | `45088f04af78`（master HEAD，2026-12-02） | `git clone https://github.com/bmaltais/kohya_ss` 后按平台运行 setup（`setup.bat` / `setup.sh` 或 `gui-uv.bat/.sh`） | 与 N11b 的关系：kohya_ss 内含 sd-scripts 子模块，**v26.0.0 绑定的是 sd-scripts v0.11.1**，落后于独立 sd-scripts 最新版 0.13.1——若 v5 要锁定 sd-scripts 0.13.1，不能随 kohya_ss v26.0.0 的子模块走，需单独说明。Python 版本要求未核实（仓库有 setup-3.10.bat 及 python3.11 支持记录，但无明确最低版本声明）。 |
| N11b | sd-scripts（kohya-ss/sd-scripts） | https://github.com/kohya-ss/sd-scripts | 最新 **0.13.1（Version 0.13.1，2026-11-23）**，见 README Change History；共 48 个 Release/Tag | `88ff6b5391e8`（main HEAD，2026-12-02） | `git clone https://github.com/kohya-ss/sd-scripts.git` | 0.13.1 相对 0.12.3 的新增内容含 LoRA Post-Hoc EMA 等，与 SDXL LoRA 训练直接相关；tag 名未单独逐一核对（按惯例为 v0.13.1）。 |

### 3.1 必须向 v5 交代的 4 个核实结论

1. **N8 仓库地址错误**：`gokayfem/ComfyUI-BiRefNet` 打开即 404，不存在；`huchenlei/ComfyUI-BiRefNet` 同样查无此仓库。已核实的替代品只有 `lldacing/ComfyUI_BiRefNet_ll`（v1.1.4，`5443a2aa16cf`）和 `viperyl/ComfyUI-BiRefNet`（v1.0.0，`484c90b74c52`），v5 须先定用哪一个再写锁定值。
2. **N5 的“Flux II”不属于 cubiq 仓库**：`cubiq/PuLID_ComfyUI` 是 SDXL 专用（README 与 pyproject 均无 Flux），v4 的“PuLID SDXL + PuLID Flux II”写法需修正，Flux 版须另立条目核实。
3. **N1 版本口径分裂**：PyPI 最新 `comfyui-manager==4.5`（2026-11-30），但 GitHub main 分支 pyproject.toml 仍写 3.44；N6 亦然（pyproject 9.4，Registry 仍显示 8.28.3）。锁定 N1/N6 时须明确以哪一口径为准（建议以 commit 哈希为准，版本号仅作标注）。
4. **N11 两仓库版本脱节**：kohya_ss v26.0.0 自带 sd-scripts v0.11.1，而独立 sd-scripts 最新为 0.13.1（2026-11-23）。若 v5 锁定 sd-scripts 0.13.1，必须说明不与 kohya_ss v26.0.0 的子模块混用。

### 3.2 v5 该怎么写锁定规则

- 锁定以 **commit 哈希**为准，版本号仅作标注（多数节点无 GitHub Release，pyproject.toml 版本与 Registry/PyPI 口径可能不一致）。
- N8 必须先改仓库地址（lldacing 或 viperyl，二选一）再写锁定值；或先确认 ComfyUI 核心内置 BiRefNet 是否已满足抠图需求，如已满足则删除 N8 自定义节点。
- N5 只写 PuLID SDXL；PuLID Flux II 另立条目，核实前不得写入 v5 的锁定表。
- N10 只下载 promax 版 + `config_promax.json`，不要把普通版也下下来。
- N11 明确：用 kohya_ss v26.0.0 就接受其自带 sd-scripts v0.11.1；要 sd-scripts 0.13.1 就单独装、单独说明，不混用。
- N9 写 `insightface==2.1`（PyPI 最新，核实通过），但注意：任务节点是否兼容 insightface 2.1 的 API 未核实（见 §1.2）；0.7.3 仍是各节点 README 默认的版本，v5 须写明二选一的验证规则，不要直接把 2.1 当作 0.7.3 的平替。

### 3.3 来源链接清单

- N1：https://github.com/Comfy-Org/ComfyUI-Manager ；pyproject：https://github.com/Comfy-Org/ComfyUI-Manager/blob/main/pyproject.toml ；PyPI：https://pypi.org/project/comfyui-manager/
- N2：https://github.com/cubiq/ComfyUI_IPAdapter_plus ；pyproject：https://github.com/cubiq/ComfyUI_IPAdapter_plus/blob/main/pyproject.toml
- N3：https://github.com/Fannovel16/comfyui_controlnet_aux ；pyproject：https://github.com/Fannovel16/comfyui_controlnet_aux/blob/main/pyproject.toml
- N4：https://github.com/cubiq/ComfyUI_InstantID ；pyproject：https://github.com/cubiq/ComfyUI_InstantID/blob/main/pyproject.toml
- N5：https://github.com/cubiq/PuLID_ComfyUI ；pyproject：https://github.com/cubiq/PuLID_ComfyUI/raw/refs/heads/main/pyproject.toml
- N6：https://github.com/ltdrdata/ComfyUI-Impact-Pack ；pyproject：https://github.com/ltdrdata/ComfyUI-Impact-Pack/blob/Main/pyproject.toml
- N7：https://github.com/kijai/ComfyUI-KJNodes ；pyproject：https://github.com/kijai/ComfyUI-KJNodes/blob/main/pyproject.toml ；Registry（1.5.6，2026-11-26）：https://comfy.org/cloud/supported-nodes/ComfyUI-KJNodes/
- N8（404）：https://github.com/gokayfem/ComfyUI-BiRefNet ；替1：https://github.com/lldacing/ComfyUI_BiRefNet_ll ；替2：https://github.com/viperyl/ComfyUI-BiRefNet ；ComfyUI 原生 BiRefNet：https://huggingface.co/Comfy-Org/BiRefNet/tree/main
- N9 PyPI：https://pypi.org/project/insightface/
- N10 HF：https://huggingface.co/xinsir/controlnet-union-sdxl-1.0/tree/main
- N11a：https://github.com/bmaltais/kohya_ss ；Releases：https://github.com/bmaltais/kohya_ss/releases
- N11b：https://github.com/kohya-ss/sd-scripts ；README：https://raw.githubusercontent.com/kohya-ss/sd-scripts/main/README.md

---

## 4. 已定事项（v5 撰写方直接采用，不用再问用户）

以下两件在核实进行期间由用户拍板，已写入 MEMORY.md，v5 直接写进去：

1. **Stage 1 样本量（用户 2026-12-02 15:22 CST，同意）：每组 10 张、2 种动作/场景。** 按 Gate 1 v4 审稿 §4.1/§4.2：每条路线 ≥10 张图、≥2 种动作/场景。图数和租卡时间比 4 张组翻倍以上，写进 v5 的执行与费用估算。
2. **换栈决策（用户 2026-12-02 15:24 CST，确认 Muse 的推荐）：选项 1——阶段 1 全部栈都到不了 80 时，先试阶段 2 的 LoRA+FaceID 叠加栈；再不行就停。** 理由：唯一有证据指向 80 的路线（Apatero 95%，v4 审稿主张 14 通过）；再跑更多零样本臂是重复同一套已失败的方法；最省钱、最聚焦的尝试。写进 v5 §5.1。
3. **Face 80 授权（用户 2026-12-02 15:21 CST，写进 v5 §0）：未达 80 就换栈或停，不降线。** 阶段 1 先测；测得脸 <80，团队必须换栈或停——绝不降线，绝不加 70/75–79/70–74 协商档位。

另有一条 standing 决策规则（用户 2026-12-02 15:24 CST）：这类专业/技术决策由 Muse 和团队内部商量后直接定，不问用户；只有团队确实定不了、或只有他能定的事（他自己的授权措辞、花钱、任务方向）才报给他。每次直接定的选择 + 理由记进流程表日志，供他事后查看。

## 5. v5 撰写方还需确认的三点（核实员无法代定）

1. **N8 选用哪一个**：lldacing（1.1.4）还是 viperyl（1.0.0），或改用 ComfyUI 原生 BiRefNet（2026-05 起核心内置）。
2. **N1 以哪一口径为准**：PyPI 4.5 还是 GitHub commit `c9c5aef804c2`（建议以 commit 哈希为准）。
3. **N11 是否接受脱节**：kohya_ss v26.0.0 自带 sd-scripts v0.11.1，与独立锁定 0.13.1 的冲突如何处理。

## 6. 本次未核实清单（v5 不得把以下写成事实）

- `insightface` 在 Vast.ai（Python 3.12）与本地秋叶 v3.2.7（Python 3.13.11）上 `pip install` 是否一次成功；新版“默认不编译 face3d”是否覆盖这两个 Python 版本。
- YuNet 5 点与 InsightFace `kps` 的左右顺序是否一致；MediaPipe 6 点取子集画 InstantID kps 图是否可用。
- AuraFace / FaceNet 的 512 维向量喂给 InstantID / PuLID / FaceID Plus V2 后的保真度与 face 分数（是否影响 face 80 线）。
- 任何“改写节点以接受外部 embedding”的实现与测试结果。
- `buffalo_l` 向量喂给 InstantID/PuLID、`antelopev2` 向量喂给 FaceID 的效果。
- 秋叶 B 站专栏/置顶评论原文、Quark 盘内 v3.2.7 包的实际内容；“v3.2.7”后缀与 v3.2 是否同一版本。
- 秋叶启动器 `.exe` 内部是否校验 Python 版本（只核实到它“只调用包内解释器”，未核实到版本校验逻辑）。
- Vast.ai 模板 `/opt/supervisor-scripts/comfyui.sh` 的逐行内容。
- `uv python install 3.13.11` 在 Vast 实例上的实际输出（uv 精确取 patch 版本的能力以实测为准）。
- N1–N11 每个节点在 Python 3.13 下的逐个兼容性；insightface 2.1 与各 face 节点的 API 兼容性。
- N10 lllyasviel 仓库的对应文件；N8 MoonHugo/ComfyUI-BiRefNet-Hugo 的版本/commit；N11a kohya_ss v26.0.0 的发布日期。
