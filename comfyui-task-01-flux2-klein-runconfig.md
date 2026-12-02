# ComfyUI 任务 01 — FLUX.2 Klein 4B（Distilled）上机配置

- 日期：2026-12-02（温哥华）
- 定位：生产流水线第 5 棒（Pony → WAI → NoobAI → **本臂** → FLUX.1）。本文件只是装机预备文档，未下载、未上机。
- 依据：评估报告 `comfyui-task-01-new-base-models-eval.md` 第 3 节（结论：本批第一优先，Apache 2.0，值得排队实测）。
- 锁脸路线一句话：**没有插件路线——走 FLUX.2 原生多参考编辑：参考图经 VAEEncode + ReferenceLatent 链注入条件，模型在采样时「看着参考图画」，身份保持靠架构原生能力。**

---

## 1. 下载清单（照单下，文件名一字不差）

主干有两个可选精度，**默认下 BF16 版**（蒸馏版对五官锐度已有取舍，不再叠 FP8 的精度损失）；FP8 版只作显存兜底备选，不要两个都下。

| # | 文件 | 放到哪 | 来源仓库（HF） | 大小 | SHA256 |
|---|---|---|---|---|---|
| 1 | `flux-2-klein-4b.safetensors`（BF16，主用） | `models/diffusion_models/` | `Comfy-Org/Flux-2-Klein-4B` 的 `split_files/diffusion_models/`（与 BFL 官方仓 `black-forest-labs/FLUX.2-klein-4B` 根目录同名文件为同一 blob） | 7,751,105,712 B ≈ 7.75 GB | `ec3d4e733a771f61c052fb4856c48b336c55eaf2c65487c2a1faeb9bbda7a343` |
| 1' | `flux-2-klein-4b-fp8.safetensors`（FP8，备选，二选一） | `models/diffusion_models/` | `black-forest-labs/FLUX.2-klein-4b-fp8` | 约 4.07 GB（第三方核算口径） | 装机时校验（下载后本地算 sha256 与 HF 文件页比对） |
| 2 | `qwen_3_4b.safetensors`（Qwen3 4B 文本编码器） | `models/text_encoders/` | `Comfy-Org/Flux-2-Klein-4B` 的 `split_files/text_encoders/` | 8,044,982,048 B ≈ 8.04 GB | `6c671498573ac2f7a5501502ccce8d2b08ea6ca2f661c458e708f36b36edfc5a` |
| 3 | `flux2-vae.safetensors`（FLUX.2 VAE） | `models/vae/` | `Comfy-Org/Flux-2-Klein-4B` 的 `split_files/vae/` | 336,211,292 B ≈ 0.34 GB | `868fe7b343cc8f3a19dbcfcafbc3d5f888802be3f89bd81b65b3621a066ce8f3` |

**防拿错对照表（同仓/同族最容易下错的四个文件，下之前逐字对）：**

| 别下错成 | 为什么不行 |
|---|---|
| `flux-2-klein-base-4b.safetensors` | 那是**未蒸馏的 base 版**（约 50 步、参数完全不同），本臂测的是蒸馏版 |
| `flux-2-klein-9b*.safetensors` / `qwen_3_8b*.safetensors` | 9B 版的文件与编码器；且 9B 是非商用许可，与本臂 Apache 2.0 的前提不符 |
| BFL 官方仓里的 `vae/diffusion_pytorch_model.safetensors`（168 MB） | 那是 Diffusers 布局的 VAE，ComfyUI 用的是上表 Comfy-Org 的 `flux2-vae.safetensors`（336 MB），别混 |
| `qwen_3_4b_fp4_flux2.safetensors` | 同仓的 FP4 量化编码器，精度更低，本臂不用 |

许可证：主干、编码器、VAE 均为 Apache 2.0（BFL 官方仓与 Comfy-Org 重打包仓的卡面许可一致），可商用。

---

## 2. 节点包清单

| 项 | 内容 |
|---|---|
| 第三方节点包 | **零。不需要装任何 custom_nodes。** |
| ComfyUI 核心 | FLUX.2（含 klein）是 ComfyUI 核心原生支持：`UNETLoader`、`CLIPLoader`（type 选 `flux2`）、`ReferenceLatent`、`Flux2Scheduler`、`CFGGuider`、`SamplerCustomAdvanced` 全是核心节点。官方模板工作流名：`image_flux2_klein_image_edit_4b_distilled`（编辑/多参考）与 klein 文生图模板，装机时从 ComfyUI 模板库直接调出改参数，不要从零搭 |
| 版本要求 | 我们的实例是 0.46/0.47 系，FLUX.2 主线与 klein 支持均已进核心（评估报告口径）；**装机第一步先在模板库里确认能看到 klein 4B distilled 模板**，看不到就先升级 ComfyUI 核心（升级前备份 `custom_nodes/` 与已有工作流 JSON，防 SDXL 臂的节点包被连带影响） |
| 参考图预处理 | 核心节点 `ImageScaleToTotalPixels`（把参考图缩到指定总像素）即可，不需要 KJNodes 等工具包（社区工作流里常见 KJNodes 只是习惯，不是必需） |

---

## 3. 锁脸链路（节点顺序，照这个接）

```
[模型加载]
UNETLoader(flux-2-klein-4b.safetensors)
CLIPLoader(qwen_3_4b.safetensors, type=flux2)
VAELoader(flux2-vae.safetensors)

[参考注入——本臂的"锁脸"就在这三步]
LoadImage(角色参考图：测女用图2 / 测男用图3)
  → ImageScaleToTotalPixels(megapixels=1.0)        ← BFL 建议：多参考时单张参考≤1MP
  → VAEEncode(flux2-vae)
  → ReferenceLatent(latent=上一步, conditioning=正向条件)   → 得「带身份的正向条件」
（可选第二参考）LoadImage(图1 风格锚)
  → ImageScaleToTotalPixels(megapixels=0.5)
  → VAEEncode → ReferenceLatent 再串一次（链式叠加在同一个正向条件上）
负向：正向条件 → ConditioningZeroOut → 同样串一遍 ReferenceLatent 链（官方模板做法，防参考信息只进正向导致漂移）

[采样]
CLIPTextEncode(提示词：人物外貌描述在前 + 场景/动作，FLUX 无负向提示词，只写正向)
EmptyLatentImage(1216 × 832)                       ← 两边都是 16 的倍数，合法
RandomNoise(seed) + Flux2Scheduler(steps=4, width=1216, height=832)
  + KSamplerSelect(euler) + CFGGuider(cfg=1.0)
  → SamplerCustomAdvanced → VAEDecode → SaveImage
```

要点：
- ReferenceLatent **没有强度滑杆**——身份强弱只能靠参考图本身（清晰度、面部占比）与提示词调节，这与 SDXL 臂调 weight 的手感完全不同，评分时要单独记这一项。
- 参考图顺序：角色图先串、图 1 后串（身份优先于风格）。
- 纯文生图基线组：把 ReferenceLatent 整段断开，其余参数一字不变。

---

## 4. 参数表（与前几臂对齐项已标注）

| 参数 | 值 | 说明 |
|---|---|---|
| 尺寸 | **1216 × 832** | 全流水线锁定，与前臂一致 |
| 步数 | **4** | 蒸馏版固定 4 步；改步数不提质，只偏离蒸馏点 |
| CFG / guidance | **1.0**（CFGGuider） | 蒸馏版 guidance 已内嵌，CFG 必须 1 |
| 采样器 | euler | 官方模板默认 |
| 调度器 | Flux2Scheduler（steps=4，按 1216×832 生成 sigma） | 核心节点，不要用 KSampler 的普通 scheduler 代替 |
| 种子 | **31001–31006** | 与前臂同一组种子，横向可比；先行集用 31001–31004（见第 5 节） |
| 参考图缩放 | 角色图 1.0 MP；图 1 风格图 0.5 MP | BFL 多参考建议口径 |
| 提示词 | 正向、人物描述在前；含「18+」一行一次（全流水线统一底线，不叠加同义词） | 与前臂同一提示词骨架，只换采样参数 |

---

## 5. 测试设计（不要硬套 SDXL 的 4 路线 × 6 张）

**为什么不同构**：SDXL 臂的「4 路线」是 4 个不同插件；Klein 只有一条原生链路，可变的维度只有**参考组合**。硬凑 4 路线只会测出 4 份同义数据。

**先行集（36 张，生成是秒级，瓶颈在评分不在出图）：**

| 组 | 参考组合 | 性别 | 种子 | 张数 | 测什么 |
|---|---|---|---|---|---|
| A | 仅角色图（图2/图3） | 男、女 | 31001–31004 | 16 | 原生保脸的裸实力（与 SDXL 臂最可比的一组） |
| B | 角色图 + 图1 风格锚 | 男、女 | 31001–31004 | 16 | 加风格参考后，脸与画风哪个先动 |
| C | 无参考（纯文生图） | 男、女 | 31001–31002 | 4 | 底模裸画风基线，判断厚涂质感差距是底模的还是参考链路的 |

**扩量规则**：A/B 任一组出现达标苗头（按既定验收：insightface ≥80 线 + 脸不变形），把该组种子补满 31005–31006（+8 张）凑到与前臂同口径的 6 张中位数再下结论；两组都不达标就停在本臂，不补量，直接进下一棒 FLUX.1。

**评分口径**：与前臂同一把尺（图 1 风格贴合、脸相似度 80 硬线、脸不变形一票否决），评分表另加一列「参考链路备注」（无 weight 可调，漂移原因只能记在这列）。

---

## 6. 显存预算（RTX 5070 Ti 16 GB）

| 文件 | 磁盘 | 运行时驻留（约） |
|---|---|---|
| 主干 BF16 | 7.75 GB | 采样阶段驻留 ~7.8 GB |
| Qwen3 4B 编码器 | 8.04 GB | 编码阶段驻留 ~8.1 GB，采样前 ComfyUI 自动卸载 |
| VAE | 0.34 GB | 解码时 ~0.4 GB + 参考图 VAEEncode 的瞬时占用 |
| 参考 latent（1–2 张） | — | <0.5 GB |
| **峰值** | **文件合计 16.13 GB** | **约 13 GB**（BFL 官方口径：整机约 13 GB 可跑；编码器与主干不同时满载，靠 ComfyUI 动态卸载错峰） |

处置：**默认不需要任何 offload 设置**，是全流水线显存最宽松的一臂。万一装机实测 OOM（驱动/版本差异），按顺序兜底：① 主干换 FP8 版（4.07 GB，峰值降到约 9–10 GB）；② 仍不行再给编码器换同仓 FP4 版。不要一上来就用量化版测画风——先保精度，量化只作退路。

---

## 7. 装机顺序与已知坑

| 步 | 动作 | 坑 |
|---|---|---|
| 1 | 打开 ComfyUI 模板库，确认有 klein 4B distilled 编辑模板 | **最容易失败的一步**：版本不够时模板/节点缺失（`ReferenceLatent`、`Flux2Scheduler` 找不到）。先解决版本，别硬搭替代节点 |
| 2 | 下第 1 节三件套，逐个核 SHA256 再放目录 | 文件名只差 `base`/`fp8`/`9b` 一个词，下错了不报错、直接跑出另一套参数的结果——**装机事故多半出在这里**，核对表在第 1 节 |
| 3 | 先跑官方文生图模板出 1 张（不接参考） | 验证主干+编码器+VAE 三件套本身通 |
| 4 | 再跑官方编辑模板，单参考（只接角色图）出 1 张 | 验证 ReferenceLatent 链；这一步出问题多半是参考图没过 VAEEncode 或负向没串 ReferenceLatent |
| 5 | 按第 5 节先行集批量跑（A → B → C） | 批量前把 SaveImage 前缀按组分开（`klein_A_female_` 等），方便看板按底模/组别归档 |
| 6 | 参考图保持原图喂入，只用 ImageScaleToTotalPixels 缩放 | 不要预先裁脸——Klein 的编辑链用整图语义，裁成大头照反而丢发型/服装身份信息 |

---

## 来源

- HF 官方 API 文件清单与 SHA256：`black-forest-labs/FLUX.2-klein-4B`、`Comfy-Org/Flux-2-Klein-4B`（2026-12-02 实时查询）
- [ComfyUI 官方模型目录：FLUX.2 Klein 文件与模板](https://docs.comfy.org/catalog/models/bfl/flux-2-klein)
- [mazleyou/continuity-board](https://github.com/mazleyou/continuity-board)：官方编辑模板的多参考 ReferenceLatent 链路与 1MP 参考口径的实作
- [QuantaCloud FLUX.2 ComfyUI 指南](https://quantacloud.net/guides/flux-2-comfyui)：fp8 主干 4.07 GB 与整机文件量核算
- 本任务评估报告 `comfyui-task-01-new-base-models-eval.md` 第 3 节（许可、13 GB 官方显存口径、身份保持证据与风险）
