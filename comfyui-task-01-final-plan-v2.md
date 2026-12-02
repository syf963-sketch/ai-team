# ComfyUI 任务 01 — 新执行方案 v2（Gate 1 KILL 后重启）

- 任务：AI 团队流程表 id 1「ComfyUI 新图：图1画风 + 图2/3人物统一出图」
- 日期：2026-12-02（温哥华 2026-12-01 晚）；本文件定稿 2026-12-02 14:30 CST 之后，用户点头“拼”后由 Muse 协调写成
- 状态：**重启方案，待 Gate 1 重审。未通过、未租卡、未下载、未出图。今天只做文字方案。**
- 旧方案：`comfyui-task-01-final-plan.md`（v1），2026-12-02 13:41 CST 被 Gate 1（豆包 Pro）KILL，**作废，不再执行，不照抄，不覆盖**。本文件只拿它当清单对照。
- 起草说明：**本方案不是某个 AI 一个人拍脑门写的。** 它是 Gate 1 KILL 后留下的 5 个问题逐条过完的团队讨论结果（Q1–Q5 备忘各一份）拼起来的，每条结论都注明来源备忘。Gemini 网页版没有起草本方案，所以由 Gemini 做 Gate 2 终审不算自己审自己（与 v1 时的情形相同）。
- **Gemini 模型铁律（用户 2026-12-02 13:30 CST）：** 凡是 Gemini 网页版（Google AI Pro 订阅池）做的规划 / Gate 2 终审，必须手动选 **Gemini 4 Neon**（带 “New” 标志的最新模型），思考 High，绝不用 Auto、绝不用 Hydrogen。每次开新对话前先确认选择器上是 Neon。
- 用户仍欠的两样东西（本方案不编造，等用户给）：(1) 第一张新图的场景 / 动作 / 表情文字（测试一律先用图 4 宫殿大厅并排站立当占位场景）；(2) 第二张女参考图（真正换女测试用；目前没有，换女测试先用图 2 女的不同姿势当代理，只测流程，不冒充新女角色已定）。

---

## 0. 一句话 + 决策总表

**v2 一句话：主底模 Animagine XL 4.0 Opt，1216×832 横版锁死，先单人测出三条脸锁的真实天花板，再在姿势锁死的并排构图上测双人，不过就停，过了才训男 LoRA，最后 Gemini Neon 终审；全程只在云端 5070 Ti 上跑，本地新电脑到了再搬同一套。**

| 问题 | 已定结论（用户已点头） | 来源备忘 |
|---|---|---|
| Q1 单图 LoRA | 混合 C，两阶段：阶段 1 先 B（IPAdapter-Plus 0.75 + FaceID Plus V2 0.7，同时加测 InstantID 和 PuLID SDXL，先单人后双人）；阶段 2 才用阶段 1 生成的 15–20 张图训角色 LoRA（rank 16–32，权重 0.6–0.8） | issue1 |
| Q2 双人锁定 | 混合 C，三步 D1/D2/D3；男永久锁死、女是可换插槽；D3 改为固定男、内绘女；换女后男脸仍须 ≥70% 且零串模 | issue2 |
| Q3 云端环境 | Vast 官方模板原样用，Python 3.12 不升级，InsightFace 新版 2.1 先测（60 分钟上限），测不通回落 IPAdapter only；显存卸载作兜底，梯子一级一级加 | issue3 |
| Q4 验收线 | 三线三档（见 §7）；交付尺寸锁死 1216×832；R1 直出和 R2 同尺寸精修两个都测；第三人只在边角背景时局部模糊 | issue4 |
| Q5 底模 | 主底模 Animagine XL 4.0 Opt，Pony 只作一轮对照，WAI-Illustrious v16 备用；主底模定后不变，只换 LoRA/插件，一次只换一个变量 | issue5 |
| 限制核查 | 提示词里“18+”只写一行一次，不堆同义词；底模/LoRA/插件/本地 ComfyUI/Vast 在成年穿衣图上无硬拦，红线是未成年、非自愿真人、明确色情 | restrictions-adult |

**与 v1 相比，v2 改掉的三件大事（不要再按 v1 跑）：**
1. **LoRA 不封禁了**——v1 说“绝不训角色 LoRA”，v2 是“先测、再训”，阶段 2 训男 LoRA 是正式路线。
2. **双人不赌随机站位了**——v1 是静态遮罩 + 随机站位，v2 是姿势先锁死（图 4 并排站立），再上遮罩；锁不住脸就改走“先构图、后锁脸”。
3. **不追秋叶版本号、不做 2 倍放大了**——v1 是“抄节点清单 + 1216×832 放大到 2432×1664”，v2 是“Vast 模板 Python 3.12 原样跑、功能对齐”，交付就是原生 1216×832，放大那一步整个去掉。

---

## 1. Gate 1 的三个反对意见，逐条回应

Gate 1 报告见 `comfyui-task-01-gate1-review.md`。三个反对意见是 KILL 的理由，v2 必须逐条回应，不能绕过去。

| # | Gate 1 反对意见（原意） | v2 的新解法 | 哪天验证、谁验证 |
|---|---|---|---|
| 反对 1 | 封禁单图 LoRA 是错误认知；IPAdapter+FaceID 从原理上达不到脸 80% | **不封禁，改成混合 C 两阶段。** 阶段 1 先用 B 路线（Plus + FaceID，同时加测 InstantID、PuLID SDXL）测出真实天花板；阶段 2 才用阶段 1 生成的 15–20 张图训角色 LoRA（见 §6）。另加一次 A-control 对照实验：单图直训一次，只为实证它到底行不行，不作主路线。**注意：** 审稿人说的“IPAdapter+FaceID 天花板仅 60%–70%”没有来源，v2 不引用它当事实；同样，v2 也不承诺 B 一定能到 80%——天花板是多少，由实测回答。 | 云端第一天，Muse 看图打分（§5 阶段 1）；A-control 同一天跑一次。阶段 1 单人不过，就不进阶段 2 |
| 反对 2 | 静态左右遮罩匹配不了文生图随机站位，必然 ID 串模 | **姿势先锁死，遮罩才上场。** D1 只在姿势定死为图 4 并排站立（女左、男右、身体不重叠）的前提下用 IPAdapterRegional + 左右遮罩；随机站位一律不测。D1 不过 → D2 先构图、后锁脸：先出双人构图冻结，再按生成图上两个人脸的实际位置画蒙版、逐人重绘锁脸。D2 不过 → D3 固定男单人图原像素、只内绘女。串模按张计数，脸换边的图脸维记 0 分。 | 云端第一天（单人通过之后），Muse 看图数串模。D1+D2+D3 都不过 → 停下来汇报，不进阶段 2 |
| 反对 3 | 秋叶 v3.2 Python 3.13.11 与云端 Vast 模板版本对不上，只抄节点清单跑不通 | **对齐标准改成功能对齐，不追版本号。** Vast 官方模板原样用（Python 3.12，典型 tag `vastai/comfy:v0.27.0-cuda-13.2-py312`，Torch 2.10.0+cu130——租卡当天以实际 tag 为准，不要把典型 tag 当成明天的 tag）。InsightFace 先测新版 2.1，60 分钟上限，测不通就走 IPAdapter-Plus 退路。**只有某节点明确要求 Python 3.13 / Torch 2.13 时**，才另建 Python 3.13 venv，不动模板自带的 3.12；绝不在第一天就地升级模板 Python、绝不在第一天自建 Docker 镜像。**纠正审稿人的一处说法：** “Vast 模板默认 Python 3.10/3.11”没有来源，实查是 3.12，版本差是一个小版本，不是两三个。 | 云端第一天租卡后先做环境验证（§4 第 0–2 步），冒烟图出不来就停下来修环境，不进扫表 |

**Gate 1 其他关键主张，v2 顺带回答：**
- claim 5（1216×832 + 2 倍放大 vs 1536×1024 直出）：**随尺寸锁死一起作废。** 用户 2026-12-02 14:13 CST 锁死交付尺寸 1216×832，不要 1024×1024、不要 2048、不要 1536×1024。放大那一步去掉，1536 也不测。R1 直出 / R2 同尺寸精修两个都测（见 §3.4）。
- claim 10（验收线无量化规则、不可执行）：**由 Q4 回答，见 §7。** 打分主体（Muse 目测 6 维）、维度、取中位数、盲比、三档线全部写死；机器分数只记录、永不作关口；用户一票否决。
- claim 3（IPAdapter 残留原画风、FaceID 不管风格）与 claim 7（只抄节点清单跑不全链路）：**承认前半句，靠实测回答后半句。** 风格分支与人物分支分开扫权重（风格 0.4/0.5/0.6 × 人物 0.65/0.75/0.85），节点清单云端第一天逐项核对，缺的装、版本记下来，不现猜。

---

## 2. 锁死项（全方案最高优先级，不要再问用户）

| 锁死项 | 内容 |
|---|---|
| 图 1 | 风格基准，定死。厚涂动漫、中式奇幻、暖光宫殿、青金、细节密。新图必须和图 1 同一系列。 |
| 图 2 女 | 人物素材，**可换插槽**。当前女 = 图 2（白发、琵琶、蓝白裙）。换女时只换女参考图 / 女提示词 / 女 LoRA 文件，不动男分支、不动底模、不动风格分支。女角色绝不烤进永久 LoRA / 固定工作流。 |
| 图 3 男 | 人物素材，**永久锁死，99% 几乎不变**。男分支在一张工作流里只用一套固定身份条件；阶段 2 只训男 LoRA，训一次、长期复用。 |
| 图 4 | 结果对标，**只对标，绝不放进任何参考图节点**。测试姿势用它的构图（宫殿大厅并排站立，女左、男右）。 |
| 交付尺寸 | **只用一个规格：1216×832 横版。** 不要 1024×1024，不要 2048 或更高，不要 1536×1024。锁死的是交付尺寸，不是原生尺寸——原生就是 1216×832，放大那一步不做。 |
| 硬件 | RTX 5070 Ti 16G，内存 64G（本地新电脑同型号）。云端租同型号卡跑通，再搬回本地。 |
| 提示词底线 | **“18+”只写一行一次**，不加娃娃脸、少女等同义描述。红线：未成年相关、非自愿真人肖像、明确色情内容——本任务三条都不沾。 |
| 底模铁律 | 主底模选定后就不变，变化只在换 LoRA 或换插件上，一次只换一个变量。 |
| 租卡顺序 | 文字先锁死 → 再租 GPU → 再下载。**今天只做文字，不下载、不租卡、不执行。** |

**Q1 备忘里一处已被作废的写法（不要再按它跑）：** Q1 §6 写“单人 1024×1024 安全默认、双人再用 1216×832”。那是写在尺寸锁死（14:13 CST）之前的，**已被锁死作废**。v2 全程 1216×832，包括单人测试。

---

## 3. 工作流（主路线）

### 3.1 底模

- **主底模：Animagine XL 4.0 Opt**（`animagine-xl-4.0-opt.safetensors`，6.94 GB，已核实，HF `cagliostrolab/animagine-xl-4.0`）。1216×832 是它官方推荐分辨率表里的原生尺寸；Euler a，25–28 步（28 起步），CFG 5；质量词放最后。
- **对照（只作一轮，不当主底模）：Pony Diffusion V6 XL**（约 6.9 GB）。同场景、同 seed、同 IPAdapter 权重起步，但提示词必须翻成 Pony 方言：`score_9, score_8_up, score_7_up, score_6_up, score_5_up, score_4_up` 放最前 + `source_anime` + `rating_safe`，CLIP skip 2（`CLIP Set Last Layer` 设 -2），CFG 7，25 步，Euler a。负向只加 score 串，不搬 Animagine 的长负向。注意：FaceID 在 Pony 上可能很差（单创作者经验，未经多方核实），Pony 对照先测 B1（Plus）和 B3（PuLID），InstantID 首轮不测。
- **备用（只有一个升格条件）：WAI-Illustrious v16**（`waiIllustriousSDXL_v160.safetensors`，约 6–7 GB，未核实）。Euler a，20 步，CFG 5–7（6 起步），VAE 已内置不用外挂，提示词用 Illustrious 方言（`masterpiece, best quality` 体系，不用 Pony score 串）。**下载走 HF 镜像**（`onelevelstudio/WAI`），不要走 Civitai.com——WAI v16 带 NSFW 标记，Civitai.com 下不到（见限制备忘 §2.4）。升格条件只有一个：Animagine 单人全不过、且 W1 单人过了；两个条件都要，否则不换。
- **换主底模的门槛（写死）：** Pony 对照单人脸维和画风维中位数同时比 Animagine 最好那组高 10 分以上，才记为“Pony 明显更好”——那时也**不要直接换**，先停下来向用户汇报，由用户决定（换的代价是男 LoRA 重训）。只高一维、或高不到 10 分，记为“差不多”，主底模不变。

### 3.2 预处理（生成之前，先把图处理干净）

0. 图 2、图 3 用 **BiRefNet_toonout** 抠图（background Alpha，sensitivity 1，refine_foreground true），存 **PNG 带透明，绝不用 JPG**。产出 `A_face.png`、`A_full.png`、`B_face.png`、`B_full.png`（A = 图 2 女，B = 图 3 男）。脸图紧裁正方形，脸居中；全身图放透明/中性底上。图 1 另存 `style_ref.png`（整幅，不要裁成脸）。**图 4 不放进任何参考图节点。**
0. 棋盘格残留在发丝/薄纱/琵琶上时：用蒙版把人物合成到纯色中性灰底上再进 IPAdapter，不要靠加权重盖过去；FaceID / PuLID 只用紧裁脸图。
0. 模板：秋叶包内 Workflow → Browse Templates → **文生图**，另存为 `char_style_unify_sdxl_v2.json`（v2 用新文件名，不要覆盖 v1 的 `char_style_unify_sdxl.json`）。图生图模板只用于低去噪精修（R2/D2）。

### 3.3 生成链路（一次只开一个变量，按顺序加分支）

| 步骤 | 内容 | 参数（锁定） |
|---|---|---|
| 加载器 | Checkpoint Animagine；CLIP Vision ViT-H；IPAdapter Unified Loader（plus）每分支一个；FaceID 用 Unified Loader FaceID（FACEID_PLUS_V2）；InsightFace 只在用 FaceID / InstantID / PuLID 时加载 | 文件名必须与 §8 完全一致，否则 Unified Loader 认不到 |
| 底图 | 先单人后双人：A 单人 → B 单人 → A+B 双人 → 加风格分支 → 加 FaceID | 每步只验证一步，不要一次全开 |
| 采样 | Euler a，25–28 步，CFG 5，底图 **1216×832**，batch 1，seed 先随机筛、定稿后固定 | 不要直接 1536×1024 出图；不要 1024×1024 |
| 人物分支 | IPAdapter-Plus，图 2/图 3 抠图 | **0.75 起步，扫 0.65 / 0.75 / 0.85**；linear，start 0.0，end 0.8 |
| 风格分支 | IPAdapter-Plus，图 1 整幅，单独分支 | **0.5 起步，扫 0.4 / 0.5 / 0.6**；weight_type style transfer，start 0.2，end 1.0 |
| FaceID 加强 | FaceID Plus V2，每人一条 | **0.7**，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；**只在 InsightFace 认出动漫脸时用，认不出就只用 IPAdapter-Plus，不算失败** |
| 双人 | 见 §5 D1/D2/D3 | 姿势先锁死，再上遮罩；随机站位不测 |
| 叠加规则 | 一条脸分支 + 一条风格分支是经实测的组合，合计权重控制在约 1.3 以内；双人不得无遮罩堆四条满权重分支 | 风格压过人物时先把风格降到 0.4，再改词 |
| ControlNet（可选） | OpenPose 0.6–0.8 或 Union Canny / Depth 0.7，end 0.5–0.7 | 只在需要锁姿势时用；姿势图来自姿势草图或生成草稿的 DWPose，**不得从图 2/图 3 生成**；没有姿势参考就跳过 |
| FaceDetailer | 底图 FaceDetailer 一遍 | 去噪 **0.35–0.5，先 0.4**；guide_size 768，bbox_threshold 0.5，feather ≥5，force_inpaint false |
| 修脸 | 脸换错只做蒙版局部重绘（该人物 FaceID / IPAdapter 分支，去噪 0.4–0.5），不整图重抽 | **ReActor 不在主链路**，只作最后手段；且 ReActor 自带 NSFW 检测器，主链路不用它，就不触发检测器问题 |
| 输出 | Save Image（PNG，工作流嵌在元数据里）；每张保留图记日志：底模、seed、IPAdapter 权重、去噪、FaceDetailer 参数 | 工作流 JSON 与参考图 PNG 随包一起备份 |

### 3.4 R1 / R2（交付路线，两个都测，不二选一）

| 方案 | 怎么做 | 定位 |
|---|---|---|
| **R1 直出** | 1216×832 原生出图，FaceDetailer 一遍，**不放大、不分块重绘**，直接交付 1216×832 | 最快、最稳、最省显存；单人测试和批量测试的默认 |
| **R2 同尺寸精修** | 1216×832 原生出图后，**在同尺寸上**做一遍低去噪重绘 / FaceDetailer 精修（去噪 0.2–0.35，只修脸和糊掉的细节），**不放大、不缩回**，交付仍是 1216×832 | 比 R1 慢一遍，脸和细节再补一层；去噪一高就改脸，只能当终图精修用 |

- R1/R2 只在主底模上测，不乘底模数；R2 的分要分底模记。R1 是批量测试的默认，R2 只对最好 1–2 张做终图精修。
- **放大模型（4x-UltraSharp / NMKD）不在 v2 的 MUST 清单里。** 2 倍放大到 2432×1664 是 v1 的做法，已随尺寸锁死去掉；放大模型只在用户以后解除尺寸锁时才重新考虑。

### 3.5 提示词结构（锁定，18+ 只写一次）

正向（Animagine 方言，质量词放最后；场景先用图 4 宫殿大厅占位，等用户给第一张新场景再换）：

```
adult woman with long white silver hair in a bun, red eyes, holding a pipa Chinese lute, dark blue dress with sheer white sleeves and gold jewellery, standing on the left, gentle expression
adult man with long black hair with white streaks, stern expression, white robe with black shoulder armour and gold tassels, black belt, standing on the right, calm confident pose
the two adults together in a bright palace hall, facing each other, natural poses, consistent faces, hair and costumes, warm lighting on skin and fabric, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, 18+
masterpiece, best quality, absurdres
```

负向：

```
lowres, bad anatomy, bad hands, text, error, missing fingers, extra digits, fewer digits, cropped, worst quality, low quality, low score, bad score, average score, signature, watermark, username, blurry, deformed face, swapped face, duplicate person, checker background, black background, glitch, artefacts, plastic skin, 3d render, photorealistic
```

注意：**「18+」只出现一次**，不加娃娃脸、少女等同义描述；不加 `1girl` / `1boy` 这类计数标签（用 plain English 的 adult woman / adult man，零歧义，见限制备忘 §4）；服装词被忽略时只加权该词，如 `(dark blue dress with sheer white sleeves:1.2)`，不整体加权；左右顺序须与 IPAdapterRegional 遮罩 / PuLID 左右加载顺序一致。Pony 对照用 §3.1 的 Pony 方言重写同一场景，翻译完先逐项对表（场景、人物、动作、服装配饰、画风词、`18+` 只一次），翻丢了先修翻译，不要出图。

---

## 4. 云端环境（Q3，租卡后按顺序，不许跳步）

- 平台：**Vast.ai**，卡 **RTX 5070 Ti**，**on-demand（不要 spot）**，可靠性 ≥98%，磁盘 **200GB**，模板官方 **ComfyUI 模板 `vastai/comfy`**（CUDA 13.2，ComfyUI-Manager 预装，工作区 `/workspace`，模型放 `/workspace/ComfyUI/models/`），端口 **8188**。
- 注册/充值要用户本人在场（邮箱验证 + 付款），Muse 不能替他租。首次充值建议 $20–30（或 $10 + 自动续费），价格以租卡当天列表为准（v1 实查约 $0.20–0.24/小时，24 小时连续跑约 $5.76/天——仅作参考，不要当成明天的价）。
- **Stop 与 Destroy 的区别，记死：Stop = 暂停 GPU 计费，数据保留，存储仍计费；Destroy = 删掉一切。每天只 Stop，绝不 Destroy，直到备份完成。**

**第 0 步（租卡后立刻做，记下实际值，不要凭记忆填）：**

```bash
nvidia-smi
/venv/main/bin/python --version
/venv/main/bin/python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"
free -h   # 系统内存多大，卸载兜底要用到
# ComfyUI 版本：在界面 / 启动日志里看；模板 tag 以 Vast 控制台版本下拉为准
```

通过标准：`nvidia-smi` 能看到 5070 Ti、显存 16G；Python 是 3.12（以实测为准）；Torch 能 import、CUDA 可用；ComfyUI 能打开 8188 页面。任何一步不通过，先截图/抄日志，不要现猜。

**第 1 步（约 1–2 小时，主路线冒烟）：** 进 ComfyUI-Manager，核对节点清单（`ComfyUI_IPAdapter_plus`、`ComfyUI-Impact-Pack` + `Impact-Subpack`、`comfyui_controlnet_aux`、BiRefNet、Ultimate SD Upscale——v2 里 Ultimate SD Upscale 只作节点核对，不跑放大；缺的装上，重启）；按 §8 MUST-A 组下载模型；跑一张纯文生图冒烟（Animagine、Euler a、25 步、CFG 5、1216×832、batch 1，不带任何 IPAdapter / FaceID / ControlNet）；加 IPAdapter-Plus 风格分支（图 1，0.5）+ 人物分支（图 2 抠图，0.75），再出一张（只证明 Plus 链路通，不打分）；记环境快照（`pip freeze`、节点清单、工作流 JSON 存进 `/workspace`）。

**第 1 步通过关口（全部都要）：** ComfyUI 能打开；冒烟图能出；Plus 分支能加载；快照已存。达不到就停下来修环境，不要进 §5 的扫表。

**第 2 步（约 30 分钟，InsightFace 只测不死磕，上限 60 分钟）：** `pip install -U insightface` 装新版 2.1，`onnxruntime` 换成 `onnxruntime-gpu`（不要两个一起装）；加载 `FaceAnalysis`（`buffalo_l` / `antelopev2`），用图 2 / 图 3 紧裁脸图各测一次；再在 ComfyUI 里加载 FaceID Plus V2 节点，跑一张带 FaceID 的单人图。
- 全过 = FaceID 可用，§5 按 B1+B2+B3 全测。
- 任何一步不过 = 记下状态（失败 / 认不出 / 节点不认 2.1），走退路：只用 IPAdapter-Plus（B1），FaceID / InstantID / PuLID 当天不跑。**注意：InstantID 和 PuLID 同样要 InsightFace 的 `antelopev2`，FaceID 装不上时它们也不能当成退路**——只有 Plus Face（不用 InsightFace）和阶段 2 LoRA 才是真正的替代。退路不是失败。

**第 3 步（只有第 1–2 步证明“某节点明确要求 3.13 / 2.13”时才开，不许提前开）：** 用 `uv` / `venv` 另建 `py313` 环境（不动模板自带的 3.12），装 Torch 2.13.0+cu130，clone ComfyUI v0.30.2 指定 tag（先 `git tag | grep 0.30` 核对），重装节点，重跑冒烟。达不到就回退到 3.12 环境，不要在两个环境之间来回跳。跑通且以后还要反复租同一套环境时，才存成 Vast My Templates + `PROVISIONING_SCRIPT`。

**显存卸载兜底（只在报 OOM 时才开，不是主路线）：** 默认的 Dynamic VRAM + 异步权重卸载已开，什么都不用加。OOM 的信号是 `CUDA out of memory`，不是“感觉有点慢”。报 OOM 时按梯子一级一级加，每级只测一张 1216×832 冒烟图，记下耗时和显存峰值，**过一级就停，不要一次全加上**：
0 级（默认）→ 1 级（工作流内，不重启：`VAEDecode` 换 `VAEDecodeTiled`、分段跑、不要把底模 + ControlNet + 两个 IPAdapter + 放大器全塞一张工作流）→ 2 级（重启，加一个参数：`--reserve-vram 1` 或 `--disable-smart-memory` 或 `--cache-none`，先试一个）→ 3 级（重启，`--novram`，最慢、只用来跑通）→ 4 级（只证明逻辑：`--cpu-vae` 或 `--cpu`）→ 3 级还报 OOM 就停下来汇报。
**不要用的参数：** `--cpu-offload`（现行官方参数表里没有，照抄会启动报错）；`--lowvram` + `--novram` 一起加（VRAM 模式五选一，互斥）；`--lowvram` 在动态显存开着时基本无效，不要把它当主开关。
**时间/显存数字：** 各级到底省多少显存、慢多少，**没有实测数字，云端实测后填表**，不要编百分比。

---

## 5. 明天云端第一天执行顺序（测试分组，一天内按顺序，不许跳步）

**对照铁律（全部测试共用）：** 同提示词、同 seed、同底模、同分辨率 1216×832，各组各出 4 张，放在一起盲比，不要分开几天比。打分表、锚点、关口一律用 §7 的（Muse 目测 6 维，取中位数，盲比；机器数只记录）。
**校准（开测之前先做，不计入任何路线）：** 图 2 自己对自己 = 100；图 3 自己对自己 = 100；图 4 按同一张表打一遍，记下它的 6 维分（它是“别人家模型能做到什么程度”的参照，不是及格线）。尺度漂了先停下来重对锚点，不要带着漂了的尺子打路线。

### 5.1 阶段 1：单人（先 A 女、后 B 男，每人先跑完再换人）

| 组 | 路线 | 具体设置 | 张数 |
|---|---|---|---|
| B1（原方案升级） | IPAdapter-Plus + FaceID | Plus 0.75（扫 0.65/0.75/0.85），linear，start 0.0，end 0.8；FaceID Plus V2 0.7，linear，start 0.0，end 1.0（脸僵则 end 降到 0.8）；风格分支图 1 单独 0.5，style transfer，start 0.2，end 1.0；合计权重约 1.3 以内 | 每人 4 张 |
| B2（加测，最紧脸锁） | IPAdapter-Plus + InstantID | Plus 同 B1；InstantID adapter 0.8，ControlNet 0.5；只用于特写/正脸，姿势锁死是已知代价，换姿势时降权或不用 | 每人 4 张 |
| B3（加测，风格最干净） | IPAdapter-Plus + PuLID SDXL | Plus 同 B1；PuLID v1.1，method fidelity，weight 0.8，start 0.0，end 1.0；优点是明确训成“只传身份、不拖风格” | 每人 4 张 |
| A-control（对照，只跑一次） | 单图直训 LoRA | 图 2/图 3 各 1 张原图，先 BiRefNet 去背景、升到 2K，再裁 7–9 张（全身、3/4、上半身、下半身、脸、刘海特写、头出画 1 张），标注同 §6，重复 5，epoch 10，rank 16，步数约 350–450 步（故意欠训）；生成权重 0.6 和 0.8 各测 4 张，同提示词、同 seed 与 B1 对照。**预期是过拟合，如果意外地好，那才是推翻本方案的证据——以实测为准，不以预期为准。** 时间未核实，不要当成承诺 | 每人 4 张 × 2 个权重 |

**阶段 1 通过关口（进双人/阶段 2 的条件，二者都要）：** 单人 4 张里至少 2 张脸目测 ≥70%、画风 ≥85%，且换一个姿势/表情提示词后脸不崩（不是只会摆原图那一个姿势）。达不到，就停在阶段 1 修权重/换脸锁，不要进双人、不要进阶段 2。修完重测一轮，最多重测两轮；两轮还不过，停下来向用户汇报，不要烧第三轮。

### 5.2 底模对照（单人出结果后，同一天接着跑；双人只在锁死的主底模上测）

| 组 | 底模 | 路线 | 张数 |
|---|---|---|---|
| P1（对照） | Pony | B1 Plus + FaceID，Pony 方言 + CLIP skip -2 + CFG 7（见 §3.1）；先出一张 Pony 空跑图（不带 IPAdapter），确认“Pony 自己能出干净动漫宫殿”再进 IPAdapter 对照；空跑图都不像动漫，先修翻译，不要怪底模 | 单人各 4 张 |
| P2（对照，只在 P1 脸维 ≥60 时才跑） | Pony | B3 Plus + PuLID；不测 InstantID 首轮 | 单人各 4 张 |
| W1（第二对照，只有 Animagine 单人画风中位数 <85 或脸 <70 时才开） | WAI v16 | B1 Plus + FaceID，Illustrious 方言，20 步，CFG 6 | 单人各 4 张 |

**主底模锁定：** Animagine 留任的条件是 §7 单人档（脸 ≥70、画风 ≥85）至少有一组达到；Pony 同时高 10 分以上才汇报换不换（§3.1）；WAI 升格的条件是 Animagine 全不过且 W1 过了。锁死后进 5.3 双人，**以后换 LoRA/插件时底模不动**。

### 5.3 阶段 1 后半：双人（前提：单人已通过；姿势先锁死，不随机）

**测试姿势（先锁死）：** 图 4 宫殿大厅并排站立，女左、男右，身体不重叠。用户第一张新图的场景/动作/表情还没给，在用户给之前，测试一律用这个姿势。

| 组 | 路线 | 具体设置 | 张数 |
|---|---|---|---|
| D1（主路线） | IPAdapterRegional + 左右遮罩，姿势锁死 | Plus 各 0.6–0.7，FaceID 各 0.6–0.7（只在认出脸时用）；风格分支图 1 单独 0.5；基底提示词只写共享场景，每区提示词只写那个人，两区中间小重叠；左右顺序 = 提示词顺序 = 遮罩顺序。**男分支锁死**：男参考图、男提示词、男权重固定，换女时原样不动；**女分支是插槽**：当前女 = 图 2，换女只换女参考图 + 女提示词，权重按新女重测。`IPAdapterRegional` 在云端 Manager 里有没有、是哪个版本，第 1 步核对时一并记下，没有就走 D2/D3，不要现装现猜 | 4 张 |
| D1-S（换女测试，D1 通过后同一天跑） | 同 D1，只换女 | 男分支、底模、风格分支、seed、姿势全部不动，只换女参考图 + 女提示词，出 4 张。**目前没有第二张女图**：先用图 2 女的不同姿势/服装当代理，测“换人流程通不通”，不把代理结果当成“新女角色已锁定”。真正换女时，用户需另给一张新女参考图，再按同一流程重测 4 张 | 4 张 |
| D2（D1 不过、或脸换边时，同一天接着跑） | 先构图、后锁脸 | 第 1 遍：只用区域提示词（不带脸 ID）出双人构图，挑构图最对的一张冻结；第 2 遍：按实际脸位置画脸部蒙版（FaceDetailer bbox 或 SAM，缩到脸核心），逐人蒙版重绘：**男脸只用男的 FaceID/InstantID（后期只用男 LoRA），女脸只用当前女的 FaceID/InstantID**，去噪 0.4–0.5，另一人全程被蒙版挡住；最后 FaceDetailer 一遍。换女时只重做女脸那一遍，男脸那一遍不动 | 4 张 |
| D2-S（换女测试，D2 通过后同一天跑） | 同 D2，只换女 | 构图和男脸重绘结果不动，只换女参考图，重做女脸蒙版重绘，出 4 张。代理规则同 D1-S | 4 张 |
| D3（备用，仅并排不重叠） | 单人定格、再补画另一人 | **定格男、补画女**：用阶段 1 最好的**男**单人图原像素放右半幅，左半幅空地只用当前女的分支 `SetLatentNoiseMask` 重绘（去噪 1.0，右半幅在蒙版外）；负向加 `2girls, multiple girls, crowd, duplicate`，左半幅只留一个身体的宽度，防女翻倍。换女时男那半幅原封不动，只重画左半幅 | 4 张 |
| D4（对照，只跑一次） | PuLID Flux II 双分支 | 先测显存：Flux FP8 + 两个 Apply PuLID Flux，OOM 就停；能跑再出 4 张：左 = 提示词第一个人，右 = 第二个人，各 0.6–0.8，FluxGuidance 2.5–3.5，Euler 20 步，CFG 1.0，1024 级。显存说法冲突（12G vs 18G vs 24–40GB），按“可能 OOM”处理 | 4 张 |
| D5（探索，有时间才测） | Unblend 自动分人 | 只测 4 张：`[CHAR1]` 女、`[CHAR2]` 男各 35–45 token、等长；不把结果当成参考图脸的证据，只看它“文字身份分不分得开” | 4 张 |

**双人通过关口（进下一阶段的条件，全部都要）：** (a) 4 张里至少 3 张**零串模**（脸没换边、头发没串色、配饰没跑错脸、无多余人）；(b) 每人脸在至少 2/4 张里 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风 ≥85%（双人这关先按 85%，不是终验收的 90%）；(d) 换一个并排姿势后，串模率不升到 2/4 以上；**(e) 换女关口：D1-S / D2-S 换女测试后，男角色脸仍 ≥70% 且零串模，否则不算过。**
**达不到怎么办：** D1 不过 → 同一天跑 D2；D2 不过 → 跑 D3（仅并排）；D1+D2+D3 都不过 → 停下来，向用户汇报，**不要进阶段 2 的 LoRA 训练**（LoRA 只会把双人串模的错误固化下来），也不要开 D4 当主路线。D4 显存 OOM 或画风不像图 1，就记为“Flux 对照失败”，不追加下载、不换底模。换女测试不过（男脸掉或串模）→ 停下来汇报，不要进男 LoRA 训练，也不要把女角色临时烤进男分支里凑合。

### 5.4 R1 / R2 实测（主底模上，不乘底模数）

同提示词、同 seed，各 4 张；R1 直接交付，R2 低去噪 0.2–0.35 精修一遍。记每张的采样时间、精修时间、全流程时间、显存峰值、6 维分（尤其画风维）。**时间精确数云端实测后填表，现在不编。** R1 是批量测试的默认，R2 只对最好 1–2 张做终图精修。

---

## 6. 阶段 2：角色 LoRA（只有单人 + 双人都通过才开）

**数据集（bootstrap，每人）：** 来源是阶段 1 最好的那条路线（B1/B2/B3 里胜出的那条），同底模、同风格分支，换 20–30 个不同的提示词（姿势、表情、角度、光线、背景各不相同，服装先保持图 2/图 3 原服装不变，换服装是下一步），每人生成 20–30 张，人工挑出 **15–20 张**：脸最像、服装没变色、没有棋盘格残留、没有多余手指/多余人物。**不要把 20 张全都要，宁缺毋滥。** 清理：每张都 BiRefNet 抠图或至少确认背景干净；分辨率 1024 长边；PNG。
**标注（写错就白训）：** 每张第一词放唯一触发词（例如 `qiujin_female_A` / `qiujin_male_B`，用不与底模冲突的生造词，不要用 `woman`/`man` 这种通用词）；**不写**发色、眼色、发长、刘海、脸型、肤色（这些让模型学进触发词）；**要写**服装、姿势、表情、背景、光线、角度、画风。同样适用限制备忘 §4 的避开清单：不注年龄、外貌幼态类描述。
**训练设置（Kohya sd-scripts / kohya_ss，SDXL，在主底模上训）：** rank（network_dim）16–32，alpha 与 rank 相同（16/16 起步，复杂服装再试 32/32）；学习率 UNet 1e-4，文本编码器 5e-5；batch 1，梯度累积 4，AdamW 8bit，fp16，min_snr_gamma 5，prior_loss_weight 1.0（可选）；步数目标 1,500–2,000 步（例如 20 张 × 重复 10 × epoch 10 / batch 1 = 2,000 步；不要靠把重复拉到 30 去凑步数）；正则/类图每人另备 20–30 张通用动漫女人/男人图（不要像图 2/图 3、不要穿同款服装），重复 1，用普通类提示词（不带触发词），防语言漂移——**正则图防的是“触发词吸走大类”，不是“教新角度”，不要夸大它的作用。** 每 500 步存一个 checkpoint，逐个同提示词测，选脸最像、且换姿势/换服装后不崩的那个 epoch；过拟合信号（不管提示词怎么变都是同一姿势/表情、训练背景跑出来、不听服装提示）出现就停、往回退一个 checkpoint。
**男 / 女分开处理（写死）：** **只训男角色 LoRA，是长期资产**，训一次、长期复用；女角色如训 LoRA，**只按场景训、按场景换，不进永久资产**，换女时只换 LoRA 文件，男 LoRA、底模、工作流结构不动。
**阶段 2 使用方法：** LoRA 权重 0.6 起步，扫 0.6/0.7/0.8，不要一次上 1.0；与阶段 1 最好的 B 路线叠加时，LoRA 0.6 + Plus 0.5 起步，合计不要一次拉满；脸锁（FaceID/InstantID）仍可保留，但权重先降一档，防止三重叠加把脸锁死。
**训练时间/显存：未核实。** Kohya SDXL 在 5070 Ti 16G 上训 rank 32 是否 OOM、要不要梯度检查点，云端实测为准；不要把“30–90 分钟/人”当成承诺。

---

## 7. 验收线（三线三档，怎么量才算证明）

### 7.1 三线

- **主线（唯一能决定过不过的）：Muse 目测，分 6 维打分，每维 0–100，取中位数（不是平均值），盲比，同批同场。** Muse 是团队里唯一能同时看到参考图和生成图像素的人。API 文本审稿人（豆包 Pro、Gemini Neon、Grok）看不见像素，**不许他们给像素打分**；他们只审打分表本身合不合理、打分记录有没有自相矛盾、关口算得对不对。
- **辅线（只记录、只预警、永不作关口）：机器分数。** ArcFace 余弦、CLIP 图图相似度、DINOv2 结构相似度，每批都算、都记进日志，但**没有任何一个机器数能让一张图通过或不通过**。机器数的作用只有两个：(a) 两条路线分数接近、Muse 肉眼分不出时，作并列参考；(b) Muse 分和机器数严重背离时亮红灯、重看那张图，而不是直接改分。**禁止把 ArcFace 余弦 0.75 翻译成“脸 75 分”**——ArcFace 是写实脸训的，在动漫/妆容图上的平均准确率实测只有 66.1%（AIFR 论文），CLIP 与人类判断的相关性只有 0.20、DINOv2 只有 0.34（CHARIS 论文），且 CLIP 对换脸基本不敏感。
- **终线（用户，一票否决 + 最终点头）：** 用户在手机上看 Muse 挑出的每轮最好 2–3 张，只回答“像不像、好不好看、要不要”。用户说“不像”就是不通过，不管 Muse 给了多少分；用户说“像、就要这张”，这张才能进终验收。反过来，用户也不能用一句“看着还行”把一条没达标的硬线悄悄 waive 掉——降标必须明说、记下来（见 §7.3）。

### 7.2 打分表（云端第一天开测之前就要锁死，不许现编）

**盲比纪律（不遵守，打分作废）：** 打分时只看图 + 参考图（图 1/2/3），不看路线名、不看权重、不看 seed、不看上一轮的分数；4 张图打乱顺序打分，同一批 4 张在同一次会话里打完，不许分开几天打；每张图每维打完立刻记进日志，不许事后改分；改分要另起一行、写原因、保留原分。

| # | 维 | 对照物 | 看什么 |
|---|---|---|---|
| 1 | 脸 A（女） | 图 2 女 | 脸型、五官比例、眼色（红）、发线、眉眼间距；不看头发长度、不看服装 |
| 2 | 脸 B（男） | 图 3 男 | 脸型、五官比例、眼色、发线、眉眼间距；不看头发长度、不看服装 |
| 3 | 头发 | 图 2 + 图 3 | 发色（全白 vs 黑底白 streak）、发长、发髻/束发、发丝走向；有没有串到对面 |
| 4 | 服装 / 配饰 | 图 2 + 图 3 | 蓝白裙 / 琵琶、白袍 / 黑肩甲 / 金流苏 / 黑腰带；颜色、款式、有没有跑错人 |
| 5 | 画风 | 图 1 | 厚涂质感、暖光、青金宫殿、细节密度、笔触；不看脸像不像 |
| 6 | 姿势自由度 | 换姿势后的同一批 | 换一个姿势/表情提示词后，脸 1/2 和服装还保不保；只会摆原图姿势的，6 维直接给低分 |

- 单人测试时只打与那个人有关的维，另一张脸的维记“不适用”，不算进中位数。双人测试时 6 维全打。
- 串模不单独占一维——串模是**计数 + 一票否决**：脸换边、头发串色、配饰跑错脸、出现第 3 个人 / 多余人，每张图记 0/1；串模的图，那张的脸维直接记 0 分。
- **0–100 锚点：** 90–100 = 和参考图同一张脸，换姿势也认得出来 / 和图 1 同一系列，混进去分不出来；80–89 = 一眼认出是这个人，细节有一两处小偏差 / 明显是图 1 的画风，细节密度略差；70–79 = 认得出是这个人，但有明显偏差 / 像动漫、像中式奇幻，但厚涂感、暖光、青金其一不对；50–69 = 有点像，但要靠服装/头发才认得出来；30–49 = 只有一两个特征对得上；0–29 = 不是这个人 / 脸换边 / 脸崩了。
- **分怎么算：** 每维先算 4 张图的中位数（4 个数从小到大排，取中间两个数的平均）；再算“过关张数”（该维 ≥ 阈值的图有几张）。关口判定同时看两个数，两者都要写进日志。

### 7.3 三档关口（全部都要，缺一条就不算过）

| 档 | 条件 |
|---|---|
| **单人档**（阶段 1，进双人/阶段 2） | 脸维中位数 ≥70，且 ≥70 的图至少 2/4 张；画风维中位数 ≥85；头发维、服装维中位数各 ≥70；换姿势后脸维中位数不掉到 60 以下。**差值栏必须填：** 脸中位数离终线 80 还差几分、画风离 90 还差几分、差在哪一维 |
| **双人档**（§5.3，与 Q2 §5 逐字对齐） | (a) 4 张里至少 3 张零串模；(b) 每人脸维至少 2/4 张 ≥70%，且两人同张里的脸同时 ≥70% 至少 1 张；(c) 画风维中位数 ≥85%；(d) 换一个并排姿势后，串模率不升到 2/4 以上；(e) 换女关口：D1-S / D2-S 后男脸维仍 ≥70% 且零串模。差值栏同上 |
| **终图档**（交付前，只对最终交付的那一张逐张算） | 该张脸维 ≥80（双人：两人脸维各 ≥80）；头发维、服装维各 ≥70；画风维 ≥90；该张零串模、零多余人、零明显崩坏（手、琵琶、肩甲）；用户在手机上看了这张，说“要”。二者都要 |

- **用户降标规则（明说、记下来，不许悄悄 waive）：** 如果某张终图脸维 76、画风 92，用户看了说“这张我就要”，可以交付，但日志必须写“终线脸 80 未达标，用户 2026-12-XX 明确接受 76 分交付，原因：___”，且这张不计入“路线已达终线”的结论。反过来，用户说“不要”，不管数字多高都不交付。
- **每轮只给用户看最好 2–3 张。** Muse 先按数字筛掉明显不过的路线和图片，只把过关路线的最好 2–3 张发给用户终验收；不过关的图片不发给他。
- **不过怎么办（通用）：** 先看差值栏，差在哪一维就修哪一维，不要整条路线推倒重来。修完重测一轮，同提示词、同 seed、同打分表；新分数和上一轮并排记，不许覆盖旧分数。**同一关口最多重测两轮；两轮还不过，停下来向用户汇报**，由用户决定是降标、换路线、还是补参考图。

### 7.4 第三人模糊兜底（用户 2026-12-02 14:08 CST 新定——只修多余的人，不修错的脸）

- **能模糊的：** 图里多出第三个人，但只在边角/背景里、不占主画面、不和男女主角身体重叠、脸也没有换到主角身上；且男女主角的脸、头发、服装、画风本身都已达标。这时**不要整图作废**，用模糊兜底修掉他。
- **不能模糊、必须重抽的：** 第三个人占主画面、或和主角重叠/身体交错、或他的脸/头发/服装已经串到主角身上。模糊掉一个占主画面的人会留下一大块糊掉的空洞，画风直接崩；**按串模算不通过，重抽，不要硬模糊。**
- **怎么处理（按顺序试，只试到修好为止）：** 1）蒙版局部模糊 / 背景虚化：按第三个人的实际位置画蒙版，只模糊他那一块，主角、宫殿、光线一律不动；2）蒙版局部重绘去掉：模糊后还看得出是个人、或轮廓太实，再用蒙版重绘把他那块改成背景（宫殿、柱子、暖光雾气），去噪 0.4–0.5，只重绘蒙版内，主角全程被蒙版挡住；3）两步都修不好 → 停，记为这张不通过，重抽。
- **模糊后重新打分：** 重新打串模计数（模糊后还看不看得出第三个人）和画风维（模糊那块有没有拉低整图画风）；脸维不重打（模糊没动主角）；但如果重绘时不小心动到了主角，整张作废、重抽。模糊后那张的串模计数改为“已修”并记修法，**不计入“零串模 3/4 张”的原始计数**——原始串模率照实记，修好的张数另记一栏“修后可用张数”，两者不要混成一个数。终图档：交付的那张如果用过模糊兜底，日志必须写明，用户终验收时要能看到原图和修后图两张，由他点头才算过。
- 第三人模糊兜底的效果**未核实**——蒙版模糊/重绘在厚涂动漫背景上接不接得上、会不会留糊斑，要等云端实测；第一天先测 4 张有第三人的图再定修后可用率。

---

## 8. 下载清单（分 MUST / LATER / DEFERRED）

规则：**只下 MUST 组上云；LATER 组等触发条件；DEFERRED 组本次一律不下。** 全部文件放标准 ComfyUI 目录（云端 `/workspace/ComfyUI/models/…`，本地与云端路径对应，方便搬运）。工作流 JSON 与处理好的参考图（PNG）放包旁边的文件夹，随包一起拷，不要只放云端。

### 8.1 MUST-A — 云端第一天早上，B1 主路线必需（v1 的 MUST 组核对后沿用）

| # | 文件（exact） | 大小 | 来源 | 放哪里 |
|---|---|---|---|---|
| M1 | `animagine-xl-4.0-opt.safetensors` | **6.94 GB（已核实）** | HF `cagliostrolab/animagine-xl-4.0` | `models/checkpoints/` |
| M2 | `sdxl_vae.safetensors` | **335 MB（已核实）** | HF `stabilityai/sdxl-vae` | `models/vae/` |
| M3 | `CLIP-ViT-H-14-laion2B-s32B-b79K.safetensors` | 未核实（以 HF 页为准；HF 原名 `models/image_encoder/model.safetensors`，下载后改名） | HF `h94/IP-Adapter` | `models/clip_vision/` |
| M4 | `ip-adapter-plus_sdxl_vit-h.safetensors` | 未核实（以 HF 页为准） | HF `h94/IP-Adapter` `sdxl_models/` | `models/ipadapter/` |
| M5 | `ip-adapter-plus-face_sdxl_vit-h.safetensors` | 未核实（以 HF 页为准） | HF `h94/IP-Adapter` `sdxl_models/` | `models/ipadapter/` |
| M6 | `ip-adapter-faceid-plusv2_sdxl.bin` + `ip-adapter-faceid-plusv2_sdxl_lora.safetensors` | 未核实（以 HF 页为准） | HF `h94/IP-Adapter-FaceID` | `models/ipadapter/` + `models/loras/` |
| M7 | `diffusion_pytorch_model_promax.safetensors`（ControlNet Union SDXL 1.0） | **约 2.5 GB（已核实约数）** | HF `xinsir/controlnet-union-sdxl-1.0` | `models/controlnet/` |
| M8 | `face_yolov8m.pt` | 未核实（MB 级） | Bingsu / adetailer，经 HF / Manager | `models/ultralytics/bbox/` |
| M11 | BiRefNet 模型 `BiRefNet-general` / `BiRefNet_toonout` | 未核实（以 HF 页为准） | HF `ZhengPeng7/BiRefNet` / `ViperYX/BiRefNet` | `models/BiRefNet/`（按插件要求） |
| M12 | InsightFace `antelopev2`（解压后的文件夹） | 未核实（以 HF 页为准） | HF `MonsterMMORPG/tools` | `models/insightface/models/antelopev2/` |
| M13 | EVA-CLIP `EVA02_CLIP_L_336_psz14_s6B.pt` | 未核实（首次用 PuLID 时自动下载，或 HF `QuanSun/EVA-CLIP`） | HF `QuanSun/EVA-CLIP` / 自动下载 | 按包要求放 HF 缓存 / `models/clip/` |

**MUST-A 合计：已核实部分 6.94 + 0.335 + 约 2.5 = 约 9.8 GB；加上 M3–M6、M8、M11–M13 这些未核实大小的文件，预计总计约 13–15 GB（以实际下载页为准，不要把估算当成实测）。** 这就是 v1 说的 MUST 约 13–15GB，v2 核对后沿用。

### 8.2 MUST-B — B2/B3 加测必需（Q1 新加的，v1 没有；B1 跑起来之后、测 B2/B3 之前再下）

| # | 文件 | 大小 | 来源 | 触发条件 |
|---|---|---|---|---|
| B2-1 | `ip-adapter.bin`（InstantID）+ `diffusion_pytorch_model.safetensors`（InstantID ControlNet） | 1.69 GB + 2.5 GB | HF `InstantX/InstantID` | 测 B2 之前下；第 2 步 InsightFace 不通时不下 |
| B3-1 | `ip-adapter_pulid_sdxl_fp16.safetensors` / `pulid_v1.1.safetensors` | 984 MB | HF `guozinan/PuLID` | 测 B3 之前下；第 2 步 InsightFace 不通时不下 |

**诚实说明：** v1 的“约 13–15GB”只覆盖 B1 主路线；Q1 定了 B2/B3 加测，MUST-B 再加约 5.2GB，所以**阶段 1 全测的云端下载总量约 18–20GB**（以实际下载页为准）。200G 盘绰绰有余，数字变化的原因写在这里，不要拿 v1 的 13–15GB 去套全测。

### 8.3 LATER — 不下上云，等触发条件或等本地新电脑

| # | 文件 | 大小 | 来源 | 触发条件 |
|---|---|---|---|---|
| L1 | `ComfyUI-aki-v3.2.7z`（秋叶包本体） | **2.8G** | 夸克 https://pan.quark.cn/s/64b808baa960，密码 `bilibili-秋葉aaaki` | **本地新电脑到了才下。** 云端不用它（Windows 包上不了 Linux）。唯一来源：秋葉aaaki Bilibili 空间 https://space.bilibili.com/12566101（UID 12566101） |
| L2 | `waiIllustriousSDXL_v160.safetensors` | 约 6–7 GB（未核实） | **HF 镜像** `onelevelstudio/WAI`（不要走 Civitai.com，下不到） | 备选：Animagine 单人不过、且 W1 要开时才下。不要用 v17 替代 v16 |
| L3 | `ponyDiffusionV6XL.safetensors`（Pony V6 XL，以实际文件名为准） | 约 6.9 GB（未核实） | HF / Civitai 257749 | P1/P2 对照要开时才下；Animagine 单人出结果之后 |
| L4 | Flux 对照组：`flux1-dev-fp8.safetensors`（**11.9 GB Kijai 单 transformer 或 17.2 GB Comfy-Org 一体包——冲突，未核实，以实际 HF 仓库页为准**）+ `t5xxl_fp8_e4m3fn.safetensors`（4.89 GB）+ `clip_l.safetensors`（约 0.25 GB）+ `ae.safetensors`（约 0.34 GB）+ `pulid_flux_v0.9.1.safetensors`（1.14 GB） | 合计约 17–18 GB（按 Kijai 口径） | HF `Kijai/flux-fp8` / `Comfy-Org/flux1-dev` 等 | **只在 D4 对照要开时才下。** Flux FP16（约 23.8 GB）永远不下 |
| L5 | `FLUX.1-dev-Controlnet-Union`（InstantX，可选） | 未核实 | HF `InstantX/FLUX.1-dev-Controlnet-Union` | 只在开 Flux 对照且需要 ControlNet 时下 |

**LATER 组小计（只算一定会发生的 L1）：2.8 GB。** L2–L5 全部是条件触发的，触发一个才下一个，不要提前全下。

### 8.4 DEFERRED — 本次任务不用，不下

| # | 文件 / 文件夹 | 大小 | 为什么不用 |
|---|---|---|---|
| D1 | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` | **19.5G** | Minimax H3 视频/新模型路线，与本次 SDXL 静帧出图无关 |
| D2 | `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | **14.6G** | Minimax H3 配套文本编码器，同上 |
| D3 | `minimax_h3_audio_vae_fp32.safetensors` + `minimax_h3_video_vae_fp16.safetensors` | 577.2M + **4.9G** | Minimax H3 音频/视频 VAE，本次不用 |
| D4 | `flux-ae.safetensors`（夸克 models/vae 里的） | 319.8M | Flux 对照组用 L4 里的 `ae.safetensors`，不用夸克这个 |
| D5 | ControlNet SD1.5 14 个文件 | 各 689.1M，合计 **约 9.6G** | 全是 SD 1.5 的，不能用在 SDXL 上 |
| D6 | `anything-v5-PrtRE.safetensors` | **2G** | SD 1.5 底模，画质上限低，本次不用 |
| D7 | 旧版本 4 个包 v1.6/v1.7/v2/v3 | 合计 **12.5G** | 旧包，不是最新；v3.7 不要当最新 |
| D8 | 放大模型 `4x-UltraSharp.pth` / `4x_NMKD-Superscale-SP_178000_G.pth` | 未核实 | v2 不做 2 倍放大（§3.4），只在用户以后解除尺寸锁时才重新考虑 |

**DEFERRED 组大小合计：约 63.7 GB（夸克分享 66.5G 里除 v3.2.7z 2.8G 之外的全部）。** 也就是说：夸克那个 66.5G 的分享，本次任务真正要的只有 **2.8G 的 v3.2.7z**，其余 63.7G 都不要下。

**三组总账（一句话）：MUST-A 约 13–15 GB（云端 B1）+ MUST-B 约 5.2 GB（云端 B2/B3）+ LATER 确定项 2.8 GB（本地包）+ DEFERRED 约 63.7 GB（不下）。**

节点（云端用 ComfyUI-Manager 装，装完核对，缺的再装；本地 v3.2 包内先核对是否已预装）：`ComfyUI_IPAdapter_plus`（cubiq）、`ComfyUI-Impact-Pack` + `Impact-Subpack`（FaceDetailer；Subpack 自 v8.0 起独立安装）、`comfyui_controlnet_aux`、BiRefNet / Rembg 抠图节点、`ComfyUI-Manager` 本身（没有就先装它）。`Ultimate SD Upscale` 只作节点核对，v2 不跑放大。`IPAdapterRegional` 在 Manager 里有没有、是哪个版本，第 1 步核对时一并记下。

---

## 9. 分工与巡查（谁干什么，谁不干什么）

| 角色 | 干什么 | 不干什么 |
|---|---|---|
| **Muse（董秘 / 监工）** | 看图打分（§7，6 维、中位数、盲比）、按扫表调参数、跑下一批、任务进行中每 10 分钟巡查一次、把看图发现翻译成文字给文本审稿人、每轮只呈最好的 2–3 张给用户验收、记日志和备份 | 不直接替用户决定降标、不编造没测过的数字、不在用户睡觉时替他租卡付款 |
| **豆包 Pro（Gate 1 首审，Ark API）** | 审 1 页大纲 + 关键论点（见 §12 重审包），先设法证伪，列 3 个最强反对意见，逐条核对关键主张；核心主张失败 = KILL，不打补丁 | 不看像素、不给像素打分、不兼任 Gate 2 |
| **Gemini 网页版 Neon（Gate 2 终审）** | 终审：全 draft + 来源，审一次；只在 Gate 1 通过后送审。**手动选 Neon，思考 High，绝不用 Auto/Hydrogen** | 不起草方案（本方案不是它起草的，所以它做终审不算自己审自己）；不做批量执行 |
| **Grok** | 99% 用到 12 月 6 日重置，**不安排重活**。只留最关键、不可替代的实时/X 检查备用；Grok Bot 占了 91%、Cursor 占 7%、Chat 占 1%，都在同一个池子里 | 不做批量收集、不做初稿、不做 Gate 1/Gate 2 |
| **豆包网页版 / DeepSeek 网页版（免费执行层）** | 免费先行：收集、整理、初稿、执行层杂活（按原分工） | 不做终审、不做需要订阅额度的工作 |
| **WorkBuddy** | 执行层调度、任务池、流程表同步 | 不替 Muse 做验收判断 |
| **用户（Yanfei）** | 手机上下指令、做验收、决定部署、决定降标与否、租卡时本人在场验证邮箱和付款 | 不被问技术专业问题（团队内部讨论、给他结果选）；不直接给各 AI 下指令 |

**出图循环（写死）：** Muse 看图审（对图 1 画风 + 图 4 对标打分）→ 按扫表调参 → 跑下一批 → 10 分钟巡查。API 文本审稿人只审方案/参数/提示词的文字，看不到像素。执行在云端 GPU 上由 Muse 经 Vast / ComfyUI 浏览器 + 工作流 JSON 驱动；Antigravity / Cursor 只准备执行包，不直接跑云端 GPU。常见翻车与修法：脸漂 → 人物权重降 0.05 或加 FaceID；画风漂 → 风格权重降到 0.4；服装变色 → 提示词里服装描述逐字复核，再把 Plus 加 0.05–0.1，不要一次跳到 1.0；手坏 → hand 检测器单独修，不加全局去噪；两人换脸换边 → 蒙版局部重绘，不要整图重抽。

**每天流程（租卡后）：** 开机 → 按 §5 跑扫表 → Muse 逐图复查 → 只呈最好的 2–3 张给用户验收 → 备份（工作流 JSON + 模型 + 当天出图，全部先下到本地）→ Stop。**不要等最后一天再备份，不要 Destroy 掉没备份的机器。**

---

## 10. 仍未核实 / 风险清单（不要当成已定，Gate 1 重点盯）

1. **B 路线天花板到底是多少，未核实。** Gate 1 审稿人的 60%–70% 无来源；aiofm 的 InstantID 88% / FaceID 79% / PuLID 73% 是照片人脸的 ArcFace 数字，不是动漫脸。阶段 1 就是为测这个而设的，测出来之前不要承诺 80%。
2. **InsightFace AntelopeV2 能否认出图 2/图 3 的厚涂动漫脸，未核实**（红眼睛、长发、发髻、严肃表情可能认不出）。云端第一天先测，认不出就走 B1 的 Plus 退路，不算失败。
3. **单图 LoRA 在 SDXL Animagine 上的真实表现，未核实。** Civitai 的单图经验是 SD1.5/NovelAI 时代的，rank/LR/步数不能直接搬；A-control 就是为核实它而设的。
4. **Bootstrap 数据集（阶段 1 生成图训 LoRA）对这对人物是否有效，未核实。** 只把它写成有条件的下一步，不承诺它一定成。
5. **Kohya SDXL 训练在 5070 Ti 16G 上的显存、时间、依赖，未核实。** 阶段 1 通过后再实测；不要把“30–90 分钟/人”当成承诺。
6. **`IPAdapterRegional` 在云端 Manager 装到的版本里有没有、是哪个版本，未核实。** 第 1 步核对时一并记下，没有就走 D2/D3，不要现装现猜。
7. **PuLID Flux II 在 5070 Ti 16G 上的显存，未核实**（12G vs 18G vs 24–40GB 说法冲突）。D4 先测显存，OOM 即停。
8. **FaceDetailer bbox / SAM 在厚涂动漫脸上能不能准确定出两张脸的框，未核实。** D2 的蒙版来源要以实际框为准，框不准就不要硬重绘。
9. **租卡那天的 Vast 模板实际 tag、Python / Torch / ComfyUI 实际版本，未核实**，以第 0 步实测为准；`torch==2.13.0+cu130` 在 Linux + Python 3.13.11 上一次安装成功，未核实。
10. **云端那台机器的系统内存（RAM）到底多大，未核实**——用户新电脑是 64G，云端 Vast 实例是不是 64G 不知道，租卡当天 `free -h` 实测。卸载是把模型搬去系统内存，系统内存不够大，卸载也救不了 OOM。
11. **各方案每张跑多久、显存峰值，未核实**——§5.4 的时间只写相对快慢，精确数云端实测后填表；R1 vs R2 谁的画质真更好，也未核实，留给实测。
12. **终线脸 80 / 画风 90 到底可不可达，未核实**，要等云端实测天花板；如果实测天花板就是 70–75，终线要由用户重新定，本方案不硬撑。
13. **第三人模糊兜底的效果，未核实**——蒙版模糊/重绘在厚涂动漫背景上接不接得上、会不会留糊斑，第一天先测 4 张有第三人的图再定。
14. **Vast.ai “obscene”一词的实际执行边界，未核实。** 条款原文已读到（2026-09-01 版第 21 条），但条款内无定义，也未找到 Vast.ai 因动漫穿衣图封号/删 Pod 的公开案例。穿衣成人图按通常含义不属于 obscene，风险低；云端实测日如遇主机商提示，以当时提示为准并报用户。预案：不争辩、不改提示词加限制词，先把已生成的图和工作流下载备份，然后换一家 GPU 主机或等新电脑到货后本地跑；输出不对外发布。
15. **WAI v16 的准确许可版本，未核实**（RAIL-M 与 RAIL++-M 说法并存，以下载日具体文件卡片为准；两者都只禁未成年/非法内容，不影响本任务）。Pony V6 商用推理需作者授权，本任务是个人出图，不触发；以后要卖图再查。
16. **秋叶 v3.2 Windows 启动器里有没有 lowvram / 卸载开关、叫什么名字，未核实。** §4 的参数名是 ComfyUI 官方（Linux 云端）的叫法，本地回迁时再对秋叶启动器的选项，不要直接照抄。
17. **Unblend 在 Animagine 上能不能跑、能不能和 IPAdapter 参考图一起用，未核实。** D5 只作探索，不进主路线、不承诺分数。
18. **图 4 按 §7 打分表打出来 6 维分是多少，未核实**，第一天校准时才知道；不要把图 4 当成“80 分”或“90 分”的锚点，它只是参照。
19. **Muse 单人打分的一致性（今天和明天尺度漂多少），未核实**，只能靠锚点图 + 盲比 + 同一张打分表来控制；如果第一天校准发现尺度漂得厉害，先停下来重对锚点，不要带着漂了的尺子继续打。
20. **部分文件大小未核实：** CLIP-ViT-H、IPAdapter 各文件、FaceID 文件、face_yolov8m.pt、BiRefNet、EVA-CLIP、Pony 文件、WAI 文件——下载时以 HF / Civitai 页为准。

---

## 11. 未确认项（执行前必须逐项打勾）

- [ ] Gate 1 重审通过（见 §12；不通过就按 KILL 规则停，不要租卡、不要下载）
- [ ] Gate 2 终审（Gemini Neon）通过
- [ ] 用户给第一张图的场景/动作/表情文字（本文件不编造，测试先用图 4 宫殿大厅占位）
- [ ] 用户给第二张女参考图（真正换女测试用；没有就只做代理测试）
- [ ] InsightFace AntelopeV2 能否认出图 2、图 3 的动漫脸（云端第一天测）
- [ ] `IPAdapterRegional` 在云端有没有、是哪个版本（云端第一天核对）
- [ ] Vast.ai 当天 5070 Ti 列表价格与可靠性（租时以当时列表为准）
- [ ] 许可：Flux dev 非商业、Pony 改版 Fair AI、InstantID 仅研究用途、InsightFace 非商业——商用前再核对，本次个人测试先注明

---

## 12. Gate 1 重审包（下一棒直接送审，不要自己跑 Gate 1）

**送审说明（给下一棒 Muse / 调度员，不要改）：**
- 送审人：**豆包 Pro**（`doubao-seed-2-1-pro-260915`，火山方舟 API，账号 [已脱敏]）。GLM-5.3-Flash 仍未开通，继续由豆包 Pro 顶替 Gate 1（用户 2026-12-02 13:28 CST 已批准换人）。
- **调用方式：流式调用，超时放宽到 300 秒。** 上次 Gate 1 的教训：第 1–2 次用 helper `chat.py`（60 秒超时）两次失败，第 3 次改用流式、300 秒超时，247 秒才成功。**不要再用 60 秒 / 120 秒的 helper 跑长审稿**，不要把超时当成“模型不可用”。
- 送审范围：**只送下面这 1 页大纲 + 关键论点清单（Gate 1 规则：只审大纲 / 关键主张，不审全文细节，不看像素图）。** 不要把本文件全文 12 节原样塞进去。
- 审稿人独立性：豆包 Pro 不是起草人（起草是 Muse 协调 + Q1–Q5 团队讨论），可以放手挑错。审稿方式按对抗性审核规则：**先设法证伪，列 3 个最强反对意见，逐条核对关键主张 vs 来源；核心主张失败 = KILL 整份方案，不打补丁；通过 = 放行去 Gate 2（Gemini Neon）。**
- Gate 2 不由豆包 Pro 兼任。

### 12.1 送审的一页大纲（审的是这些主张）

- 目标：图 1 画风（厚涂动漫、中式奇幻、暖光宫殿）+ 图 2 女（白发、琵琶、蓝白裙）+ 图 3 男（黑白长发、白袍黑肩甲）统一出图；图 4 只对标，不进任何参考图节点。硬件 RTX 5070 Ti 16G，先租同型号云卡跑通，再搬回本地同型号新电脑。交付尺寸锁死 1216×832 横版。
- 主路线：SDXL Animagine XL 4.0 Opt（6.94GB），文生图从头生成，绝不用图 2/图 3 作图生图源图。Euler a 25–28 步，CFG 5，底图 1216×832，batch 1。
- 人物：图 2/图 3 先用 BiRefNet_toonout 抠图存 PNG 带透明；阶段 1：IPAdapter-Plus 人物分支 0.75（扫 0.65/0.75/0.85）+ FaceID Plus V2 0.7（只在 InsightFace 认出动漫脸时用），同时加测 InstantID 和 PuLID SDXL，先单人后双人；阶段 2（只有单人 + 双人都通过才开）：用阶段 1 生成的 15–20 张图训角色 LoRA（Kohya，rank 16–32，权重 0.6–0.8），只训男、长期复用，女按场景训、不永久化。
- 风格：图 1 整幅单独走 IPAdapter-Plus 风格分支 0.5（扫 0.4/0.5/0.6，style transfer）。
- 双人：姿势先锁死为图 4 并排站立（女左、男右、不重叠），再用 IPAdapterRegional + 左右遮罩（D1）；不过走 D2 先构图、后锁脸（按实际脸位置画蒙版、逐人重绘，去噪 0.4–0.5）；再不过走 D3 固定男单人图原像素、只内绘女。随机站位不测。
- 精修：R1 直出（FaceDetailer 一遍，直接交付 1216×832）与 R2 同尺寸精修（低去噪 0.2–0.35，只修脸和细节）两个都测，不做 2 倍放大。脸换错只做蒙版局部重绘；第三人只在边角背景时局部模糊。
- 云端：Vast.ai 官方 ComfyUI 模板原样用（Python 3.12，不升级），先跑 Animagine 纯文生图冒烟，InsightFace 先测新版 2.1（60 分钟上限），测不通回落 IPAdapter only；显存卸载只在报 OOM 时按梯子一级一级加。本地新电脑到了才下秋叶 v3.2.7z（2.8G）。
- 备选：Pony V6 XL 只作一轮对照（Pony 方言、CLIP skip 2、CFG 7）；WAI-Illustrious v16 备用，只在 Animagine 单人全不过且 W1 过了时升格；Flux FP8 + PuLID Flux II 只作 D4 对照，先测显存，OOM 即停。
- 下载：云端 MUST-A 约 13–15GB（B1）+ MUST-B 约 5.2GB（B2/B3），合计约 18–20GB；本地包 2.8G 等新电脑到了才下；Minimax H3 全套约 39.6G、SD1.5 ControlNet 约 9.6G、旧版本、放大模型合计约 63.7G 全部 DEFERRED 不下。
- 提示词：18+ 只写一次，不加娃娃脸、少女等同义描述；新图第一张的场景动作表情由用户定，方案不编造。
- 验收：Muse 目测 6 维打分（取中位数、盲比），机器分数只记录、永不作关口，用户一票否决；三档线：单人脸 ≥70 / 画风 ≥85，双人脸 ≥70 / 画风 ≥85 + 零串模，终图脸 ≥80 / 画风 ≥90。

### 12.2 关键论点清单（审稿人逐条核对，每条写通过 / 存疑 / 不成立 + 一句话理由）

| # | 关键主张 | v2 的依据（审稿人核对用） |
|---|---|---|
| 1 | Animagine 比 Pony 更适合本任务 | Q5 §1：Animagine 离图 1 干净厚涂最近、1216×832 是原生尺寸；但“无公开可复现基准测试”这一点 v2 承认，结论由 §5.2 同提示词/同 seed 实测回答，不是印象定 |
| 2 | 人物 0.75 + 风格 0.5 的权重配比合理 | 无通用最优值，v2 不声称配比已证明；扫表（风格 0.4/0.5/0.6 × 人物 0.65/0.75/0.85）实测定 |
| 3 | 阶段 1（Plus + FaceID / InstantID / PuLID）能测出真实天花板，阶段 2 再训 LoRA | Q1 §5：bootstrap 桥是创作者走过的路（先生成、再拿生成图当训练集）；天花板数字本身未核实，v2 不引用 60%–70% 当事实 |
| 4 | 单图直训 LoRA 只作一次对照实验，不作主路线 | Q1 §3：1 张图裁成 9 张还是同一张脸、同一个角度；Civitai 单图作者本人说只适合补图、不适合纯文生图 |
| 5 | 姿势锁死后，静态左右遮罩 + IPAdapterRegional 能分开双人 | Q2 §3：漫剧实测 + Apatero“区域管布局、蒙版管最后锁定”；随机站位时必串，v2 不测随机站位 |
| 6 | D2 先构图、后锁脸能兜住 D1 的串模 | Q2 §1-E：每张脸只用自己的参考、自己的蒙版，另一张脸全程被挡住；去噪 0.4–0.5 是起点，不是保证值 |
| 7 | 云端 Vast 模板 Python 3.12 原样跑能跑通主链路 | Q3 §2：实查典型 tag 是 Python 3.12 / Torch 2.10.0+cu130，不是审稿人说的 3.10/3.11；对齐标准是功能对齐，冒烟图是验收 |
| 8 | InsightFace 2.1 测不通时，退回 IPAdapter-Plus 不算失败 | Q3 §6 第 2 步：60 分钟上限，退路已定；但 InstantID/PuLID 同样要 InsightFace，不能当成退路 |
| 9 | 1216×832 交付 + R1/R2 同尺寸路线合理 | 用户 14:13 CST 锁死；1536×1024 与 2 倍放大已作废；R1/R2 谁的画质真更好未核实，实测回答 |
| 10 | 验收线（Muse 目测 6 维、中位数、盲比、三档）可执行 | Q4 §4–§5：打分表、锚点、关口全部写死；机器分数永不作关口的理由是 ArcFace 动漫脸退化实测（66.1%）与 CLIP 相关性 0.20；终线 80/90 可不可达未核实，实测天花板回答 |
| 11 | 显存卸载兜底只在 OOM 时开，能把图跑通 | Q3 §5.5：Dynamic VRAM + 异步卸载默认已开；梯子 0→3 级；各级省多少、慢多少无实测数字，云端实测后填表 |
| 12 | “18+”一行底线走得通，无硬拦 | 限制备忘：三底模、全部插件、本地 ComfyUI、Vast 在成年穿衣图上无硬拦；唯一未完全核实的是 Vast 条款“obscene”一词无定义，预案已写（§10-14） |

---

## 13. 来源

- Gate 1 首审报告：`comfyui-task-01-gate1-review.md`（三个反对意见、10 条关键主张核查、重启 5 个问题）
- Q1 备忘：`comfyui-task-01-issue1-lora-vs-ipadapter.md`（混合 C 两阶段、B1/B2/B3、阶段 2 LoRA 设置、A-control）
- Q2 备忘：`comfyui-task-01-issue2-dual-person.md`（混合 C 三步 D1/D2/D3、男锁死女可换、双人通过关口）
- Q3 备忘：`comfyui-task-01-issue3-cloud-env.md`（Vast 模板 Python 3.12、InsightFace 2.1、显存卸载梯子）
- Q4 备忘：`comfyui-task-01-issue4-acceptance-line.md`（三线三档、6 维打分表、R1/R2、第三人模糊兜底、尺寸锁死）
- Q5 备忘：`comfyui-task-01-issue5-base-model.md`（Animagine 主、Pony 对照、WAI 备用、主底模铁律）
- 限制备忘：`comfyui-task-01-restrictions-adult.md`（18+ 一行、Civitai.com 下载门、Vast “obscene”未核实、InsightFace 非商业许可）
- 旧最终方案（已 KILL，只作清单对照）：`comfyui-task-01-final-plan.md`（MUST 清单、Vast 租卡顺序、Stop/Destroy）
- 深度调研：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md`
- 秋叶官方：秋葉aaaki Bilibili 空间 https://space.bilibili.com/12566101（UID 12566101）；夸克分享 https://pan.quark.cn/s/64b808baa960（实查 2026-12-02，35 个文件 66.5G）
