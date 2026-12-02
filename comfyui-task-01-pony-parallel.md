# ComfyUI 任务 01 — Pony 平行方案（第二套完整方案，与 Animagine 主方案并排测）

- 日期：2026-12-02（温哥华 2026-12-01 晚）
- 决定：用户 2026-12-02 14:38 CST 语音通话新定——**Pony 不再只是 v2 里的一轮对照，要作为第二套完整方案也启动，明天云端和 Animagine 主方案并排测，看哪套更好使。**
- 状态：**只做文字方案。未租卡、未下载、未执行。** v2（Animagine 主方案）此刻正在 Gate 1 重审中（豆包 Pro 在审），**本文件是独立的新文件，不改 v2 文件、不打断那次审稿。** 明天云端执行的前提不变：v2 的 Gate 1 重审先通过，并排测试才能开跑；如果 v2 重审又是 KILL，本平行方案也一起停，不要租卡、不要下载。
- 主方案仍是 Animagine：`comfyui-task-01-final-plan-v2.md`。本文件只写 Pony 这一臂，Animagine 那一臂的写法、参数、关口以 v2 为准，不在本文件里重定。
- 锁死项（两臂共用，不许各改各的）：交付尺寸只用 **1216×832 横版**；图 1 风格定死，图 3 男永久锁死、图 2 女可换插槽；提示词里 **“18+”只写一行一次**；硬件 RTX 5070 Ti 16G；验收用 Q4 的表（Muse 目测 6 维、取中位数、盲比，机器数只记录，用户一票否决）。

---

## 0. 一句话 + 变化点

**一句话：Pony Diffusion V6 XL 按 Pony 方言完整跑一遍 Q1 阶段 1（单人 B1/B2/B3）+ Q2 双人（D1/D2/D3）+ R1/R2，与 Animagine 组同场景、同 seed、同 4 张、同打分表并排盲比；只有脸维和画风维中位数同时比 Animagine 最好那组高 10 分以上，才汇报换主底模，否则主底模不变。**

与 v2 相比，本文件改掉的只有一件事：

| v2 原来的写法 | 本文件的新写法 |
|---|---|
| Pony 只作一轮对照：P1（B1）单人各 4 张，P2（B3）只在 P1 脸维 ≥60 时才跑；双人只在锁死的主底模上测，Pony 不测双人 | Pony 是完整第二套方案：单人 P1/P2/P3 全跑，双人 D1/D2/D3 在 Pony 上也全跑（姿势同样锁死图 4 并排站立），R1/R2 在 Pony 上也各测 4 张；最后两臂并排比总分 |

其余不变：WAI-Illustrious v16 仍是备用，只在 Animagine 单人全不过且 W1 过了时才升格（见 v2 §3.1/§5.2）；Pony 对照过了 10 分以上也不擅自换主底模，先停下来向用户汇报（见 §5）。

---

## 1. Pony 底模定哪个版本、文件名、大小、来源

| 项 | 内容 | 核实状态 |
|---|---|---|
| 底模 | **Pony Diffusion V6 XL** | 已核实（Q5 §1-B、§4；v2 §3.1/§5.2） |
| 文件名 | `ponyDiffusionV6XL.safetensors`（**以实际下载页的文件名为准**，v2 §8.3 L3 同样写“以实际文件名为准”） | **未核实**——Q5/v2 只写了这个名字，没有在下载页上逐字节核对过；租卡当天以下载页为准，不要把本文件名当成下载链接 |
| 大小 | **约 6.9 GB** | **未核实**——Q5/v2 写的约数；以实际下载页为准。Animagine 是 6.94 GB（已核实），两者同一档，16G 卡上跑起来没有档次差别 |
| 来源 | HF / Civitai 257749（Q5 §8、v2 §8.3 L3） | 未逐项核实到具体仓库页；下载时以 HF / Civitai 当页为准。不要用不知名的第三方镜像 |
| 底子 | SDXL 底模，训练数据约 2.6M 张，动漫 / 卡通 / 兽人 / 小马约 1:1，约一半是 NSFW 语料（Q5 §1-B） | 有来源（andrewaltimit Pony 文档）；本任务是成年穿衣图，不沾红线，见限制备忘 |
| VAE | 不用另下——共用 MUST-A 里的 `sdxl_vae.safetensors`（335 MB，已核实） | 已核实（v2 §8.1 M2） |
| 许可 | 改良 FAPL 1.0-SD，限制商业化推理（monetized inference 需作者授权） | Q5 §6-5 已记：本任务是用户个人出图、不卖图，**不触发**；以后要卖图再查授权，不要现在就把它当成否决 Pony 的理由 |

**不要下的东西（现在）：** 不要提前下任何 Pony 专属 LoRA（角色、风格、概念 LoRA）。Pony 的 LoRA 生态最大是它以后的优势，不是明天的必需品；明天只测底模本身 + Q1 的脸锁，LoRA 等主底模定下来、阶段 2 要训时再说。而且 SDXL 的 LoRA 不跨血统——Pony 上训的 LoRA 不能用在 Animagine/Illustrious 上，反过来也一样（Q5 §2 末尾，Nlog 实测），提前下 Pony LoRA 只会占地方。

---

## 2. Pony 的提示词写法和 Animagine 的区别

### 2.1 方言对照表（翻译完先逐项对表，再出图）

| 项 | Animagine（主方案，v2 §3.1/§3.5） | Pony（本方案） |
|---|---|---|
| 开头 | 人物 / 场景先写，质量词放最后 | **`score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up` 放最前**，然后才是人物 / 动作 / 场景 |
| 质量词 | `masterpiece, best quality, absurdres` 放最后 | 不用这套；质量由 score 串承担 |
| 来源 / 分级词 | 不用 | **`source_anime` + `rating_safe`**，放在人物 / 场景之后、细节词之前 |
| CLIP skip | 默认（不设 -2） | **`CLIP Set Last Layer` 设 -2**（Q5 §4；v2 §3.1） |
| CFG | 5 | **7** |
| 步数 / 采样器 | Euler a，25–28 步（28 起步） | **Euler a，25 步** |
| 负向 | 长负向（v2 §3.5：lowres、bad anatomy、bad hands、text、extra digits、cropped、worst quality、low score、bad score、average score、signature、watermark、blurry、deformed face、swapped face、duplicate person、checker background、black background、glitch、plastic skin、3d render、photorealistic） | **Pony 作者说负向通常不需要；只加 `score_6_up, score_5_up, score_4_up` 这一串，不要搬 Animagine 的长负向**（Q5 §4） |
| 计数标签 | 不用 `1girl` / `1boy`，用 plain English 的 adult woman / adult man | 同样不用计数标签，人物写法与 Animagine 版逐项对齐（见 2.2） |
| “18+” | 只写一行一次 | **同样只写一行一次**，不加娃娃脸、少女等同义描述；`rating_safe` 是分级标签，不是年龄描述，不算在“18+”那一行里 |

**翻译对表（翻完先对表，再出图，翻丢了先修翻译，不要出图）：** 场景（宫殿大厅、暖光、青金）✓、人物（女白发琵琶蓝白裙 / 男黑白长发白袍黑肩甲）✓、动作（并排站立、面对面）✓、服装配饰（琵琶、黑肩甲、金流苏、黑腰带）✓、画风词（厚涂、暖光、细节密）✓、`18+` 只写一次 ✓。任何一项翻丢了，先修翻译，不要出图——**翻译本身就是变量，测出来的差可能是“翻译差”不是“底模差”（Q5 §2 攻击 D）。**

### 2.2 Pony 版提示词（与 v2 §3.5 的 Animagine 版同一场景，逐项翻译）

正向（Pony 方言；场景先用图 4 宫殿大厅占位，等用户给第一张新场景再换，两臂同换）：

```
score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up,
adult woman with long white silver hair in a bun, red eyes, holding a pipa Chinese lute, dark blue dress with sheer white sleeves and gold jewellery, standing on the left, gentle expression,
adult man with long black hair with white streaks, stern expression, white robe with black shoulder armour and gold tassels, black belt, standing on the right, calm confident pose,
the two adults together in a bright palace hall, facing each other, natural poses, consistent faces, hair and costumes, warm lighting on skin and fabric, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, 18+,
source_anime, rating_safe
```

负向（只加 score 串）：

```
score_6_up, score_5_up, score_4_up
```

注意：单人测试时只留那个人那一段人物描述 + 共享场景，另一人的描述删掉，不要留着——留着就是双人提示词，单人分就测歪了。双人测试时左右顺序须与 IPAdapterRegional 遮罩 / PuLID 左右加载顺序一致（女左、男右）。

### 2.3 并排对比时，哪些变量必须相同，哪些只能按 Pony 方言换

**必须相同（不许各改各的，否则比出来的差分不清是谁的错）：**

- 场景：图 4 宫殿大厅并排站立，女左、男右，身体不重叠；用户给新场景之前，两臂都用这个姿势。
- Seed：同批 4 张，两臂用同一组 seed（先随机筛、定稿后固定）。
- 分辨率：1216×832 横版，两臂都是原生出图，不放大。
- 参考图：同一套抠图——图 2 女 `A_face.png` / `A_full.png`、图 3 男 `B_face.png` / `B_full.png`（BiRefNet_toonout 抠图，PNG 带透明），图 1 `style_ref.png` 整幅；图 4 不进任何参考图节点。
- IPAdapter 权重起步：Plus 0.75（扫 0.65/0.75/0.85）、风格分支图 1 单独 0.5（扫 0.4/0.5/0.6）、FaceID 0.7（只在认出脸时用）。两臂起步权重相同，扫表相同。
- 打分：同一张 Q4 打分表（6 维、0–100、取中位数、盲比、同批同场），同一批 4 张在同一次会话里打完；机器数同表记录、永不作关口。
- FaceDetailer：一遍，去噪 0.35–0.5（先 0.4），guide_size 768，bbox_threshold 0.5，feather ≥5。

**只能按 Pony 方言换（换了要记下来，不要当成“没换”）：**

- 提示词方言（§2.1/§2.2）、CLIP skip（默认 → -2）、CFG（5 → 7）、步数（28 起步 → 25 步）、负向（长负向 → 只加 score 串）。
- R2 精修去噪：两臂都是 0.2–0.35，但 Pony 上去噪稍高就改脸的风险要分底模记——Animagine+R2 过了，不等于 Pony+R2 也过了（Q5 §0）。

**先跑一张 Pony 空跑图（不带 IPAdapter），再进 IPAdapter 对照：** 确认“Pony 自己能出干净动漫宫殿”再进 P1；空跑图都不像动漫，先修翻译，不要怪底模（Q5 §2 攻击 D、§4）。

---

## 3. Pony 路线的身份锁怎么测

### 3.1 最大的风险：FaceID 在 Pony 上可能很差

- Civitai 上一个 SDXL/Pony 全流程作者的原话（**单创作者经验，未经多方核实**，Q5 §6-4）：“FaceID works very badly with pony unfortunately. It's best to use it only with SDXL models!”
- 本文件只用它来决定测试顺序，不用它来断言“Pony 上 FaceID 一定不行”——P1 的实测结果才是证据。
- 如果 P1 脸维很低，先看空跑图和翻译对表有没有问题，再看 FaceID 分支是不是根本没起作用，不要直接判“Pony 不行”。

### 3.2 Q1 的 B1/B2/B3 在 Pony 上怎么对应

| 组 | 路线 | Pony 上的设置 | 开跑条件 |
|---|---|---|---|
| **P1（先跑）** | Plus + FaceID（= Q1 的 B1） | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；FaceID Plus V2 0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；风格分支图 1 单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内；Pony 方言 + CLIP skip -2 + CFG 7，Euler a 25 步 | 单人先女后男，各 4 张；先出空跑图确认 Pony 自己能出干净动漫宫殿 |
| **P2（接着跑）** | Plus + PuLID SDXL（= Q1 的 B3） | Plus 同 P1；PuLID v1.1，method fidelity，weight 0.8，start 0.0，end 1.0；Pony 方言同 P1 | v2 原来写“只在 P1 脸维 ≥60 时才跑”；**本平行方案改成：P2 不设这个门槛，P1 跑完就跑 P2**——因为 Pony 这一臂现在是完整方案，不是“一轮对照”，PuLID 是它最可能绕过 FaceID 短板的脸锁，不测就不知道。单人各 4 张 |
| **P3（最后跑）** | Plus + InstantID（= Q1 的 B2） | Plus 同 P1；InstantID adapter 0.8，ControlNet 0.5；只用于特写/正脸，姿势锁死是已知代价，换姿势时降权或不用；Pony 方言同 P1 | P1、P2 跑完后跑，单人各 4 张。理由：aiofm 的横向对比说 SDXL 上 InstantID 通常比 FaceID 紧，但在 Pony/Illustrious 上有时迁移不好（Q1 §4），所以放最后，不当 Pony 的首轮 |
| **P-A-control（对照，只跑一次）** | 单图直训 LoRA（= Q1 的 A-control） | 与 Animagine 的 A-control 同一套做法（BiRefNet 去背景、升 2K、裁 7–9 张、重复 5、epoch 10、rank 16、约 350–450 步、故意欠训），**但在 Pony 底模上训**，生成权重 0.6 和 0.8 各测 4 张，同提示词（Pony 方言）、同 seed 与 P1 对照 | 只为实证“单图直训在 Pony 上行不行”，不作主路线；预期是过拟合，如果意外地好，以实测为准 |

**InsightFace 是三条脸锁的共同依赖：** FaceID、InstantID、PuLID 同样要 InsightFace 的 `antelopev2` 做人脸检测（Q3/v2 §4 第 2 步）。第 2 步 InsightFace 2.1 测不通时，Pony 这一臂也走同一条退路——只用 IPAdapter-Plus（P1 的 Plus 部分），FaceID / InstantID / PuLID 当天不跑；**不要拿 InstantID/PuLID 当成 FaceID 装不上的退路**，三者是同一个依赖。退路不是失败。

**风格分支在 Pony 上要开得更高吗？** Q5 §2 攻击 B 指出：Pony 的画风离图 1 最远，风格分支（图 1，0.5）要比 Animagine 时开得更高才压得住它自己的底色，权重一高脸又容易漂。这是 Pony 最大的结构性劣势。**本文件不预设“Pony 风格开 0.6/0.7”——先按 0.5 起步扫 0.4/0.5/0.6，画风维中位数 <85 时再按扫表往上试一档，试完记下来，不要一次跳到 0.8。**

### 3.3 双人在 Pony 上怎么测（D1/D2/D3，姿势同样锁死）

测试姿势（先锁死，两臂相同）：图 4 宫殿大厅并排站立，女左、男右，身体不重叠。用户第一张新图的场景/动作/表情还没给，在用户给之前，测试一律用这个姿势。

| 组 | 路线 | Pony 上的设置 | 张数 |
|---|---|---|---|
| **P-D1（主路线）** | IPAdapterRegional + 左右遮罩，姿势锁死 | Plus 各 0.6–0.7，FaceID 各 0.6–0.7（只在认出脸时用）；风格分支图 1 单独 0.5；基底提示词只写共享场景（Pony 方言），每区提示词只写那个人，两区中间小重叠；左右顺序 = 提示词顺序 = 遮罩顺序。**男分支锁死**：男参考图、男提示词、男权重固定，换女时原样不动；**女分支是插槽**：当前女 = 图 2，换女只换女参考图 + 女提示词，权重按新女重测。`IPAdapterRegional` 在云端 Manager 里有没有、是哪个版本，第 1 步核对时一并记下，没有就走 P-D2/P-D3 | 4 张 |
| **P-D1-S（换女测试，P-D1 通过后同一天跑）** | 同 P-D1，只换女 | 男分支、底模、风格分支、seed、姿势全部不动，只换女参考图 + 女提示词，出 4 张。目前没有第二张女图：先用图 2 女的不同姿势/服装当代理，测“换人流程通不通”，不把代理结果当成“新女角色已锁定” | 4 张 |
| **P-D2（P-D1 不过、或脸换边时，同一天接着跑）** | 先构图、后锁脸 | 第 1 遍：只用区域提示词（Pony 方言，不带脸 ID）出双人构图，挑构图最对的一张冻结；第 2 遍：按实际脸位置画脸部蒙版，逐人蒙版重绘（男脸只用男的 FaceID/InstantID，女脸只用当前女的 FaceID/InstantID），去噪 0.4–0.5，另一人全程被蒙版挡住；最后 FaceDetailer 一遍。换女时只重做女脸那一遍，男脸那一遍不动 | 4 张 |
| **P-D3（备用，仅并排不重叠）** | 单人定格、再补画另一人 | **定格男、补画女**：用 Pony 阶段 1 最好的**男**单人图原像素放右半幅，左半幅空地只用当前女的分支 `SetLatentNoiseMask` 重绘（去噪 1.0，右半幅在蒙版外）；负向加 `2girls, multiple girls, crowd, duplicate`（Pony 负向只加 score 串的规则在这里让位——防翻倍的词必须写，写完记下来），左半幅只留一个身体的宽度，防女翻倍。换女时男那半幅原封不动，只重画左半幅 | 4 张 |

**双人通过关口（与 v2 §5.3 逐字对齐，两臂同一把尺子）：** (a) 4 张里至少 3 张零串模；(b) 每人脸在至少 2/4 张里 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风 ≥85%（双人这关先按 85%，不是终验收的 90%）；(d) 换一个并排姿势后，串模率不升到 2/4 以上；(e) 换女关口：P-D1-S / P-D2-S 后男脸仍 ≥70% 且零串模。
**达不到怎么办：** P-D1 不过 → 同一天跑 P-D2；P-D2 不过 → 跑 P-D3（仅并排）；P-D1+P-D2+P-D3 都不过 → 停下来，向用户汇报，**不要进阶段 2 的 LoRA 训练**（LoRA 只会把双人串模的错误固化下来）。换女测试不过 → 停下来汇报，不要进男 LoRA 训练。

**阶段 2 在 Pony 上怎么训（只有 Pony 单人 + 双人都通过才开）：** 数据集用 Pony 阶段 1 最好的那条路线（P1/P2/P3 里胜出的那条）生成的 15–20 张图，同 Pony 底模、同风格分支，换 20–30 个不同提示词挑出来；**不要直接拿 Animagine 阶段 1 生成的图去训 Pony 的 LoRA**——数据集要跟底模的分布对得上，LoRA 血统跟底模绑定。训练设置与 v2 §6 相同（Kohya，rank 16–32，alpha 与 rank 相同，LR UNet 1e-4 / 文本编码器 5e-5，步数 1,500–2,000 步，每 500 步存 checkpoint），**只训男 LoRA，长期复用；女按场景训、不永久化。** 换主底模的代价就是男 LoRA 重训一遍（见 §5），所以 §5 的门槛写得很高。

---

## 4. R1 / R2 在 Pony 上也测

同提示词（Pony 方言）、同 seed，各 4 张；R1 直接交付，R2 低去噪 0.2–0.35 精修一遍。记每张的采样时间、精修时间、全流程时间、显存峰值、6 维分（尤其画风维）。**时间精确数云端实测后填表，现在不编。** R1 是批量测试的默认，R2 只对最好 1–2 张做终图精修。**R1/R2 的分要分底模记**——Animagine+R2 过了，不等于 Pony+R2 也过了；反过来也一样（Q5 §0）。

---

## 5. 并排对比表：怎么量，才算证明

### 5.1 对比分组（明天云端第一天，顺序）

| 顺序 | 组 | 底模 | 内容 |
|---|---|---|---|
| 1 | M1/M2/M3 | Animagine | v2 §5.1 阶段 1 单人（B1/B2/B3），先女后男，各 4 张 |
| 2 | P1/P2/P3 | Pony | 本文件 §3.2 单人，先女后男，各 4 张（P1 → P2 → P3） |
| 3 | D1/D2/D3（+ D1-S/D2-S） | Animagine | v2 §5.3 双人，姿势锁死 |
| 4 | P-D1/P-D2/P-D3（+ P-D1-S） | Pony | 本文件 §3.3 双人，姿势锁死 |
| 5 | R1/R2 | Animagine | v2 §5.4，主底模上各 4 张 |
| 6 | R1/R2 | Pony | 本文件 §4，Pony 上各 4 张 |

**对照铁律（两臂共用）：** 同场景、同 seed、同分辨率 1216×832、同参考图、同打分表，各组各出 4 张，放在一起盲比，不要分开几天比。打分时不看路线名、不看底模名、不看权重、不看 seed、不看上一轮的分数；4 张图打乱顺序打分，同一批 4 张在同一次会话里打完。

### 5.2 并排对比表（每批 4 张，Muse 目测 6 维，取中位数）

| 组 | 底模 / 路线 | 脸 A 女中位数 | 脸 B 男中位数 | 头发中位数 | 服装中位数 | 画风中位数 | 姿势自由度中位数 | 串模张数 | 过关张数（脸≥70） |
|---|---|---|---|---|---|---|---|---|---|
| M1 | Animagine / B1 Plus+FaceID |  |  |  |  |  |  | /4 | /4 |
| M2 | Animagine / B2 Plus+InstantID |  |  |  |  |  |  | /4 | /4 |
| M3 | Animagine / B3 Plus+PuLID |  |  |  |  |  |  | /4 | /4 |
| P1 | Pony / B1 Plus+FaceID |  |  |  |  |  |  | /4 | /4 |
| P2 | Pony / B3 Plus+PuLID |  |  |  |  |  |  | /4 | /4 |
| P3 | Pony / B2 Plus+InstantID |  |  |  |  |  |  | /4 | /4 |
| D1 | Animagine / 双人区域分道 |  |  |  |  |  |  | /4 | /4 |
| P-D1 | Pony / 双人区域分道 |  |  |  |  |  |  | /4 | /4 |
| D2 | Animagine / 先构图后锁脸 |  |  |  |  |  |  | /4 | /4 |
| P-D2 | Pony / 先构图后锁脸 |  |  |  |  |  |  | /4 | /4 |

- 单人行只打与那个人有关的维，另一张脸的维记“不适用”，不算进中位数；双人行 6 维全打。串模的图脸维记 0 分。
- 每批另记一张汇总表：每维中位数、过关张数、串模张数、离终线差值（脸离 80 差几分、画风离 90 差几分、差在哪一维）、Muse 一句话诊断。
- 机器数（ArcFace 余弦、CLIP、DINOv2）同批同表记录，**不设阈值、不参与关口判定**；Pony 组和 Animagine 组的机器数只并排记，不互相换算成“脸多少分”。

### 5.3 换主底模的线（用户原定，一分不降，不要擅自降低）

- **Pony 单人脸维中位数和画风维中位数同时比 Animagine 最好那组高 10 分以上**，才记为“Pony 明显更好”——那时也**不要直接换主底模**，先停下来向用户汇报，由用户决定要不要换。
- 只高一维、或高不到 10 分，记为“差不多”，主底模不变。
- 双人也要看：Pony 双人串模张数比 Animagine 多、或两人同张脸同时 ≥70% 的张数比 Animagine 少，即使单人两维都高 10 分以上，也要把双人这笔账一起报给用户，不要只报单人分。
- **换主底模的代价（汇报时必须一起说）：** 男 LoRA 要在 Pony 上重训一遍（1,500–2,000 步，数据集用 Pony 阶段 1 生成的 15–20 张重筛一遍），Animagine 上训好的男 LoRA 作废；提示词方言、CFG、CLIP skip、负向全套换成 Pony 的；已跑过的 Animagine 双人测试结论不自动带到 Pony 上，双人要在 Pony 上重测（本文件 §3.3 就是重测的表）。
- WAI 的线不变：只有 Animagine 单人全不过、且 W1 过了，才升 WAI 为主底模；Pony 只是第二套平行方案，不是“Animagine 不过就自动换 Pony”。

### 5.4 三档关口（两臂同一把尺子，Q4 §5）

| 档 | 条件 |
|---|---|
| 单人档（阶段 1，进双人/阶段 2） | 脸维中位数 ≥70，且 ≥70 的图至少 2/4 张；画风维中位数 ≥85；头发维、服装维中位数各 ≥70；换姿势后脸维中位数不掉到 60 以下 |
| 双人档（§3.3，与 v2 §5.3 逐字对齐） | (a) 4 张里至少 3 张零串模；(b) 每人脸维至少 2/4 张 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风维中位数 ≥85%；(d) 换一个并排姿势后，串模率不升到 2/4 以上；(e) 换女关口：换女后男脸维仍 ≥70% 且零串模 |
| 终图档（交付前，只对最终交付的那一张逐张算） | 该张脸维 ≥80（双人：两人脸维各 ≥80）；头发维、服装维各 ≥70；画风维 ≥90；该张零串模、零多余人、零明显崩坏；用户在手机上看了这张，说“要” |

- 不过怎么办：先看差值栏，差在哪一维就修哪一维，不要整条路线推倒重来。修完重测一轮，同提示词、同 seed、同打分表；新分数和上一轮并排记，不许覆盖旧分数。同一关口最多重测两轮；两轮还不过，停下来向用户汇报。
- 第三人模糊兜底（Q4 §5.5，两臂共用）：第三人只在边角背景、不占主画面、不和主角重叠、男女主角都对时，才局部模糊/重绘修掉；否则重抽，不要硬模糊。模糊后重新打串模和画风，交付时原图和修后图一起给用户看。

---

## 6. 给用户的对比（一句话版）

| 路线 | 优点 | 缺点 | 耗时（云端第一天，相对） | 能达到什么效果 |
|---|---|---|---|---|
| Animagine 主方案（v2） | 离图 1 干净厚涂最近；1216×832 是原生尺寸；测试设计本来就是按它写的 | 可能不够厚涂；多人物是已知短板；LoRA 库小 | 最短，先跑 | 单人脸 ≥70、画风 ≥85 就能留任主底模 |
| Pony 平行方案（本文件） | LoRA 生态最大；构图服从性好；同档显存，多跑几组图就能比出高下 | 画风离图 1 最远；FaceID 在 Pony 上可能很差；提示词方言全套要换；换主底模要重训男 LoRA | 比只跑 Animagine 多约一倍的单人组数（P1/P2/P3）+ 双人组数（P-D1/P-D2/P-D3），精确时间云端实测后填 | 证明 Animagine 是不是真的不行；两维同时高 10 分以上才汇报换不换 |

---

## 7. 下载清单增量（比 v2 多下多少，写进 MUST 增量里）

v2 的下载总账（§8）：云端 MUST-A 约 13–15 GB（B1）+ MUST-B 约 5.2 GB（B2/B3），合计约 18–20 GB；LATER 确定项 2.8 GB（本地秋叶包）；DEFERRED 约 63.7 GB 不下。

**本平行方案的增量只有一项：**

| # | 文件 | 大小 | 来源 | 原来在哪 | 现在改成 |
|---|---|---|---|---|---|
| P-M1 | `ponyDiffusionV6XL.safetensors`（以实际文件名为准） | **约 6.9 GB（未核实，以实际下载页为准）** | HF / Civitai 257749 | v2 §8.3 LATER 组 L3（“P1/P2 对照要开时才下”） | **升为 MUST-Pony 增量：明天云端和 Animagine 一起下**，放 `models/checkpoints/`，与 Animagine 同目录 |

**增量总账：**

- 云端下载总量：v2 的约 18–20 GB + Pony 约 6.9 GB = **约 25–27 GB**（以实际下载页为准，不要把估算当成实测）。
- 不用另下的东西：VAE（共用 `sdxl_vae.safetensors` 335 MB）、CLIP-ViT-H、IPAdapter-Plus / Plus-Face / FaceID 文件、InstantID 文件、PuLID 文件、InsightFace `antelopev2`、EVA-CLIP、BiRefNet、ControlNet Union、face_yolov8m.pt——**全部是 SDXL 通用文件，Animagine 和 Pony 共用同一套，MUST-A/MUST-B 里已经有了，不要重复下。**
- 不要提前下的东西：任何 Pony 专属 LoRA（见 §1）；WAI v16（仍在 LATER 组，只有 Animagine 单人全不过且 W1 要开时才下）；Flux 对照组（仍在 LATER 组，只有 D4 要开时才下）。
- 200 GB 云盘绰绰有余；Stop/Destroy 的规矩不变（每天只 Stop，绝不 Destroy，直到备份完成）。

---

## 8. 仍未核实（不要当成已定）

1. Pony 文件的准确文件名、准确大小、准确下载仓库页**未核实**——Q5/v2 只写了约数和 Civitai 257749，租卡当天以下载页为准。
2. “FaceID 在 Pony 上很差”是 Civitai 单创作者经验，**未经多方核实**——P1 的实测结果才是证据，不要用它预判 Pony 一定不行。
3. InstantID / PuLID 在 Pony 上的表现**未核实**——aiofm 只说 InstantID 在 Pony/Illustrious 上有时迁移不好，没有 Pony 实测数；P2/P3 就是为测这个而设的。
4. Pony 的风格分支要开到多高才压得住它自己的底色**未核实**——先按 0.5 起步扫，画风维 <85 再往上试一档，不要预设 0.6/0.7。
5. Pony 上每张跑多久、显存峰值**未核实**——和 Animagine 同档是理论推断，精确数云端实测后填表。
6. Pony 男 LoRA 的训练时间/显存**未核实**——只有 Pony 单人 + 双人都通过、且用户决定换主底模时才训，训之前不要承诺时间。
7. `IPAdapterRegional` 在 Pony 工作流里能不能用、会不会和 Pony 的 CLIP skip -2 冲突**未核实**——第 1 步核对时记下，没有就走 P-D2/P-D3。
8. 本文件不涉及 Q1 单图 LoRA 是否可行、Q3 云端 Python/Torch、Q4 验收量化的细节——打分表、锚点、关口与底模无关，换底模时同一张表重打、并排比，不要换尺子。

---

## 9. 来源

- 主方案 v2：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-final-plan-v2.md`（§3.1 底模、§3.5 提示词、§5.1–§5.4 测试分组、§7 验收、§8 下载清单、§12 Gate 1 重审包）
- Q5 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue5-base-model.md`（§1 Pony 正方、§2 攻击 B、§4 方言对照表、§5 换主底模门槛、§6 未核实、§8 来源）
- Q1 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue1-lora-vs-ipadapter.md`（B1/B2/B3、阶段 1 关口、阶段 2 LoRA 设置 rank 16–32、LR 1e-4/5e-5、1,500–2,000 步、A-control）
- Q4 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue4-acceptance-line.md`（§4 打分表、§4.5 R1/R2、§5 三档关口、§5.5 第三人模糊兜底、尺寸锁死 1216×832）
- 深度调研报告：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md` §2.2、§3.3–§3.5
- Pony V6 设置（score 串、CLIP skip 2、CFG 7、25 步、Euler a、1216×832 在标准尺寸表里）：https://civitai.com/articles/13148/note-about-working-with-the-ponyv6-model ；https://www.promptzone.com/tara_suzuki/pony-diffusion-v6-xl-prompt-guide-tags-and-12-examples-2o2f ；https://aiimagegeneratornsfw.com/pony-diffusion-nsfw-guide-2026/
- Pony 训练数据与 LoRA 生态（2.6M 张、动漫/卡通/兽人/小马约 1:1）：https://andrewaltimit.github.io/Documentation/docs/ai-ml/pony-and-finetunes.html
- FaceID 在 Pony 上很差（单创作者经验，未经多方核实）：https://civitai.com/models/434391/comfyui-or-lucifael-or-all-in-one-workflow-or-sdxlpony-or-veteranbeginner-friendly-tutorial-or-lora-or-upscaler-or-facedetailer-or-faceid-or-controlnet
- 脸锁横向对比（SDXL：InstantID 88% / FaceID 79% / PuLID 73%，照片口径，仅作排序）：https://aiofm.info/en/guides/pulid-vs-instantid-vs-faceid
- SDXL LoRA 不跨血统：https://neverbiasu.github.io/posts/reprints/original-character-lora-sdxl-character-training.html
