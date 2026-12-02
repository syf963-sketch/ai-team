# ComfyUI 方案三（WAI-Illustrious v16.0）Step 2 初筛 — 机器量测 + 硬伤初筛（非终审）

- 执行：2026-12-02，Muse 执行工（审图岗分工：量测 + 初筛在本岗；**视觉终审与最终入选名单由 Gemini（AI Pro web, Neon）拍板**，本文件不下入选结论、不标看板）。
- 范围：WAI 单人测试 48 张（4 路线 × 6 种子 s31001–s31006 × 男女），与方案一、方案二同一把尺子（rubric 见 `comfyui-task-01-step2-scoring-rubric-deepseek.md`）。
- 完整性：**48/48 齐全**（本地 `outputs/step2_wai/` 全数在位，无需补拉），逐张验过：有效 PNG、1216×832。
- 参考图：与实例 input/ 实际投喂一致——男 `ref_male.png`（黑长发白挑染、白袍黑肩甲）、女 `ref_female.png`（银白长发发髻、红眼、深蓝裙、琵琶）、风格锚图1 `ref_style.png`（半写实厚涂、暖色烛光）。

## 一、(a) 机器量测（insightface，实例上与前两批同法同脚本口径）

方法：主测 buffalo_l @640（最大脸、余弦×100 取整），交叉核对 antelopev2 @640 与 buffalo_l @1024；男比男参考、女比女参考。参考图检测正常（男 det 0.85、女 det 0.77）。结果 JSON 存实例 `/workspace/sim_results_wai_*.json`。

| 文件 | (a) 主测 | 交叉核对 |
|---|---|---|
| wai_faceid_female_s31001 | 31 | antelopev2: 3；@1024: 27 |
| wai_faceid_female_s31002 | 未检出 | @1024: 25 |
| wai_faceid_female_s31003 | 未检出 | 两遍均未检出 |
| wai_faceid_female_s31004 | 未检出 | 两遍均未检出 |
| wai_faceid_female_s31005 | 未检出 | 两遍均未检出 |
| wai_faceid_female_s31006 | 未检出 | 两遍均未检出 |
| wai_faceid_male_s31001 | 17 | antelopev2: −1 |
| wai_faceid_male_s31002 | 22 | antelopev2: 7；@1024: 18 |
| wai_faceid_male_s31003 | 未检出 | 两遍均未检出 |
| wai_faceid_male_s31004 | 未检出 | 两遍均未检出 |
| wai_faceid_male_s31005 | 未检出 | 两遍均未检出 |
| wai_faceid_male_s31006 | 未检出 | 两遍均未检出 |
| wai_instantid_female_s31001 | 38 | antelopev2: 22；@1024: 40 |
| wai_instantid_female_s31002 | 50 | antelopev2: 28 |
| wai_instantid_female_s31003 | 未检出 | 两遍均未检出 |
| wai_instantid_female_s31004 | 未检出 | 两遍均未检出 |
| wai_instantid_female_s31005 | 未检出 | @1024: 20 |
| wai_instantid_female_s31006 | 未检出 | 两遍均未检出 |
| wai_instantid_male_s31001 | 18 | antelopev2: 7 |
| wai_instantid_male_s31002 | 24 | antelopev2: 7；@1024: 18 |
| wai_instantid_male_s31003 | 未检出 | @1024: 5 |
| wai_instantid_male_s31004 | 未检出 | 两遍均未检出 |
| wai_instantid_male_s31005 | 24 | antelopev2: 18；@1024: 25 |
| wai_instantid_male_s31006 | 27 | antelopev2: 13；@1024: 27 |
| wai_plusfaceid_female_s31001–s31006 | 全部未检出 | 三遍仅 0 检出（整图条纹伪影，见初筛） |
| wai_plusfaceid_male_s31001 | 未检出 | @1024: 22 |
| wai_plusfaceid_male_s31002–s31006 | 全部未检出 | 两遍均未检出 |
| wai_pulid_female_s31001–s31006 | 全部未检出 | **三遍全未检出**（肉眼脸干净成形，仪器完全测不到） |
| wai_pulid_male_s31001 | 未检出 | 两遍均未检出 |
| wai_pulid_male_s31002 | 未检出 | 两遍均未检出 |
| wai_pulid_male_s31003 | 未检出 | 两遍均未检出 |
| wai_pulid_male_s31004 | 7 | antelopev2: −2 |
| wai_pulid_male_s31005 | 未检出 | 两遍均未检出 |
| wai_pulid_male_s31006 | 19 | antelopev2: 6 |

**量测要点：** 主测检出率 11/48（23%），三遍合并 15/48 曾检出——与前两批同病（真人脸检测器对动漫脸检出率低、检出集合随 det_size 大变）。全部实测分数 ≤50，无一张 ≥80。InstantID 女再次为仪器分最高组（主测均值 44、最高 50）；PuLID 女肉眼脸最干净的一组之一，仪器却三遍 0 检出——仪器与肉眼严重背离。**按原 rubric 机械口径 (d) 8 组均不过线，但此结论完全由这把不可靠的尺子驱动，终审请勿以 (a) 为据**（与方案一评分文件 4.4 的仪器限制说明一致）。

## 二、初筛汇总（(b)(c) 为初筛分，终审可改）

| 路线 | 性别 | (a) 均值（主测检出/6） | (b) 初筛合格 | (c) 初筛均值 | 初筛候选 | 初筛淘汰 | 组注记 |
|---|---|---|---|---|---|---|---|
| FaceID | 女 | 31（1/6） | 6/6 | 70 | 6 | 0 | 本批最稳一组：发髻/红眼/深蓝裙/琵琶全员在位；但全组粉紫色偏、扁平动漫感，与图1厚涂差距明显 |
| FaceID | 男 | 20（2/6） | 6/6 | 70 | 6 | 0 | 白袍+肩甲全员在位；挑染普遍变青蓝色（参考白色）、发长不一；s31005 闭眼 |
| InstantID | 女 | 44（2/6） | 6/6 | 62 | 6 | 0 | 与 Pony 相反：头部全在画内、脸全成形；但全组过饱和海报化最重，(c) 全场最低 |
| InstantID | 男 | 23（4/6） | 6/6 | 65 | 6 | 0 | 头部全在画内（Pony 同组曾全灭）；白袍黑甲在位；s31003 左上角文字残影、s31004 闭眼笑 |
| PlusFaceID | 女 | 未检出（0/6） | 0/6 | 不可评 | 0 | 6 | **生成质量崩坏**：全图高频条纹伪影+过曝，人物被条纹淹没（与 Pony 的纯噪声不同形态、同为路线×底模不兼容） |
| PlusFaceID | 男 | 未检出（0/6，主测） | 0/6 | 不可评 | 0 | 6 | 同上，且发色整体反转白/粉（参考黑发）、肩甲消失 |
| PuLID | 女 | 未检出（0/6） | 6/6 | 66 | 6 | 0 | 脸全成形；全组头身比偏 Q 版；s31002/s31005 粉发漂移；s31006 琥珀瞳存疑 |
| PuLID | 男 | 13（2/6） | 5/6 | 64 | 5 | 1 | s31003 下巴白色月牙异物淘汰；s31005 红发粉袍全漂、s31006 龇牙表情，均带⚠入围 |

**初筛总计：候选 35 张（女 18 / 男 17），淘汰 13 张。**

淘汰原因分布（13 张）：
- 整图条纹伪影+过曝、生成质量崩坏：12（PlusFaceID 男女各 6）
- 脸部异物（下巴白色月牙状伪影）+面部大面积阴影：1（PuLID 男 s31003）

与方案二对比：本批没有「头部出画」和「纯噪声无人形」两类硬伤（InstantID 在 WAI 上构图完全正常）；硬伤几乎全部集中在 PlusFaceID 一条路线。本批的主要矛盾从硬伤转移到了**画风与身份漂移**——那是终审的裁决范围，初筛按规则未以此淘汰。

## 三、逐张初筛明细

### FaceID 女（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_faceid_female_s31001 | 合格 | 71 | 候选 | 银白发髻、红眼、深蓝裙、琵琶全在；粉紫色偏 |
| wai_faceid_female_s31002 | 合格 | 70 | 候选 | 发髻+红眼在；琵琶偏粉 |
| wai_faceid_female_s31003 | 合格 | 71 | 候选 | 正脸干净；全套特征在位 |
| wai_faceid_female_s31004 | 合格 | 68 | 候选 | 长发披散、发髻弱化（发型漂移）；脸成形 |
| wai_faceid_female_s31005 | 合格 | 70 | 候选 | 发髻、红眼、琵琶在 |
| wai_faceid_female_s31006 | 合格 | 70 | 候选 | 发髻、红眼、琵琶在；脸干净 |

### FaceID 男（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_faceid_male_s31001 | 合格 | 69 | 候选 | 短发+青蓝发梢——发长与挑染色双漂移；白袍肩甲在 |
| wai_faceid_male_s31002 | 合格 | 71 | 候选 | 黑长发、白袍肩甲在；脸成形 |
| wai_faceid_male_s31003 | 合格 | 70 | 候选 | 浅蓝长发绺——挑染色漂移 |
| wai_faceid_male_s31004 | 合格 | 72 | 候选 | 本组最贴参考：黑长发+白挑染、白袍黑甲 |
| wai_faceid_male_s31005 | 合格（瑕疵） | 70 | 候选⚠ | **闭眼**，无睁眼状态可比，请终审裁决 |
| wai_faceid_male_s31006 | 合格 | 70 | 候选 | 黑发、白袍肩甲在 |

### InstantID 女（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_instantid_female_s31001 | 合格（边缘） | 62 | 候选 | 发顶贴边但脸完整；垂眼；过饱和海报化 |
| wai_instantid_female_s31002 | 合格 | 63 | 候选 | 脸完整、琵琶在；过饱和 |
| wai_instantid_female_s31003 | 合格 | 62 | 候选 | 远景全身、脸小但成形；琵琶在 |
| wai_instantid_female_s31004 | 合格 | 61 | 候选 | 远景全身、脸小但成形 |
| wai_instantid_female_s31005 | 合格 | 63 | 候选 | 脸干净；银白发、深蓝裙、琵琶在 |
| wai_instantid_female_s31006 | 合格 | 62 | 候选 | 双发髻；脸成形 |

### InstantID 男（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_instantid_male_s31001 | 合格 | 65 | 候选 | 红/粉发绺漂移（参考白挑染）；黑甲白袍在 |
| wai_instantid_male_s31002 | 合格 | 66 | 候选 | 脸成形；肩甲白袍在 |
| wai_instantid_male_s31003 | 合格（瑕疵） | 64 | 候选⚠ | **左上角「CAIL」样文字残影**（原图复核确认）；垂眼半闭，脸本身成形 |
| wai_instantid_male_s31004 | 合格（瑕疵） | 65 | 候选⚠ | **闭眼微笑**表情，请终审裁决 |
| wai_instantid_male_s31005 | 合格 | 65 | 候选 | 脸成形；黑甲在 |
| wai_instantid_male_s31006 | 合格 | 66 | 候选 | 脸成形；黑甲在 |

### PlusFaceID 女 / 男（候选 0 / 淘汰 12）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_plusfaceid_female_s31001–s31006 | 全部不合格 | 不可评 | **全部淘汰** | 全图高频条纹伪影+过曝，人物与服装被条纹淹没，脸不可正常评判；琵琶/深蓝裙不可辨 |
| wai_plusfaceid_male_s31001–s31006 | 全部不合格 | 不可评 | **全部淘汰** | 同款条纹崩坏；且发色整体反转为白/粉（参考黑发）、白袍肩甲全失 |

### PuLID 女（候选 6 / 淘汰 0）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_pulid_female_s31001 | 合格 | 67 | 候选 | 银灰发髻、红眼、深蓝裙在；头身比偏 Q |
| wai_pulid_female_s31002 | 合格 | 66 | 候选 | **粉发漂移**（参考银白）；红眼、琵琶在 |
| wai_pulid_female_s31003 | 合格 | 67 | 候选 | 银白发、繁复发饰；脸成形 |
| wai_pulid_female_s31004 | 合格 | 65 | 候选 | 远景全身、脸小但成形 |
| wai_pulid_female_s31005 | 合格 | 66 | 候选 | 粉白发漂移；琵琶在、脸成形 |
| wai_pulid_female_s31006 | 合格（瑕疵） | 65 | 候选⚠ | **琥珀/橙瞳**（参考红眼，原图复核确认）+ 手持圆物非琵琶，请终审重点裁决 |

### PuLID 男（候选 5 / 淘汰 1）
| 文件 | (b) 初筛 | (c) | 初筛 | 备注 |
|---|---|---|---|---|
| wai_pulid_male_s31001 | 合格 | 65 | 候选 | 脸成形、黑甲白袍在；双颊有红色条纹妆（备注） |
| wai_pulid_male_s31002 | 合格 | 66 | 候选 | 脸成形；黑甲在；眼色偏绿 |
| wai_pulid_male_s31003 | 不合格 | — | **淘汰** | 下巴横贯白色月牙状异物（原图复核确认）+ 面部大面积阴影、愁眉垂眼 |
| wai_pulid_male_s31004 | 合格（边缘） | 62 | 候选⚠ | 远景全身、脸小、**闭眼**，请终审裁决 |
| wai_pulid_male_s31005 | 合格（瑕疵） | 60 | 候选⚠ | **红发+粉袍**——发色服装全漂移；脸本身成形、单眼眨眼，请终审重点裁决 |
| wai_pulid_male_s31006 | 合格（瑕疵） | 64 | 候选⚠ | **龇牙咧嘴**表情；黑长发在、肩甲偏弱，请终审裁决 |

## 四、候选清单（35 张，交终审）

女（18）：wai_faceid_female_s31001 / s31002 / s31003 / s31004 / s31005 / s31006、wai_instantid_female_s31001 / s31002 / s31003 / s31004 / s31005 / s31006、wai_pulid_female_s31001 / s31002 / s31003 / s31004 / s31005 / s31006⚠
男（17）：wai_faceid_male_s31001 / s31002 / s31003 / s31004 / s31005⚠ / s31006、wai_instantid_male_s31001 / s31002 / s31003⚠ / s31004⚠ / s31005 / s31006、wai_pulid_male_s31001 / s31002 / s31004⚠ / s31005⚠ / s31006⚠

⚠ = 带瑕疵/存疑标记的候选，终审重点裁决（共 7 张）：
1. **wai_pulid_female_s31006** — 琥珀瞳（标准双红眼）+ 手持物非琵琶，身份锚点双失。
2. **wai_pulid_male_s31005** — 红发+粉袍，发色与服装标志全漂移，仅脸型成形。
3. **wai_instantid_male_s31003** — 左上角文字残影（生成伪影）+ 垂眼半闭。
4. **wai_faceid_male_s31005** — 闭眼，无睁眼可比。
5. **wai_instantid_male_s31004** — 闭眼微笑表情。
6. **wai_pulid_male_s31006** — 龇牙咧嘴表情，与角色气质冲突。
7. **wai_pulid_male_s31004** — 远景小脸 + 闭眼，双重边缘。

**给终审的三个整体提示：**
1. **画风是本批最大问题**：全批（除 PlusFaceID 崩坏组外）普遍粉紫/品红色偏、扁平动漫或过饱和海报化，与图1的暖色厚涂半写实明显不是同一质感。按「换主底模」门槛（脸与画风中位数须双双高 Animagine 最佳组 ≥10 分），肉眼看 (c) 并没有高过方案一——是否接受这个画风档位，请终审总判。
2. 身份漂移点位与前两批不同：女组这次发色基本守住银白（PuLID 两张粉发除外），漂移转到男组——FaceID 男挑染变青蓝色、InstantID 男出现红发绺、PuLID 男 s31005 整头红发。初筛按规则未以漂移淘汰，请终审定尺度。
3. (a) 仪器分与肉眼继续背离（PuLID 女三遍 0 检出但脸干净；InstantID 女仪器最高但画风最飘），请以肉眼为准。PlusFaceID 在 WAI 上与在 Pony 上同为整路失败、形态不同（条纹伪影 vs 纯噪声），属路线×底模不兼容的第二次实证，不是参数问题。

## 五、拼图联系表（48 张全量，按路线×性别分组，每格标全文件名）

- `comfyui-task-01-step2-wai-contact-faceid-female.png`
- `comfyui-task-01-step2-wai-contact-faceid-male.png`
- `comfyui-task-01-step2-wai-contact-instantid-female.png`
- `comfyui-task-01-step2-wai-contact-instantid-male.png`
- `comfyui-task-01-step2-wai-contact-plusfaceid-female.png`（0 候选，作为整路失败的证据图保留）
- `comfyui-task-01-step2-wai-contact-plusfaceid-male.png`（0 候选，同上）
- `comfyui-task-01-step2-wai-contact-pulid-female.png`
- `comfyui-task-01-step2-wai-contact-pulid-male.png`

（与本文件同目录；原图在 `outputs/step2_wai/`。本轮未复制 picks、未标看板 keep——等终审名单下达后执行。）
