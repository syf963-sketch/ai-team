# ComfyUI 任务 01 — FLUX.1-dev FP8（Kijai 版）+ PuLID-FLUX 上机配置

- 日期：2026-12-02（温哥华）
- 定位：生产流水线最后一棒（Pony → WAI → NoobAI → FLUX.2 Klein → **本臂**）。本文件只是装机预备文档，未下载、未上机。
- 依据：评估报告 `comfyui-task-01-new-base-models-eval.md` 第 4 节（结论：本批第二优先；非 SDXL 里唯一有成熟脸锁生态的候选）。
- 锁脸路线一句话：**PuLID-FLUX 特征注入——InsightFace + EVA-CLIP 从单张参考图提身份特征，ApplyPulidFlux 节点把特征注进 FLUX.1 的采样过程，与 SDXL 臂的 PuLID 是同门不同架构实现。**
- 许可警告先说：**FLUX.1-dev 本体是非商用许可（FLUX.1-dev Non-Commercial License），Kijai 的 FP8 量化不改变许可**。本臂只作技术实测；将来若选它做交付底模，须先向 BFL 买商用授权。PuLID 权重本身是 Apache 2.0。

---

## 1. 下载清单（照单下，文件名一字不差）

| # | 文件 | 放到哪 | 来源仓库（HF） | 大小 | SHA256 |
|---|---|---|---|---|---|
| 1 | `flux1-dev-fp8.safetensors`（主干，FP8 e4m3fn 系） | `models/diffusion_models/` | `Kijai/flux-fp8` | 11,901,525,888 B ≈ 11.90 GB | `1be961341be8f5307ef26c787199f80bf4e0de3c1c0b4617095aa6ee5550dfce` |
| 2 | `t5xxl_fp8_e4m3fn_scaled.safetensors`（T5-XXL 编码器，scaled 版） | `models/text_encoders/` | `comfyanonymous/flux_text_encoders` | 5,157,348,688 B ≈ 5.16 GB | `a498f0485dc9536735258018417c3fd7758dc3bccc0a645feaa472b34955557a` |
| 3 | `clip_l.safetensors`（CLIP-L 编码器） | `models/text_encoders/` | `comfyanonymous/flux_text_encoders` | 246,144,152 B ≈ 0.25 GB | `660c6f5b1abae9dc498ac2d21e1347d2abdb0cf6c0c8576cd796491d9a6cdd` |
| 4 | `flux-vae-bf16.safetensors`（FLUX VAE） | `models/vae/` | `Kijai/flux-fp8` | 167,664,710 B ≈ 0.17 GB | `0c0c8ac49850d6bd174107d4001685f4f6c876768a1c84dde751f2aed69f46ce` |
| 5 | `pulid_flux_v0.9.1.safetensors`（PuLID-FLUX 权重） | `models/pulid/`（没有这个文件夹就新建） | `guozinan/PuLID` | 1,142,099,520 B ≈ 1.14 GB | `92c41c3af322b02e58e1b32842e4601e08c8f16ec1fe80089dbe957df510f51d` |
| 6 | EVA-CLIP（EVA02-CLIP-L-14-336）+ InsightFace `antelopev2` + facexlib 检测模型 | 不用手动下 | 节点包**首次运行时自动下载** | 合计约 1.2 GB（估算，未核实逐个大小） | 装机时校验（首次运行后在节点包模型目录核对文件齐全即可） |

**防拿错对照表：**

| 别下错成 | 为什么不行 |
|---|---|
| Kijai 仓的 `flux1-dev-fp8-e5m2.safetensors` | e5m2 精度档更差；同仓还有一个显式命名的 `flux1-dev-fp8-e4m3fn.safetensors`（SHA `47d8dbdc…`，与 1 号同大小）——三个文件同为 11.90 GB，**只下 1 号这一个**，别重复占盘 |
| `t5xxl_fp16.safetensors`（9.79 GB） | 本臂显存贴边（第 6 节），编码器必须用 FP8 scaled 版；fp16 版是给大显存卡的 |
| `pulid_v1.1.safetensors` / `pulid_flux_v0.9.0.safetensors` | 前者是 SDXL 版 PuLID，后者是旧版 FLUX 权重；本臂只用 `pulid_flux_v0.9.1` |
| BFL 官方 `ae.safetensors`（335 MB）与 4 号二选一即可 | 两者是同一个 FLUX VAE 的不同打包；本单已选 Kijai 的 bf16 版，不要两个都下 |

---

## 2. 节点包清单

| 节点包 | 仓库 | 用途 | 备注 |
|---|---|---|---|
| ComfyUI 核心 | —（现有 0.46/0.47 系） | FLUX.1 加载/采样全是核心节点：`UNETLoader`、`DualCLIPLoader`、`FluxGuidance`、`ModelSamplingFlux` | 无需升级 |
| **ComfyUI_PuLID_Flux_ll** | `lldacing/ComfyUI_PuLID_Flux_ll` | PuLID-FLUX 的四个节点（见第 3 节） | **主链唯一第三方包**。装法：clone 进 `custom_nodes/` → `pip install -r requirements.txt` → 再 `pip install facenet-pytorch --no-deps` → 重启。要求 ComfyUI ≥0.3.7，我们的版本满足 |
| （备链，先不装）ComfyUI-InstantCharacter | ComfyUI Manager 里搜 `ComfyUI-InstantCharacter` | 腾讯 InstantCharacter 的单图角色一致性（Apache 2.0） | 只在 PuLID-FLUX 链路走不通时才启用；其权重在 HF `TencentARC/InstantCharacter`，文件清单与 SHA 本次未核实（装机时校验），不要提前下 |

**装 PuLID 包之前必做**：检查 `custom_nodes/` 里有没有旧的 `ComfyUI-PuLID-Flux`（balazik 版）或任何其他 PuLID-Flux 包——ll 版与它们**共用 `ApplyPulidFlux` 节点名，同装必冲突**（表现为启动报错或加载到错版本）。有就先删掉/禁用，只留 ll 版一个。

---

## 3. 锁脸链路（节点顺序，照这个接）

```
[模型加载]
UNETLoader(flux1-dev-fp8.safetensors) → ModelSamplingFlux(max_shift=1.15, base_shift=0.5, 1216×832)
DualCLIPLoader(clip_l.safetensors + t5xxl_fp8_e4m3fn_scaled.safetensors, type=flux)
VAELoader(flux-vae-bf16.safetensors)

[PuLID 锁脸四节点——插在 MODEL 主干道上]
PulidFluxModelLoader(pulid_flux_v0.9.1.safetensors)          ┐
PulidFluxEvaClipLoader                                       ├→ ApplyPulidFlux
PulidFluxInsightFaceLoader(provider=CUDA)                    ┘   (model=ModelSamplingFlux 输出,
LoadImage(角色参考图：测女用图2 / 测男用图3) ─────────────────┘    image=参考图, weight=见参数表,
                                                                   start_at=0.0, end_at=1.0)
                                                                 → 输出 MODEL 接 KSampler

[采样]
CLIPTextEncode(提示词) → FluxGuidance(guidance=3.5) → KSampler 正向条件（FLUX 无负向，负向接空条件即可）
EmptyLatentImage(1216 × 832)
KSampler(model=ApplyPulidFlux 输出, euler / simple / cfg=1.0 / steps=24 / seed)
  → VAEDecode → SaveImage
```

要点：
- PuLID 只改 MODEL 路径，不碰文本条件路径；接错到条件线上不会报错但完全不起效——出图后先验证「换参考图脸会不会变」，确认注入真的生效再批量。
- weight 是这条链路唯一的身份强度旋钮（v0.9.1 作者推荐 0.9–1.0），测试设计就用它分档（第 5 节）。

---

## 4. 参数表（与前几臂对齐项已标注）

| 参数 | 值 | 说明 |
|---|---|---|
| 尺寸 | **1216 × 832** | 全流水线锁定 |
| 步数 | **24**（可接受区间 20–28） | 非蒸馏模型，与 Klein 的 4 步不可比，评分时单记耗时 |
| CFG | **1.0**（KSampler）+ **FluxGuidance 3.5** | FLUX.1-dev 的标准接法：真实 guidance 走 FluxGuidance 节点，KSampler CFG 保持 1 |
| 采样器 / 调度器 | euler / simple | FLUX 官方例程口径；ModelSamplingFlux 位移按上表 |
| 种子 | **31001–31006** | 与前臂同组；先行集用 31001–31004 |
| PuLID weight | 主档 **1.0**、副档 **0.85** | 1.0 验锁脸上限，0.85 验「松一点脸是否更自然」（对应用户定过的：相似度可让步、脸必须好看不变形） |
| 提示词 | 正向、人物描述在前；含「18+」一行一次 | 与前臂同一提示词骨架 |

---

## 5. 测试设计（不要硬套 SDXL 的 4 路线 × 6 张）

**为什么不同构**：本臂只有 PuLID-FLUX 一条成熟链路（InstantCharacter 是备链，不是并行路线）；且 24 步 + 显存贴边，出图速度是 SDXL 臂的数倍慢，先小集验通断与显存，再扩量才不浪费机时。

**先行集（16 张）：**

| 组 | PuLID weight | 性别 | 种子 | 张数 | 测什么 |
|---|---|---|---|---|---|
| A | 1.0 | 男、女 | 31001–31004 | 8 | 锁脸上限：相似度能不能摸到 80 线 |
| B | 0.85 | 男、女 | 31001–31004 | 8 | 同种子对照：松一档后脸的自然度/变形率变化 |

**扩量规则**：
- A/B 任一组达标（insightface ≥80 + 不变形）→ 该组补 31005–31006 到 6 张中位数口径（+4 张），与前臂同尺下结论。
- 两组都不达标但接近（中位数 ≥70）→ 才启用 InstantCharacter 备链，同种子补 8 张对照，判断是 PuLID 的问题还是 FLUX.1 底模的问题。
- 两组都远离 80 线 → 本臂停测，不装备链，流水线收尾汇报。

**单张耗时要实测记录**：本臂是全流水线最慢的一臂，先行集第一张就掐表（评估报告对 5070 Ti 本地耗时未核实），若单张 >90 秒，扩量前先回报再决定。

---

## 6. 显存预算（RTX 5070 Ti 16 GB）——本臂是全流水线唯一贴边的一臂

| 文件 | 磁盘 | 运行时驻留（约） |
|---|---|---|
| 主干 FP8 | 11.90 GB | ~11.9 GB（采样全程常驻，卸不掉） |
| T5-XXL FP8 scaled | 5.16 GB | 编码时驻留，采样前自动卸载 |
| CLIP-L | 0.25 GB | 同上 |
| VAE | 0.17 GB | 解码时 ~0.2 GB |
| PuLID 权重 + EVA-CLIP + InsightFace | 1.14 GB + 约 1.2 GB | 注入阶段驻留约 2.3 GB |
| 采样激活（1216×832 latent） | — | 约 1.5–2 GB |
| **合计** | **文件约 19.8 GB** | **峰值约 15.5–17 GB** |

外部实测背书：PuLID-FLUX 走 FP8 + 卸载的整链占用约 17 GB（评估报告引 2026 角色一致性生产指南）——**在 16 GB 卡上就是会贴边甚至轻微溢出到系统内存**，能跑，但速度打折。

**处置（按顺序，先 1 后 2，不要跳步）：**
1. **默认动态卸载**：ComfyUI 默认会把文本编码器、PuLID 注入模块在采样前卸到内存——前提是**系统内存 ≥32 GB**（云端这台装机时先 `free -g` 确认；不足 32 GB 时溢出会直接卡死而不是变慢）。
2. **启动参数兜底**：若默认模式 OOM，重启 ComfyUI 加 `--reserve-vram 1.0` 给系统留呼吸空间；仍不行开 `--cpu-vae`（VAE 解码挪 CPU，慢几秒但省下解码峰值）。
3. **最后才动精度**：主干换 GGUF 量化版（`city96/ComfyUI-GGUF` 节点 + Q5_K_M 约 15 GB / Q4_K_S 约 12 GB 社区版）——这会引入新节点包和新的精度变量，换了要在评分表里单独标注，不与 FP8 结果混算。
4. 尺寸锁定 1216×832 **绝不为省显存改小**（横向可比性优先）；批量时一次只排 1 张，不要并发排队叠显存。

---

## 7. 装机顺序与已知坑

| 步 | 动作 | 坑 |
|---|---|---|
| 1 | 先只装第 1 节 1–4 号文件（纯 FLUX.1），跑官方文生图模板出 1 张 | **先把底模跑通再碰 PuLID**——FLUX 本身的报错（编码器配对、ModelSamplingFlux）和 PuLID 的报错混在一起没法定位 |
| 2 | 检查并清除其他 PuLID-Flux 节点包，只留 ll 版 | **本臂最容易失败的一步**：`ApplyPulidFlux` 同名冲突，症状是节点重复或启动静默加载错版本 |
| 3 | 装 ll 版节点包：requirements + `facenet-pytorch --no-deps`，重启 | facenet-pytorch 不加 `--no-deps` 会拖进一堆依赖并可能动 torch 版本 |
| 4 | 放 `pulid_flux_v0.9.1.safetensors` 到 `models/pulid/`，重启后确认 PulidFluxModelLoader 下拉里能看到它 | 下拉为空九成是文件没放对目录（`models/pulid/` 默认不存在，要新建） |
| 5 | 首次跑 PuLID 工作流，等 EVA-CLIP / antelopev2 / facexlib 自动下载完 | 云端机走代理时这一步最容易卡在下载超时；卡住就手动按节点报错路径补下对应文件，不要反复重启碰运气 |
| 6 | 单张验证：同一提示词换两张不同参考图各出 1 张，确认脸会跟着参考图变 | 脸不变 = 注入没生效（多半是 ApplyPulidFlux 没串进 MODEL 主干道），此时批量跑多少张都是白跑 |
| 7 | 按第 5 节先行集批量（A → B），SaveImage 前缀按组分开（`flux1pulid_A_female_` 等） | 第一张掐表记耗时（见第 5 节的 90 秒红线） |

---

## 来源

- HF 官方 API 文件清单与 SHA256：`Kijai/flux-fp8`、`comfyanonymous/flux_text_encoders`、`guozinan/PuLID`（2026-12-02 实时查询）
- [iimagined.ai：PuLID for Flux 安装与版本核查](https://iimagined.ai/blog/pulid-flux)：ll 版节点包为维护中的实现、节点名冲突、装机顺序
- [comfy.icu：PulidFluxModelLoader 节点文档](https://comfy.icu/node/PulidFluxModelLoader)：ll 版四节点链与 `models/pulid/` 放置规则
- [runcomfy：ComfyUI-InstantCharacter 节点文档](https://www.runcomfy.com/comfyui-nodes/ComfyUI-InstantCharacter/instant-character-load-model)：备链节点包存在与加载方式
- 本任务评估报告 `comfyui-task-01-new-base-models-eval.md` 第 4 节（许可、约 17 GB 显存实测、生态结论）
