# ComfyUI 任务 01 — 「类 GPT 锁脸方案」适配评估（文字评估，未上机）

- 日期：2026-12-02（温哥华）
- 范围：只做文字评估，未下载、未生成。评估对象为外部方案的 3 个组件：① PuLID-FLUX、② InstantID、③ ControlNet（OpenPose + Depth）。对照底模只限现有阵容 6 个，不扩大。
- 基线（我们现有做法）：SDXL 四路线（FaceID Plus v2 / PuLID-SDXL / InstantID / IPAdapter+FaceID）已在方案一（Animagine）实测；FLUX.1 臂已按 `comfyui-task-01-flux1-pulid-runconfig.md` 计划用 PuLID-FLUX；双人步骤 3 已按最小规范计划用 Fig4 的 OpenPose ControlNet + D2 三步掩码重绘。

## 结论先行

**这套方案对我们没有新的锁脸武器。** 它的三个组件里：PuLID-FLUX 就是我们 FLUX.1 臂已经定好的主链；InstantID 就是我们 SDXL 四路线里已经实测过的一条；OpenPose 已经写在双人步骤 3 的计划里。真正值得吸收的只有两条参数级建议（PuLID-FLUX 低权重档的备用打法、OpenPose 起始强度），以及一个排查工具（Depth）。原文有一处关键说法是错的——「PuLID-FLUX 显存开销很小、16G 完全扛得住」：适配器本身小，但整链在 16GB 卡上靠卸载才跑得动（详见第 4 节），以我们 runconfig 的实测口径为准。

---

## 1. 适配矩阵（3 组件 × 6 底模）

| 组件 | Animagine XL（SDXL） | Pony V6 XL（SDXL） | WAI v16（SDXL） | NoobAI 1.1（SDXL） | FLUX.2 Klein 4B | FLUX.1-dev FP8 |
|---|---|---|---|---|---|---|
| ① PuLID-FLUX | 不能配：它是 FLUX.1 专用权重；SDXL 对应的是 PuLID-SDXL，已在四路线里实测 | 不能配：同左 | 不能配：同左 | 不能配：同左 | 不能配：v0.9.1 与 Klein 架构不合（见注） | **能配：已在计划**（runconfig 主链） |
| ② InstantID | 能配：已实测（四路线之一） | 能配：同一路线随各 SDXL 臂跑 | 能配：同左 | 能配：同左 | 不能配：InstantID 只有 SDXL 版，无 FLUX 移植 | 不能配：同左，官方仓已停更、无 FLUX 版 |
| ③ ControlNet OpenPose | 能配：xinsir SDXL 版，**已在步骤 3 计划** | 能配：同左（该臂走到双人步时用） | 能配：同左 | 能配：同左 | 不能配：Klein 没有真 ControlNet（见注） | 能配但不用：有 FLUX.1 版 Union ControlNet，但本臂只测单人锁脸 |
| ③ ControlNet Depth | 能配：xinsir SDXL 版存在（增量见第 5 节） | 能配：同左 | 能配：同左 | 能配：同左 | 不能配：同 OpenPose | 能配但不用：同 OpenPose |

注（Klein 的两个「看起来能配」）：社区另有 iFayens 的 `ComfyUI-PuLID-Flux2` 重构版（有 Klein 原生权重，仍在迭代、未到稳定版）和把深度图当参考图喂 `reference_latents` 的变通做法——两者都不是原文方案里的组件本体，前者成熟度未核实、后者就是 Klein 原生多参考编辑的用法，都不改变上表判定，Klein 臂维持原生多参考路线不动。

---

## 2. 「能配」组合逐个评估（对基线强在哪、弱在哪）

### 2.1 PuLID-FLUX × FLUX.1-dev FP8 —— 已在计划，无新增

- 与基线关系：**就是基线本身**。runconfig 已定 PuLID-FLUX v0.9.1 + ll 版节点包 + InsightFace antelopev2 + EVA-CLIP，链路、参数、显存处置都写完了。原文对它的原理描述（独立身份 embedding、与姿势/光影解耦）准确，这正是当初选它的理由，不构成增量。
- 原文比我们多说的两点，经核对后一条不吸收、一条降级吸收：
- 「可给 2–3 张多角度参考」——技术上属实（PuLID 管线支持多图 embedding 平均，部分节点包有 fusion 模式），但**与我们的锁定规则冲突**：女模只许用用户每次给的单张参考图、男模也是单张（图2/图3），多图参考不在规则内，不吸收。
- 权重 0.7–0.85——与作者口径冲突，见第 5.2 节专项，只降级为备用档，不改主档。

### 2.2 InstantID × 四个 SDXL 底模 —— 已有路线，无新增

- 与基线关系：InstantID 是方案一已实测的四路线之一（权重文件、节点都已在最小规范下载清单里锁定哈希）。Pony/WAI/NoobAI 三臂按既定设计会跑同一套四路线，InstantID 自动包含在内，不需要这份外部方案来「引入」。
- 强弱（以方案一实测为准）：女臂是四路线里相对最稳的（(a) 均值 50 最高、风格 (c) 80 最高、脸合格 6/6）；男臂栽在构图——4 张脸被裁出画面。原文把它列为「备选、更强但太硬」，我们的实测排序反而是：它在女臂是第一梯队。无论按哪种说法，它都已经在阵容里，**无增量**。

### 2.3 ControlNet OpenPose × SDXL 四底模 —— 已在计划，只吸收一个参数

- 与基线关系：最小规范步骤 3 的 Step 1 已定「Fig1 风格 + Fig4 OpenPose 骨架 + 全局双人提示词」生成底图，OpenPose 的 SDXL 权重（xinsir 版）已在下载清单里锁了哈希。原文「锁骨骼姿态防五官乱飘」与计划完全重合。
- 唯一增量：规范没有写死 OpenPose 的强度值，原文给的 0.4–0.6 是可用的保守起始带——吸收为起始值（见第 6 节）。

### 2.4 ControlNet × FLUX.1-dev FP8 —— 能配，但当前不用

- FLUX.1 有自己的 ControlNet（InstantX Union 等），架构上能配。但本臂的既定任务只有单人锁脸先行集（16 张），不做姿势/构图控制；且整链显存已贴边（约 17GB，靠卸载），再叠 ControlNet 只会更慢更挤。原文「PuLID 之外还能叠 OpenPose/Depth」在 24GB 卡上成立，在我们的 16GB 上不现实。**不上**；将来若 FLUX.1 臂胜出并接手双人测试，再单独评估。

---

## 3. （并入第 2 节）

## 4. 原文关键说法逐条核对

| # | 原文说法 | 判定 | 依据 |
|---|---|---|---|
| 1 | PuLID-FLUX 权重 0.7–0.85，0.9 以上脸僵 | **部分属实，不能当主口径** | v0.9.1 的权重作者推荐 0.9–1.0（最优约 0.95–1.0）；0.7–0.85 是 v0.9.0 时代及「PuLID+角色 LoRA 叠加」场景的保守打法。我们 FLUX.1 臂不叠 LoRA、且相似度 80 是硬线，主档听作者口径。来源：PuLID-Enhanced 节点文档的版本权重表、2026 角色一致性生产指南 |
| 2 | PuLID-FLUX 显存开销很小，16G 完全扛得住 | **错误（混淆了适配器开销和整链开销）** | PuLID 模块本身约 1.14GB 权重、注入阶段驻留约 2.3GB，确实小；但作者官方 demo 峰值：FP8+卸载 <17GB、再把人脸模型放 CPU 才 <15GB。我们 runconfig 的整链预算同样是峰值约 15.5–17GB——16GB 卡能跑的前提是开卸载、系统内存 ≥32GB，且速度打折。「完全扛得住」不成立，以实测口径为准。来源：PuLID 官方仓 FLUX 文档（iimagined 转述核查）、本任务 runconfig 第 6 节 |
| 3 | 还能叠加 OpenPose/Depth ControlNet | **架构上属实，16GB 下不现实** | FLUX.1 有 Union ControlNet 等对应版本；但整链已溢出到系统内存，再叠约 2.5GB 级的 ControlNet 只会更慢。见 2.4 |
| 4 | 参考图一张正脸最好，也可 2–3 张多角度 | **属实，但我们用不上** | PuLID 管线支持多图 embedding 平均（官方实现即如此，部分节点包提供 mean/concat 等 fusion）。我们的锁定规则是单张参考图（女模规则为用户明文），不启用。来源：PuLID 官方管线实现说明、nunchaku 节点文档 |
| 5 | 全身/远景小脸一致性下降 | **属实** | 身份 embedding 来自 InsightFace 检测+识别，脸越小特征越弱，是这类方法的公认短板；与我们方案一实测中「检测器对动漫脸检出率仅约 27%」是同一类脆弱性。双人图是 1216×832 并排半身构图，脸占比不算远景级，风险可控但要在步骤 3 评分里盯住 |
| 6 | InstantID 适合写实，二次元容易崩画风 | **部分属实，与我们实测有出入——以实测为准** | 外部共识：InstantID 训练数据偏真人肖像，用于手绘/动漫风有「写实化」漂移的风险（2026 生产指南）。但方案一实测里 InstantID 女臂风格分 (c) 80 是 8 行最高、脸合格 6/6，并没有崩；它真正的问题在男臂构图裁切（IdentityNet 关键点定位与构图相互作用），不是画风。结论：画风风险记为注意事项，不据此降级这条路线。来源：本任务评分文件「四、实测结果」、2026 角色一致性生产指南 |
| 7 | InstantID 在 16G 卡建议 FP8 量化版 | **说法有误** | InstantID 本体没有 FP8 版本，其文件就是 `ip-adapter.bin`（1.69GB）+ IdentityNet ControlNet（2.5GB）；SDXL FP16 底模 + InstantID 在 16GB 上本来就宽松（方案一已在这张 5070 Ti 上实跑），不需要为它做 FP8。此说疑似把底模的 FP8 打包（如 FLUX FP8）混到了适配器头上。不采纳 |
| 8 | ControlNet 权重 0.4–0.6，不要和 PuLID 同时拉满 | **属实，可作起始口径** | 与社区通行 practice 一致：两个条件都拉满会互相打架、先垮画质。我们步骤 3 是 SDXL 链（OpenPose + 胜出锁脸路线），同样适用「总条件量别拉满」的原则；OpenPose 起始强度吸收 0.5 左右（带内），姿势漂移时再上调 |
| 9 | PuLID 思路「和 GPT 提取人脸特征最像」 | **无法核实，不影响决策** | GPT 类闭源模型的内部实现不公开，这只是类比修辞。PuLID 本身的技术描述（InsightFace embedding + 交叉注意力注入、身份与姿势/光影解耦）属实，采不采纳只看实测与适配，与类比无关 |

---

## 5. 特别评估

### 5.1 ControlNet Depth 对双人图有没有实际增量？——没有，不上主线

我们的双人流程（最小规范步骤 3）是：Step 1 用 OpenPose 骨架出全局底图 → Step 2/3 用互斥硬掩码分别对男、女做局部重绘回贴。对照 Depth 能提供的东西逐项看：

- **锁两人空间层次**：Fig4 是并排构图，两人深度差本来就小，OpenPose 骨架 + 提示词已足够定住左右与前后；Depth 在这里加的信息量接近于零。
- **换背景不扭曲透视**：我们的背景是按提示词新生成的大殿内景，不是把 Fig4 的背景换掉——没有「原背景的深度结构」需要保。反过来，若拿 Fig4 提深度图当条件，等于把 Fig4 的房间几何强加给一张本应是新构图的图，与「同系列新图」的目标相冲突。
- **脸的透视保护**：步骤 3 里脸的变形风险主要来自 Step 2/3 的掩码重绘环节，而 Depth 是 Step 1 的全局条件，管不到重绘环节，保护不到点子上。

**结论**：Depth 对当前双人流程无实际增量，不上主线。只保留为排查工具：若 Step 1 底图出现两人比例/透视明显错误（大小头、空间穿插），可临时加 xinsir 的 SDXL Depth（权重文件现成、成本低）以 0.4–0.6 对照出一张，再决定去留——这是故障处置，不是流程变更。

### 5.2 PuLID-FLUX 权重：原文 0.7–0.85 vs 我们 runconfig 的 1.0 / 0.85 两档——主档不调，加一个备用档

- 两边口径的来源不同：runconfig 的 1.0/0.85 来自 v0.9.1 作者推荐（0.9–1.0）向下探一档；原文的 0.7–0.85 更接近 v0.9.0 时代口径和「与角色 LoRA 叠加时」的保守打法（2026 生产指南在叠 LoRA 场景下建议 PuLID 0.7–0.8）。我们不叠 LoRA，且第一目标是摸 80 线，**主档维持 1.0（验上限）+ 0.85（同种子对照）不变**。
- 原文有一点是对的：权重越高，脸越容易僵/塑料感。吸收方式不是改主档，而是**给 runconfig 加一条现成的处置**：若 0.85 档仍出现脸僵/塑料感，先加跑一小组 0.7 档同种子对照（4 张即可），并可同时把注入窗口 `end_at` 从 1.0 收到约 0.7–0.8（让采样后段脱离身份约束、恢复质感）——这两个动作都比直接改主档便宜，且不破坏与作者口径的可比性。此条写入结论清单，FLUX.1 臂上机时执行。

---

## 6. 最终结论（三类）

###

- PuLID-FLUX × FLUX.1-dev FP8：已是 runconfig 主链，原文只是复述。
- InstantID × 四个 SDXL 底模：已是四路线之一，方案一已实测，三臂排队中自动包含。
- OpenPose × SDXL 双人步骤：已写入最小规范步骤 3，权重已下载锁定。

###

1. **步骤 3 的 OpenPose 起始强度定为 0.5（0.4–0.6 带内）**：吸收到最小规范步骤 3 的 Step 1；姿势出现漂移时再上调，不要一上来拉满，同时遵守「锁脸与 ControlNet 不同时拉满」。
2. **FLUX.1 臂加装备用处置（不改主档）**：吸收到 `comfyui-task-01-flux1-pulid-runconfig.md` 第 5 节——1.0/0.85 两档维持；若 0.85 档仍脸僵/塑料感，加跑 0.7 档 4 张同种子对照，并可收 `end_at` 至 0.7–0.8 再比。

###

- PuLID-FLUX 配 SDXL 四底模 / FLUX.2 Klein：架构不合，判死（SDXL 已有 PuLID-SDXL，Klein 已有原生多参考；社区 Flux2 重构版未成熟，只观察不引入）。
- InstantID 配 FLUX.1 / Klein：无对应版本，判死。
- ControlNet 配 FLUX.2 Klein：无真 ControlNet，判死；配 FLUX.1：能配但本臂不用、且 16GB 显存不允许叠加，不上。
- ControlNet Depth 进双人主线：无实际增量（理由见 5.1），不上；仅留作 Step 1 透视出错时的排查对照。
- PuLID 多图（2–3 张）参考：与单张参考图的锁定规则冲突，不上。
- 「InstantID 用 FP8 版」：该版本不存在，不上。
- 原文「16G 完全扛得住」的显存结论：不采纳，继续以 runconfig 的卸载口径执行。

---

## 来源

- 本任务文件：`comfyui-task-01-flux1-pulid-runconfig.md`（显存预算与权重口径）、`comfyui-task-01-new-base-models-eval.md`（底模评估）、`comfyui-task-01-minimal-runnable.md`（步骤 3 与下载清单）、`comfyui-task-01-step2-scoring-rubric-deepseek.md`「四、实测结果」（InstantID 实测数据）
- [iimagined.ai：PuLID for Flux 教程](https://iimagined.ai/blog/pulid-flux)：作者官方 demo 峰值显存表（FP8+卸载 <17GB、脸模型上 CPU <15GB）、v0.9.1 作者设置口径
- [iimagined.ai：InstantID 说明](https://iimagined.ai/blog/instantid)：SDXL 专属、文件构成与许可
- [aiofm：InstantID 条目](https://www.aiofm.info/en/glossary/instantid)：「SDXL only, no Flux port」
- [2026 角色一致性生产指南（GitHub）](https://github.com/seanwinslow28/anima/blob/HEAD/docs/Image-Model-DR-2026/prompt-2-perplexity.md)：PuLID-FLUX 风格化场景打法（注入起始时刻、叠 LoRA 时 0.7–0.8）、InstantID 写实偏置、PuLID-Flux2 社区重构现状
- [comfy.icu：GR Apply PuLID Flux 节点文档](https://comfy.icu/node/GRApplyPulidFlux)：weight 合理区间、多参考 fusion 模式
- [PuLID-Enhanced 节点文档（DeepWiki）](https://deepwiki.com/sipie800/ComfyUI-PuLID-Flux-Enhanced/1.2-key-features-and-capabilities)：v0.9.0 推荐 0.8–0.95、v0.9.1 推荐 0.9–1.0
- [iFayens/ComfyUI-PuLID-Flux2（GitHub）](https://github.com/iFayens/ComfyUI-PuLID-Flux2) 与 [Fayens/Pulid-Flux2（HF）](https://huggingface.co/Fayens/Pulid-Flux2)：Klein 重构版的存在与成熟度
- [comfy.icu：Flux Klein ControlNet img2img](https://comfy.icu/node/FluxKleinControlNetImg2Img)：Klein 无真 ControlNet、深度图走 reference_latents 的变通做法
