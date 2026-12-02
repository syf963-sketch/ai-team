# ComfyUI Task 01 最小可运行规范（MINIMAL RUNNABLE SPEC）

**定位**：仅抢救 `v11` 中已验证、可立即在云端跑通的最小闭环，不修改任何历史版本，不引入 `v8` Gate 2 KILL 报告否决的缺陷。

---

## 1. 目标

1. 画面严格匹配 Fig1 动漫厚涂风格与质感（风格 ≥90），仅使用 `1216×832` 分辨率，所有角色外观须符合成年人（18+）标准。
2. 男性角色（图 2）永久锁定，女性角色（图 3）动态可换且仅由插件以用户每次提供的单张参考图实时锁定（严禁训练女模 LoRA）。
3. 双人同框零串位、零变形，男/女单人及双人人脸相似度目标均 ≥80——未达80就换栈或停，不降线。

---

## 2. 环境（仅云端 Linux）

- **操作系统与隔离**：仅云端 Linux（x86_64），新建独立 `Python 3.12.10` venv。
- **核心锁定版本（沿用 v11）**：
  - `torch==2.6.0+cu124`、`torchvision==0.21.0+cu124`、`torchaudio==2.6.0+cu124`（索引：`https://download.pytorch.org/whl/cu124`）
  - `onnxruntime-gpu==1.20.1`、`numpy==1.26.4`、`opencv-python==4.10.0.84`、`cython==3.0.11`、`safetensors==0.4.5`、`transformers==4.47.1`、`accelerate==1.2.1`
  - `insightface==0.7.3`（PyPI 官方 sdist `insightface-0.7.3.tar.gz`，已验证 SHA256：`f191f719612ebb37018f41936814500544cd0f86e6fcd676c023f354c668ddf7`；需提前安装 `build-essential`、`g++`、`python3.12-dev` 编译 `.so`）
- **显存策略**：默认全显存运行；仅触发 OOM 时按 `--normalvram` → `--lowvram` → `--novram` + `VAEDecodeTiled` 逐级卸载，不改动分辨率与采样参数。

---

## 3. 下载清单（仅含协调员笔记已验证为真的哈希与提交）

### 3.1 已验证模型与插件权重（SHA256）

| 资产 | 文件名 | 官方源 | 已验证 SHA256 |
| :--- | :--- | :--- | :--- |
| Animagine XL 4.0 Opt | `animagine-xl-4.0-opt.safetensors` | `cagliostrolab/animagine-xl-4.0` | `6327eca98bfb6538dd7a4edce22484a1bbc57a8cff6b11d075d40da1afb847ac` |
| OpenPose ControlNet (SDXL) | `diffusion_pytorch_model.safetensors`（落盘名 `controlnet-openpose-sdxl-1.0-xinsir.safetensors`） | `xinsir/controlnet-openpose-sdxl-1.0` | `b8524e557a7df60d081f5d4a0eb109967d107df217943bf88c2d99b9ebcc06c5` |
| IP-Adapter Style (SDXL) | `ip-adapter-plus_sdxl_vit-h.safetensors` | `h94/IP-Adapter` | `3f5062b8400c94b7159665b21ba5c62acdcd7682262743d7f2aefedef00e6581` |
| FaceID Plus v2 主权重 | `ip-adapter-faceid-plusv2_sdxl.bin` | `h94/IP-Adapter-FaceID` | `c6945d82b543700cc3ccbb98d363b837e9c596281607857c74b713a876daf5fb` |
| FaceID Plus v2 配套 LoRA | `ip-adapter-faceid-plusv2_sdxl_lora.safetensors` | `h94/IP-Adapter-FaceID` | `f24b4bb2dad6638a09c00f151cde84991baf374409385bcbab53c1871a30cb7b` |
| PuLID (SDXL) | `ip-adapter_pulid_sdxl_fp16.safetensors` | `huchenlei/ipadapter_pulid` | `b258a5cd2c0c7d35f4d3e59909d7648498686afae4d0c74917e9c47d7704fbf5` |
| InstantID Adapter | `ip-adapter.bin` | `InstantX/InstantID` | `02b3618e36d803784166660520098089a81388e61a93ef8002aa79a5b1c546e1` |
| InstantID ControlNet | `ControlNetModel/diffusion_pytorch_model.safetensors` | `InstantX/InstantID` | `c8127be9f174101ebdafee9964d856b49b634435cf6daa396d3f593cf0bbbb05` |

- **InsightFace 模型包**：`antelopev2.zip` 与 `buffalo_l.zip`（来源 `deepinsight/insightface` Releases `model-zoo`）在搭建下载后现场计算 SHA256 并记录，不阻塞继续。
- **CLIP 视觉编码器**：IPAdapter 依赖 `h94/IP-Adapter` 的 `models/image_encoder/model.safetensors`（落盘名 `CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors`），搭建下载后计算 SHA256 并记录，不阻塞继续。

### 3.2 已验证节点仓库（40 位 Commit SHA）

| 仓库 | 锁定 Tag / 说明 | 已验证 40 位 Commit SHA |
| :--- | :--- | :--- |
| `Comfy-Org/ComfyUI` | Tag `v0.47.0` | `4ff9e8438fef74e5953a852e9ce22b738f0c837a` |
| `cubiq/ComfyUI_IPAdapter_plus` | 维护冻结最终提交 | `a0f451a5113cf9becb0847b92884cb10cbdec0ef` |
| `cubiq/PuLID_ComfyUI` | 维护冻结最终提交 | `93e0c4c226b87b23c0009d671978bad0e77289ff` |
| `cubiq/ComfyUI_InstantID` | 维护冻结最终提交 | `72495e806bc2ab9c41581e15ccaa1bcf83c477e8` |
| `ltdrdata/ComfyUI-Impact-Pack` | 锁定提交 | `063c6a379d776fd4fe100770814ba0bb052d4d1a` |
| `Fannovel16/comfyui_controlnet_aux` | 锁定提交 | `c2655d2970d810d8a3d71deed204cdf416b66132` |

- `Danand/ComfyUI-Attention-Couple` 上游已 404，D1 改用 ComfyUI 核心内置 `ConditioningSetMask` + `ConditioningCombine`。

---

## 4. 最小测试序列

### 冻结采样参数（沿用 v11，全序列保持不变）
- `identity weight = 0.75`、`style weight = 0.50`、`sampler = euler_ancestral`、`scheduler = normal`、`CFG = 5.0`、`steps = 28`、`CLIP skip = 2`、分辨率 `1216×832`。

### 步骤 1：冒烟测试（2 张）
- 仅加载 `Animagine XL 4.0 Opt` + 基础提示词，出图 **2 张**（`1216×832`），确认 ComfyUI、PyTorch、VAE 与采样链路无报错可跑通。

### 步骤 2：单人四分支对比（48 张）
- **男女分别测试**（严禁男女合并求平均或中位数）：4 个身份分支（`FaceID Plus v2` / `PuLID` / `InstantID` / `IPAdapter-Plus+FaceID`）× 每人 **6 张图**（男 6 + 女 6，每分支 12 张，共 48 张）。
- 按男、女个体分别计算 `insightface` 人脸相似度中位数与 Fig1 风格贴合度，选出综合表现最佳的 1 个分支进入步骤 3。

### 步骤 3：双人测试——最佳分支 + D2 三步重绘（10 张）
- 使用步骤 2 胜出分支，采用 **Fig4 并排姿势**（OpenPose ControlNet），出图 **10 张**（`1216×832`）。
- **D2 三步重绘（v11 §4.2 简写）**：
  1. **Step 1（全局底图）**：Fig1 风格 + Fig4 OpenPose 骨架 + 全局双人提示词，`KSampler`（`denoise=1.0`）生成无变形底图。
  2. **Step 2（男模局部重绘）**：用严格 `{0,1}` 二值硬掩码 $M_1'$（`GrowMask expand=0`，严禁 `FeatherMask` 8px 羽化）经核心节点 `SetLatentNoiseMask` 注入图 2 男模特征 + Fig1 风格，`KSampler`（`denoise=0.45`）重绘后用 `ImageCompositeMasked` 像素回贴至 Step 1 底图。
  3. **Step 3（女模局部重绘）**：用与 $M_1'$ 零重叠的互斥二值硬掩码 $M_2'$（已扣减交集）经 `SetLatentNoiseMask` 注入图 3 单张女模特征 + Fig1 风格，`KSampler`（`denoise=0.45`）重绘后用 `ImageCompositeMasked` 像素回贴至 Step 2 图输出终图。
- **6 维视觉评分与汇报**：对 10 张图逐张做 6 维评分（1. 男脸还原、2. 女脸还原、3. Fig1 风格/质感、4. 双人零串位、5. 零变形/不胖/不歪眼、6. 整体自然美观度），附完整分数并报告最佳 **2–3 张**。

---

## 5. 停止条件

1. 云端 `insightface==0.7.3` 编译或加载失败 = 立即停止并报告。
2. 全部 4 个单人分支的人脸相似度中位数均 `< 70` = 立即停止并报告。
3. 反复出现人物变形（变胖、躯干/脸型畸变、歪眼）且无法收敛 = 立即停止并报告。
4. 显存卸载至 `--novram` + `VAEDecodeTiled` 仍持续 OOM 或超时 = 立即停止并报告。

---

## 6. OUT-OF-SCOPE 清单

本最小规范明确排除以下内容（待云端跑通后再按需启用）：
- Gate 1 / Gate 2 正式评审流程与文档审批
- 跨平台 lock-file 生成与比对机制
- Stage 2（40 图独立复测与换女泛化验收）
- B6 永久男模 LoRA 训练桶
- Pony V6 XL / WAI-Illustrious v16.0 / NoobAI-XL v1.1 并行底模分支
- 本地 Windows 独立 venv 迁移与对齐

---

## 7. 保留的用户核心决策（不可违反）

1. **方向优先**：方向对允许继续投入，方向错立即停机止损，不设无意义配额硬上限。
2. **图 1 风格锚点永不换**：Fig1 动漫厚涂风格与质感为唯一锚定基准。
3. **图 2 男性永不换**：男模身份永久锁定。
4. **图 3 女性可换**：女模随时可换，仅由插件以用户每次提供的单张参考图实时锁定。
5. **女性人脸可解锁降级条款**：若实测证明单图插件确实无法将女模相似度稳定在 80 以上，仅在用户拍板后允许下调女模相似度，但 **质感/质量绝不得下降、人物绝不得变形、人脸仍须自然好看**。