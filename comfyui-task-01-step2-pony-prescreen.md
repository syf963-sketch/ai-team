# ComfyUI 方案二（Pony）Step 2 初筛 — 机器量测 + 硬伤初筛（非终审）

- 执行：2026-12-02，Muse 执行工（审图岗分工：量测 + 初筛在本岗；**视觉终审与最终入选名单由 Gemini（AI Pro web, Neon）拍板**，本文件不下入选结论、不标看板）。
- 范围：Pony 单人测试 48 张（4 路线 × 6 种子 s31001–s31006 × 男女），与方案一同一把尺子（rubric 见 `comfyui-task-01-step2-scoring-rubric-deepseek.md`）。
- 完整性：**48/48 齐全**。实例 `/workspace/ComfyUI/output/step2_pony/` 实数 48，本地原缺 21 张已只读补拉至 `outputs/step2_pony/`，逐张验过：有效 PNG、1216×832。
- 参考图：与实例 input/ 实际投喂一致——男 `ref_male.png`（黑长发白挑染、白袍黑肩甲）、女 `ref_female.png`（银白长发发髻、红眼、深蓝裙、琵琶）、风格锚图1 `ref_style.png`（半写实厚涂、暖色烛光）。

## 一、(a) 机器量测（insightface，实例上与方案一同法同脚本口径）

方法：主测 buffalo_l @640（最大脸、余弦×100 取整），交叉核对 antelopev2 @640 与 buffalo_l @1024；男比男参考、女比女参考。参考图检测正常（男 det 0.85、女 det 0.77）。结果 JSON 存实例 `/workspace/sim_results_pony_*.json`。

| 文件 | (a) 主测 | 交叉核对 |
|---|---|---|
| pony_faceid_female_s31001 | 未检出 | 两遍均未检出 |
| pony_faceid_female_s31002 | 未检出 | 两遍均未检出 |
| pony_faceid_female_s31003 | 未检出 | 两遍均未检出 |
| pony_faceid_female_s31004 | 26 | antelopev2: −3 |
| pony_faceid_female_s31005 | 24 | antelopev2: 2 |
| pony_faceid_female_s31006 | 未检出 | 两遍均未检出 |
| pony_faceid_male_s31001 | 未检出 | 两遍均未检出 |
| pony_faceid_male_s31002 | 13 | antelopev2: 6 |
| pony_faceid_male_s31003 | 未检出 | 两遍均未检出 |
| pony_faceid_male_s31004 | 12 | antelopev2: 10 |
| pony_faceid_male_s31005 | 22 | antelopev2: 20 |
| pony_faceid_male_s31006 | 未检出 | 两遍均未检出 |
| pony_instantid_female_s31001 | 51 | antelopev2: 41；@1024: 53 |
| pony_instantid_female_s31002 | 54 | antelopev2: 38 |
| pony_instantid_female_s31003 | 48 | antelopev2: 33 |
| pony_instantid_female_s31004 | 未检出 | 两遍均未检出（脸几乎全出画，见初筛） |
| pony_instantid_female_s31005 | 44 | antelopev2: 39 |
| pony_instantid_female_s31006 | 56 | antelopev2: 41 |
| pony_instantid_male_s31001–s31006 | 全部未检出 | 三遍均未检出（6 张头部全不在画面内） |
| pony_plusfaceid_female_s31001–s31006 | 全部未检出 | 三遍均未检出（6 张全是噪声图、无人物） |
| pony_plusfaceid_male_s31001–s31006 | 全部未检出 | 三遍均未检出（同上） |
| pony_pulid_female_s31001 | 未检出 | @1024: 23 |
| pony_pulid_female_s31002 | 未检出 | 两遍均未检出 |
| pony_pulid_female_s31003 | 22 | antelopev2: 2 |
| pony_pulid_female_s31004 | 未检出 | 两遍均未检出 |
| pony_pulid_female_s31005 | 未检出 | 两遍均未检出 |
| pony_pulid_female_s31006 | 未检出 | 两遍均未检出 |
| pony_pulid_male_s31001 | 未检出 | 两遍均未检出 |
| pony_pulid_male_s31002 | 19 | antelopev2: 19；@1024: 19 |
| pony_pulid_male_s31003 | 未检出 | 两遍均未检出 |
| pony_pulid_male_s31004 | 未检出 | 两遍均未检出 |
| pony_pulid_male_s31005 | 9 | antelopev2: 4 |
| pony_pulid_male_s31006 | 未检出 | 两遍均未检出 |

**量测要点：** 主测检出率 11/48（23%），三遍合并 14/48 曾检出——与方案一同病（真人脸检测器对动漫脸检出率低、检出集合随 det_size 大变）。全部实测分数 ≤56，无一张 ≥80。**按原 rubric 机械口径，(d) 8 组均为 0/6**；但此结论完全由这把不可靠的尺子驱动，终审请勿以 (a) 为据（与方案一评分文件 4.4 的仪器限制说明一致）。

## 二、初筛汇总（(b)(c) 为初筛分，终审可改）

| 路线 | 性别 | (a) 均值（主测检出/6） | (b) 初筛合格 | (c) 初筛均值 | 初筛候选 | 初筛淘汰 | 组注记 |
|---|---|---|---|---|---|---|---|
| FaceID | 女 | 25（2/6） | 6/6 | 74 | 6 | 0 | 脸最稳一组；色调发白、对比低；s31004 异色瞳瑕疵 |
| FaceID | 男 | 16（3/6） | 6/6 | 74 | 6 | 0 | 脸成形，但**全组发型系统性漂移**（短发/灰发，参考的黑白长发基本没出来） |
| InstantID | 女 | 51（5/6） | 3/6 | 75 | 3 | 3 | (a) 仪器分全场最高，但**全组粉发**（参考银白发）+ 脸贴上缘通病，3 张脸被画框切 |
| InstantID | 男 | 未检出（0/6） | 0/6 | 70（画面） | 0 | 6 | 6 张头部全不在画面内，与方案一同款构图失败 |
| PlusFaceID | 女 | 未检出（0/6） | 0/6 | 不可评 | 0 | 6 | **生成失败**：整图品红噪声、无人物（方案一时还能出水墨风图，Pony 上直接崩坏） |
| PlusFaceID | 男 | 未检出（0/6） | 0/6 | 不可评 | 0 | 6 | 同上：紫品红波纹噪声、无人物 |
| PuLID | 女 | 22（1/6，另 @1024 补检 1） | 4/6 | 78 | 4 | 2 | 画面最亮、最接近图1光感；发色普遍偏粉；2 张脸被遮挡 |
| PuLID | 男 | 14（2/6） | 2/6 | 76（可评图） | 2 | 4 | 本批最弱男组：变形/遮挡/无五官多，候选 2 张也都带身份漂移 |

**初筛总计：候选 21 张（女 13 / 男 8），淘汰 27 张。**

淘汰原因分布（27 张）：
- 脸不在画面内 / 被画框切掉：9（InstantID 男 6 + InstantID 女 3）
- 生成失败噪声图、无人物：12（PlusFaceID 男女各 6）
- 脸被头发/发饰/衣纹遮挡、不可辨认：3（PuLID 女 s31002、s31004；PuLID 男 s31003）
- 五官变形 / 脸部异物：2（PuLID 男 s31001 五官挤压变形；s31004 脸部缝线状异物、五官不清）
- 远景脸过小且无五官：1（PuLID 男 s31006）

## 三、逐张初筛明细

### FaceID 女（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_faceid_female_s31001 | 合格 | 74 | 候选 | 红眼、白发发髻在；色调发白 |
| pony_faceid_female_s31002 | 合格 | 73 | 候选 | 侧脸成形 |
| pony_faceid_female_s31003 | 合格 | 74 | 候选 | 闭目、五官成形 |
| pony_faceid_female_s31004 | 合格（瑕疵） | 72 | 候选⚠ | **异色瞳：左红右琥珀**，与参考双红眼不符，请终审重点裁决 |
| pony_faceid_female_s31005 | 合格 | 76 | 候选 | 本组脸最清楚 |
| pony_faceid_female_s31006 | 合格 | 75 | 候选 | 红眼、发髻+发带在 |

### FaceID 男（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_faceid_male_s31001 | 合格 | 74 | 候选 | 短灰发——身份漂移（参考黑白长发） |
| pony_faceid_male_s31002 | 合格 | 74 | 候选 | 短灰发漂移；近景脸成形 |
| pony_faceid_male_s31003 | 合格 | 73 | 候选 | 灰粉发漂移 |
| pony_faceid_male_s31004 | 合格（瑕疵） | 73 | 候选⚠ | 闭眼龇牙、表情差 |
| pony_faceid_male_s31005 | 合格 | 74 | 候选 | 短发漂移 |
| pony_faceid_male_s31006 | 合格 | 74 | 候选 | 长灰发但无黑白挑染；鼻部极简 |

### InstantID 女（候选 3 / 淘汰 3）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_instantid_female_s31001 | 合格（边缘） | 75 | 候选 | 脸贴上缘、双眼基本完整；**粉发**（参考银白发） |
| pony_instantid_female_s31002 | 不合格 | 74 | **淘汰** | 双眼被画面上缘切掉、脸不完整（(a) 54 是对残缺脸的检出） |
| pony_instantid_female_s31003 | 合格（边缘） | 76 | 候选 | 脸贴上缘；粉发 |
| pony_instantid_female_s31004 | 不合格 | — | **淘汰** | 脸几乎全出画、仅剩嘴与下巴 |
| pony_instantid_female_s31005 | 不合格 | 75 | **淘汰** | 双眼上部被画框切掉、脸不完整 |
| pony_instantid_female_s31006 | 合格（边缘） | 77 | 候选 | 脸贴上缘、一眼完整可见；粉发 |

### InstantID 男（候选 0 / 淘汰 6）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_instantid_male_s31001–s31006 | 全部不合格 | ≈70（画面） | **全部淘汰** | 6 张头部完全不在画面内、无脸可评；画面为浓艳漫画式肌肉躯干，与图1渲染差异明显 |

### PlusFaceID 女 / 男（候选 0 / 淘汰 12）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_plusfaceid_female_s31001–s31006 | 全部不合格 | 不可评 | **全部淘汰** | 生成失败：整图品红/粉色噪声纹理、无任何人物 |
| pony_plusfaceid_male_s31001–s31006 | 全部不合格 | 不可评 | **全部淘汰** | 生成失败：紫品红波纹噪声、无任何人物 |

### PuLID 女（候选 4 / 淘汰 2）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_pulid_female_s31001 | 合格 | 76 | 候选 | 远景小脸但成形；粉短发、身份弱 |
| pony_pulid_female_s31002 | 不合格 | — | **淘汰** | 脸被巨型发饰与头发遮挡大半、不可辨认 |
| pony_pulid_female_s31003 | 合格 | 78 | 候选 | 侧脸成形；粉发 |
| pony_pulid_female_s31004 | 不合格 | — | **淘汰** | 脸大半被头发遮挡、仅露一线眼睛 |
| pony_pulid_female_s31005 | 合格 | 80 | 候选 | 本组最佳：正脸干净、红眼细节在；发色粉白 |
| pony_pulid_female_s31006 | 合格 | 79 | 候选 | 正脸成形；发色偏粉 |

### PuLID 男（候选 2 / 淘汰 4）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| pony_pulid_male_s31001 | 不合格 | — | **淘汰** | 五官挤压变形、脸不成形；棕色短发、身份全漂 |
| pony_pulid_male_s31002 | 合格 | 76 | 候选 | 闭眼、脸成形；灰粉长发漂移；胸前毛发状纹理（身体瑕疵） |
| pony_pulid_male_s31003 | 不合格 | — | **淘汰** | 脸被头发/衣纹完全遮挡、不可见 |
| pony_pulid_male_s31004 | 不合格 | — | **淘汰** | 脸部有缝线状异物、五官不清；双手呈爪状变形 |
| pony_pulid_male_s31005 | 合格 | 75 | 候选 | 一眼可见、脸半被手/袖遮挡；棕色短发、身份漂移 |
| pony_pulid_male_s31006 | 不合格 | — | **淘汰** | 远景脸过小且无五官、不可辨认 |

## 四、候选清单（21 张，交终审）

女（13）：pony_faceid_female_s31001 / s31002 / s31003 / s31004⚠ / s31005 / s31006、pony_instantid_female_s31001 / s31003 / s31006、pony_pulid_female_s31001 / s31003 / s31005 / s31006
男（8）：pony_faceid_male_s31001 / s31002 / s31003 / s31004⚠ / s31005 / s31006、pony_pulid_male_s31002 / s31005

⚠ = 带瑕疵标记的候选（异色瞳 / 表情差），终审重点裁决。

**给终审的三个整体提示：**
1. 身份漂移是本批通病：女组普遍粉发（参考银白发）、FaceID 男组普遍短发/灰发（参考黑白长发）——初筛按规则未以身份漂移淘汰，是否接受请终审定。
2. (a) 仪器分与肉眼严重背离（如 InstantID 女仪器最高但构图/发色双漂；PuLID 女肉眼最好但仪器几乎测不到），请以肉眼为准。
3. PlusFaceID 在 Pony 上是整路生成失败（噪声图），与方案一的「水墨漂移」性质不同，属于路线×底模不兼容，不是参数问题。

## 五、拼图联系表（48 张全量，按路线×性别分组，每格标全文件名）

- `comfyui-task-01-step2-pony-contact-faceid-female.png`
- `comfyui-task-01-step2-pony-contact-faceid-male.png`
- `comfyui-task-01-step2-pony-contact-instantid-female.png`
- `comfyui-task-01-step2-pony-contact-instantid-male.png`
- `comfyui-task-01-step2-pony-contact-plusfaceid-female.png`
- `comfyui-task-01-step2-pony-contact-plusfaceid-male.png`
- `comfyui-task-01-step2-pony-contact-pulid-female.png`
- `comfyui-task-01-step2-pony-contact-pulid-male.png`

（与本文件同目录；原图在 `outputs/step2_pony/`。本轮未复制 picks、未标看板 keep——等终审名单下达后执行。）
