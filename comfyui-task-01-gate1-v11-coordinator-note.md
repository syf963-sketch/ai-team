# v11 协调员核查备忘（Muse 独立核验，2026-12-02，Gate 1 第十一次送审前）

v11 原稿由 Gemini 4 Neon 起草（Gemini 对话导出 PDF + 画布 .md，132,838 字节，1,131 行）。
Muse 已将原稿归档为 `comfyui-task-01-final-plan-v11.md`，并对其中哈希逐项独立核验（PyPI / GitHub API / HF LFS API / Civitai API）。
以下修正已直接写入归档的 v11 文件（均为对官方源的逐字校对，非改写）：

## 已修正（3 处，修正前的值是错的）

1. **insightface==0.7.3 sdist SHA256（5 处）**：原稿写 `…0f88e6…6688df7`，PyPI 官方值与 v7 锁定值均为 `f191f719612ebb37018f41936814500544cd0f86e6fcd676c023f354c668ddf7`。已全部 5 处改回官方值。
2. **FaceID Plus v2 主权重 `ip-adapter-faceid-plusv2_sdxl.bin`（1 处）**：原稿写 `7247017e…`，HF main 当前 LFS oid 为 `c6945d82b543700cc3ccbb98d363b837e9c596281607857c74b713a876daf5fb`（文件大小 1,487,555,181 字节与原稿一致，仅内容哈希不同）。已改为当前值。
3. **FaceID Plus v2 配套 LoRA（1 处）**：原稿写 `7abadba9…`，HF main 当前 LFS oid 为 `f24b4bb2dad6638a09c00f151cde84991baf374409385bcbab53c1871a30cb7b`（大小 371,842,896 字节一致）。已改为当前值。

## 已逐项验过为真（官方源，2026-12-02 当日）

- ComfyUI 核心 tag `v0.47.0`，commit `4ff9e8438fef74e5953a852e9ce22b738f0c837a`（GitHub API，仓库已迁 `comfy-org/ComfyUI`）。
- 5 个节点 commit 均 200：`ComfyUI_IPAdapter_plus a0f451a5…`、`PuLID_ComfyUI 93e0c4c2…`、`ComfyUI_InstantID 72495e80…`、`ComfyUI-Impact-Pack 063c6a37…`、`comfyui_controlnet_aux c2655d29…`。
- Animagine XL 4.0 Opt `6327eca9…`（HF LFS，大小 6,938,350,040 字节 ≈ 6.94 GB）。
- NoobAI-XL v1.1 `6681e8e4…`（HF LFS，7,105,349,958 字节）。
- OpenPose SDXL `b8524e55…`（HF LFS，`xinsir/controlnet-openpose-sdxl-1.0`）。
- IP-Adapter Style SDXL `3f5062b8…`（HF LFS）。
- InstantID Adapter `02b3618e…` 与 ControlNet `c8127be9…`（HF LFS）。
- PuLID SDXL `b258a5cd…`（HF LFS，文件实名 `ip-adapter_pulid_sdxl_fp16.safetensors`）。
- WAI v16.0 `a5f58eb1…`（Civitai 官方 API，模型 827184，版本 v16.0；官方文件名 `WAI-Nsfw-Illustrious-16.safetensors`，与 HF 镜像名 `waiIllustriousSDXL_v160.safetensors` 同哈希不同名，v11 已注明镜像关系）。
- Pony V6 `67ab2fd8…`（Civitai 官方 API，模型 257749，版本 "V6 (start with this one)"，文件 `v6.safetensors`）。
- “18+”全文恰好 1 次（仅 §0.5）；§4 标题已无 D3 残留，D3 仅见于“彻底删除 D3”声明句。

## 未验 / 需 Gate 1 或 T1 裁决

- **Attention-Couple 上游 404**：GitHub API 与网页均 404，已独立复核属实。v11 如实记录“上游路径失效”，D1 默认走核心内置 `ConditioningSetMask + ConditioningCombine`。Gate 1 需判断：D1 失去首选节点、只剩备用路线，是否仍可放行。
- **antelopev2.zip / buffalo_l.zip 的 SHA256 未独立核验**：GitHub Releases API 不提供文件 SHA256，核验须下载约 650 MB，今日纯文本纪律下未下载，留待 T1 下载后核对（v11 附录 A 已写明）。
- **ComfyUI 核心版本跳变**：v8 锁定核心 v0.30.2（秋叶 v3.2.7 内置），v11 独立 venv 锁定 tag v0.47.0。按 v11 逻辑独立 venv 绕过秋叶启动器，不构成直接冲突，但各锁定节点 commit 与核心 v0.47.0 的兼容性未经实测，属 T1 干跑验证项；Gate 1 需判断该跳变是否可接受。
- **WAI 对话回复笔误**：Gemini 对话回复的哈希表把“放弃 v110”误写为“放弃 v11.0”，画布正文 §3.1.1 写的是正确的 v110，不影响文档。
- **CLIP 编码器哈希**（`6ca9667d…`）未独立复核；其余 B 类哈希除上述已验项外，T1 仍须按附录 B 离线核验。

## 送审说明

- 本备忘随 v11 一并送 Gate 1 第十一次审；大纲提炼须以修正后的 v11 文件为准。
- Gate 1 审稿人：豆包 Pro（Volcano Ark API，流式，超时 300 秒），只审大纲 + 14 条主张，不送 v11 全文。
