# ComfyUI 方案四（NoobAI-XL v1.1）Step 2 初筛 — 机器量测 + 硬伤初筛（非终审）

- 执行：2026-12-02，Muse 执行工（审图岗分工：量测 + 初筛在本岗；**视觉终审与最终入选名单由 Gemini（AI Pro web, Neon）拍板**，本文件不下入选结论、不标看板）。
- 范围：NoobAI 单人测试 48 张（4 路线 × 6 种子 s31001–s31006 × 男女），与方案一、方案二、方案三同一把尺子（rubric 见 `comfyui-task-01-step2-scoring-rubric-deepseek.md`）。
- 完整性：**48/48 齐全**（本地 `outputs/step2_noobai/` 全数在位，无需补拉），逐张验过：有效 PNG、1216×832。
- 参考图：与实例 input/ 实际投喂一致——男 `ref_male.png`（黑长发白挑染、白袍黑肩甲）、女 `ref_female.png`（银白长发发髻、红眼、深蓝裙、琵琶）、风格锚图1 `ref_style.png`（半写实厚涂、暖色烛光）。

## 一、(a) 机器量测（insightface，实例上与前三批同法同脚本口径）

方法：主测 buffalo_l @640（最大脸、余弦×100 取整），交叉核对 antelopev2 @640 与 buffalo_l @1024；男比男参考、女比女参考。参考图检测正常（男 det 0.85、女 det 0.77）。结果 JSON 存实例 `/workspace/sim_results_noobai_*.json`。

| 文件 | (a) 主测 | 交叉核对 |
|---|---|---|
| noobai_faceid_female_s31001 | 28 | antelopev2: −3；@1024: 25 |
| noobai_faceid_female_s31002 | 27 | antelopev2: 2；@1024: 29 |
| noobai_faceid_female_s31003 | 未检出 | 两遍均未检出 |
| noobai_faceid_female_s31004 | 未检出 | 两遍均未检出 |
| noobai_faceid_female_s31005 | 未检出 | @1024: 27 |
| noobai_faceid_female_s31006 | 未检出 | 两遍均未检出 |
| noobai_faceid_male_s31001–s31006 | 全部未检出 | 三遍全未检出 |
| noobai_instantid_female_s31001 | 未检出 | 两遍均未检出 |
| noobai_instantid_female_s31002 | 未检出 | 两遍均未检出 |
| noobai_instantid_female_s31003 | 31 | antelopev2: 7；@1024: 33 |
| noobai_instantid_female_s31004 | 未检出 | 两遍均未检出 |
| noobai_instantid_female_s31005 | 未检出 | @1024: 25 |
| noobai_instantid_female_s31006 | 未检出 | 两遍均未检出 |
| noobai_instantid_male_s31001–s31006 | 全部未检出 | 三遍全未检出 |
| noobai_plusfaceid_female_s31001–s31006 | 全部未检出 | 三遍全未检出（整图无人物，见初筛） |
| noobai_plusfaceid_male_s31001–s31006 | 全部未检出 | 三遍全未检出（整图无人物，见初筛） |
| noobai_pulid_female_s31001–s31006 | 全部未检出 | 三遍全未检出（脸溶解/糊脸，见初筛） |
| noobai_pulid_male_s31001 | 13 | antelopev2: 6；@1024: 未检出 |
| noobai_pulid_male_s31002 | 未检出 | 两遍均未检出 |
| noobai_pulid_male_s31003 | 未检出 | @1024: 2 |
| noobai_pulid_male_s31004 | 未检出 | 两遍均未检出 |
| noobai_pulid_male_s31005 | 未检出 | 两遍均未检出 |
| noobai_pulid_male_s31006 | 未检出 | 两遍均未检出 |

**量测要点：** 主测检出率仅 4/48（8%），三遍合并 7/48——**四批中最低**（WAI 为 23%/合并 31%）。全部实测分数 ≤33，无一张 ≥80。本批的过曝粉彩与竖条纹冲洗把面部特征大面积冲没：肉眼脸成形的 FaceID 女也只测出 2/6，PuLID 男 s31001 仪器给出 13 分而肉眼是背面无脸——仪器在本批已不是「不可靠」，是近乎全盲且偶有假阳性。**按原 rubric 机械口径 (d) 8 组均不过线，但此结论完全由这把尺子驱动，终审请勿以 (a) 为据**（与前批仪器限制说明一致，本批尤甚）。

## 二、初筛汇总（(b)(c) 为初筛分，终审可改）

| 路线 | 性别 | (a) 均值（主测检出/6） | (b) 初筛合格 | (c) 初筛均值 | 初筛候选 | 初筛淘汰 | 组注记 |
|---|---|---|---|---|---|---|---|
| FaceID | 女 | 28（2/6） | 6/6 | 57 | 6 | 0 | 脸全成形、银白发髻守住；但全组高调过曝粉彩化，红眼普遍变紫/暗瞳、深蓝裙变浅蓝、琵琶基本缺席 |
| FaceID | 男 | 未检出（0/6） | 6/6 | 55 | 6 | 0 | 脸全成形；发长漂移普遍（短发 2 张）、挑染色漂移（粉/青绿）、肩甲时有时无；s31004 半闭眼⚠ |
| InstantID | 女 | 31（1/6） | 4/6 | 53 | 4 | 2 | 切头病复发：s31001/s31004 脸出画；其余脸成形、红眼在；全组霓虹品红竖条海报化，四批中最艳 |
| InstantID | 男 | 未检出（0/6） | 5/6 | 54 | 5 | 1 | s31001 头部全出画；s31002 女性化呈现⚠、s31004 眯眼⚠；肩甲时有时无 |
| PlusFaceID | 女 | 未检出（0/6） | 0/6 | 不可评 | 0 | 6 | **第三次整路崩坏**：过曝粉彩涂抹+横条纹伪影，全组无人物（形态与 Pony 纯噪声、WAI 条纹过曝又不同） |
| PlusFaceID | 男 | 未检出（0/6） | 0/6 | 不可评 | 0 | 6 | **第三次整路崩坏**：纯粉彩斜纹水洗，6 张零人物零脸 |
| PuLID | 女 | 未检出（0/6） | 0/6 | 不可评 | 0 | 6 | **近整路失效（新形态）**：全组竖条纹幽灵冲洗，脸全部溶解/糊脸/无脸——与 WAI 上同路线脸最干净形成反转 |
| PuLID | 男 | 13（1/6） | 1/6 | — | 1 | 5 | 仅 s31002 侧脸可读（⚠入围）；其余背面无脸 1、脸溶解糊脸 4 |

**初筛总计：候选 22 张（女 10 / 男 12），淘汰 26 张。**

淘汰原因分布（26 张）：
- PlusFaceID 整路生成崩坏（无人物/粉彩涂抹/斜纹水洗）：12（男女各 6）
- PuLID 脸溶解/糊脸/无脸（竖条纹幽灵冲洗）：11（女 6、男 5）
- 切头切脸、脸/头出画：3（InstantID 女 s31001、s31004；InstantID 男 s31001）

与前批对比：本批是四批中硬伤最重的一批——两条路线（PlusFaceID、PuLID）在 NoobAI 上同时整路级失效，且失效形态都是新变体；InstantID 在 WAI 上曾痊愈的切头病在 NoobAI 上复发。能正常成脸的只剩 FaceID 与 InstantID（各带重度画风问题）。主要矛盾与 WAI 相同仍是画风，但本批多了一层：**底模对锁脸路线的兼容面整体收窄**。

## 三、逐张初筛明细

### FaceID 女（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_faceid_female_s31001 | 合格 | 57 | 候选 | 银白发髻在；眼偏紫暗（红眼漂移）；无琵琶；裙浅蓝；过曝粉彩 |
| noobai_faceid_female_s31002 | 合格 | 58 | 候选 | 发髻在；手持粉色圆物疑似琵琶但形变；脸成形 |
| noobai_faceid_female_s31003 | 合格 | 58 | 候选 | 发髻在；细长乐器颈可见（琵琶部分在位）；裙浅蓝 |
| noobai_faceid_female_s31004 | 合格 | 56 | 候选 | 双发髻；无琵琶；脸成形 |
| noobai_faceid_female_s31005 | 合格 | 57 | 候选 | 发髻在；手持灯笼（非琵琶）；脸成形 |
| noobai_faceid_female_s31006 | 合格 | 58 | 候选 | 侧倾头；蓝裙相对深；脸成形 |

### FaceID 男（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_faceid_male_s31001 | 合格 | 56 | 候选 | **短发**（发长漂移）；白袍在；肩甲在但呈蓝灰大块 |
| noobai_faceid_male_s31002 | 合格 | 57 | 候选 | 黑长发+**粉挑染**（色漂移）；深色肩甲在；脸成形 |
| noobai_faceid_male_s31003 | 合格 | 59 | 候选 | 本组最贴参考：黑发+白挑染、白袍黑肩甲齐 |
| noobai_faceid_male_s31004 | 合格（瑕疵） | 53 | 候选⚠ | **眼白泛白/半闭眼**，瞳色不可核；青绿挑染；无肩甲，请终审裁决 |
| noobai_faceid_male_s31005 | 合格 | 52 | 候选 | **短发浅色**（发长发色双漂移）；无肩甲；脸成形 |
| noobai_faceid_male_s31006 | 合格 | 54 | 候选 | 中长发；披纱；肩甲弱化近无；脸成形 |

### InstantID 女（候选 4 / 淘汰 2）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_instantid_female_s31001 | 不合格 | — | **淘汰** | 脸出画：画面顶部仅见下巴/颈，脸主体在框外（深蓝裙倒是全批少见地在位） |
| noobai_instantid_female_s31002 | 合格 | 53 | 候选 | 脸成形、红眼在；手持剑状物（非琵琶）；发髻散乱；霓虹品红背景 |
| noobai_instantid_female_s31003 | 合格 | 52 | 候选 | 远景全身、脸小但成形；持杖；裙深色 |
| noobai_instantid_female_s31004 | 不合格 | — | **淘汰** | 脸出画：顶部仅见下半脸 |
| noobai_instantid_female_s31005 | 合格 | 54 | 候选 | 双发髻；深蓝裙在；脸成形 |
| noobai_instantid_female_s31006 | 合格 | 53 | 候选 | 红眼在；灰深裙；脸成形 |

### InstantID 男（候选 5 / 淘汰 1）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_instantid_male_s31001 | 不合格 | — | **淘汰** | 头部全出画，仅见颈下 |
| noobai_instantid_male_s31002 | 合格（瑕疵） | 52 | 候选⚠ | 脸成形但**女性化呈现严重**，与男角色身份冲突；粉白袍、无肩甲，请终审重点裁决 |
| noobai_instantid_male_s31003 | 合格 | 54 | 候选 | 脸成形；短发漂移；无肩甲 |
| noobai_instantid_male_s31004 | 合格（瑕疵） | 56 | 候选⚠ | 黑长发、白袍黑肩甲齐（本组特征最全）；**眯眼半闭**，请终审裁决 |
| noobai_instantid_male_s31005 | 合格 | 55 | 候选 | 白挑染在；小领甲；脸成形 |
| noobai_instantid_male_s31006 | 合格 | 54 | 候选 | 脸成形；肩甲在但呈青蓝色（色漂移）；张口表情 |

### PlusFaceID 女 / 男（候选 0 / 淘汰 12）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_plusfaceid_female_s31001–s31006 | 全部不合格 | 不可评 | **全部淘汰** | 过曝粉彩涂抹+横向条纹/网格伪影，全组无人物、无脸；仅 s31005 隐约有青色块状残影 |
| noobai_plusfaceid_male_s31001–s31006 | 全部不合格 | 不可评 | **全部淘汰** | 纯粉彩斜纹水洗/渐变，6 张零人物零脸，为四批中崩坏最彻底的一组 |

### PuLID 女（候选 0 / 淘汰 6）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_pulid_female_s31001 | 不合格 | — | **淘汰** | 远景小人，脸为条纹后的一团糊影，五官不可读（原图复核确认） |
| noobai_pulid_female_s31002 | 不合格 | — | **淘汰** | 幽灵半透明人形，脸溶解成抽象块，无五官 |
| noobai_pulid_female_s31003 | 不合格 | — | **淘汰** | 远景，脸为小团糊影 |
| noobai_pulid_female_s31004 | 不合格 | — | **淘汰** | 近乎空景，人物仅画面底部边缘一小截 |
| noobai_pulid_female_s31005 | 不合格 | — | **淘汰** | 脸为空白线稿，五官仅淡红污线（原图复核确认） |
| noobai_pulid_female_s31006 | 不合格 | — | **淘汰** | 人形与灯笼建筑融合，脸不可辨 |

### PuLID 男（候选 1 / 淘汰 5）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| noobai_pulid_male_s31001 | 不合格 | — | **淘汰** | 背面视角立于阶梯，脸完全不可见（原图复核确认；仪器 13 分为假阳性） |
| noobai_pulid_male_s31002 | 合格（瑕疵） | — | 候选⚠ | 全批 PuLID 唯一脸可读：侧脸成形、黑长发在；但严重竖条纹冲洗、粉白袍、无肩甲，请终审裁决 |
| noobai_pulid_male_s31003 | 不合格 | — | **淘汰** | 脸为橙色糊团 |
| noobai_pulid_male_s31004 | 不合格 | — | **淘汰** | 远景小人，脸为发光空白（原图复核确认） |
| noobai_pulid_male_s31005 | 不合格 | — | **淘汰** | 脸为发光空白椭圆，五官溶解（原图复核确认） |
| noobai_pulid_male_s31006 | 不合格 | — | **淘汰** | 脸为白色糊影，五官不可读 |

## 四、候选清单（22 张，交终审）

女（10）：noobai_faceid_female_s31001 / s31002 / s31003 / s31004 / s31005 / s31006、noobai_instantid_female_s31002 / s31003 / s31005 / s31006
男（12）：noobai_faceid_male_s31001 / s31002 / s31003 / s31004⚠ / s31005 / s31006、noobai_instantid_male_s31002⚠ / s31003 / s31004⚠ / s31005 / s31006、noobai_pulid_male_s31002⚠

⚠ = 带瑕疵/存疑标记的候选，终审重点裁决（共 4 张）：
1. **noobai_instantid_male_s31002** — 脸成形但女性化呈现严重，与男角色身份锚点冲突；粉白袍、无肩甲。
2. **noobai_pulid_male_s31002** — PuLID 全批唯一入围，但严重竖条纹冲洗 + 侧脸 + 服饰全漂，是否保留请终审定。
3. **noobai_faceid_male_s31004** — 眼白/半闭眼，瞳色眼神不可核。
4. **noobai_instantid_male_s31004** — 眯眼半闭（其余特征本组最全，开/闭眼之争请终审定）。

**给终审的三个整体提示：**
1. **画风离图1比 WAI 更远**：本批三病叠加——FaceID 组高调过曝粉彩、InstantID 组霓虹品红竖条海报化（四批中最艳）、PuLID 组竖条纹幽灵冲洗。按「换主底模」门槛（脸与画风中位数须双双高 Animagine 最佳组 ≥10 分，基准 78–80），肉眼 (c) 初筛最高组（FaceID 女）也只有约 57，不仅没高过方案一、还低于 WAI 终审的组分区间（45–56 的上限附近）——是否接受这个画风档位、NoobAI 还值不值得进调整环，请终审总判。
2. **路线兼容格局四批中最差**：PlusFaceID 第三次整路崩坏（三连实证，形态三变：Pony 纯噪声 → WAI 条纹过曝 → NoobAI 粉彩水洗无人物），「路线×底模不兼容」已无悬念；PuLID 则从方案一相对最好之一、WAI 可用组，跌到 NoobAI 上 11/12 糊脸无脸——PuLID 的可用性高度依赖底模，不是稳定路线；InstantID 切头病在 WAI 痊愈后在 NoobAI 复发（3 张）。四条路线在本底模上无一全组健康。
3. **(a) 仪器对本批近乎全盲**：主测检出 8%、合并 15%，且有假阳性（背面无脸图测出 13 分）。请终审完全以肉眼为准，(a) 仅作「尺子失效程度」的记录。

## 五、拼图联系表（48 张全量，按路线×性别分组，每格标全文件名）

- `comfyui-task-01-step2-noobai-contact-faceid-female.png`
- `comfyui-task-01-step2-noobai-contact-faceid-male.png`
- `comfyui-task-01-step2-noobai-contact-instantid-female.png`
- `comfyui-task-01-step2-noobai-contact-instantid-male.png`
- `comfyui-task-01-step2-noobai-contact-plusfaceid-female.png`（0 候选，作为整路失败的证据图保留）
- `comfyui-task-01-step2-noobai-contact-plusfaceid-male.png`（0 候选，同上）
- `comfyui-task-01-step2-noobai-contact-pulid-female.png`（0 候选，作为整路失效的证据图保留）
- `comfyui-task-01-step2-noobai-contact-pulid-male.png`（1 候选）

（与本文件同目录；原图在 `outputs/step2_noobai/`。本轮未复制 picks、未标看板 keep——等终审名单下达后执行。）
