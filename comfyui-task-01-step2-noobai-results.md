# Step 2 执行结果备忘（方案四 · NoobAI-XL v1.1 Eps-pred 单人四臂）

执行：2026-12-02（Vancouver 上午），实例 63708568，ComfyUI http://localhost:18188，经 ~/workspace/scripts/vast-ssh.sh。
配套文件：初筛与量测原文 `comfyui-task-01-step2-noobai-prescreen.md`；拼图联系表 `comfyui-task-01-step2-noobai-contact-{faceid,plusfaceid,instantid,pulid}-{female,male}.png`（8 张）。

## 生成结果：48/48 成功
- 底模：NoobAI-XL v1.1（Eps-pred）（`NoobAI-XL-v1.1.safetensors`，7,105,349,958 字节，SHA256 `6681e8e4…` 与 HF 主仓 LFS 一致；VAE 内置）。
- 四路线 × 男女 × 种子 31001–31006 = 48 张：faceid / plusfaceid / instantid / pulid，每组 6 张。
- 尺寸 1216×832；参数：官方前缀（masterpiece…safe）+ 自然语言单人提示词、官方负向原样（含防毛皮词）、CFG 5.5、Euler a 28 步、CLIP skip 2、身份 0.75 / 风格 0.50 与前臂镜像。第一张出图 2026-12-02 16:55:40 UTC（noobai_faceid_female_s31001），最后一张 17:04:29 UTC。
- 输出：实例 /workspace/ComfyUI/output/step2_noobai/，已同步本地 files/outputs/step2_noobai/（48/48，全部有效 PNG），平均约 12 秒/张。

## 量测与初筛（2026-12-02）
- (a) 相似度量测：主测检出仅 4/48（8%），三遍合并 7/48——**四批中最低**；可测分数全部 ≤33；且有假阳性（PuLID 男 s31001 背面无脸图测出 13 分）。全文见 `comfyui-task-01-step2-noobai-prescreen.md`。
- 尺子局限（必须连同分数看）：buffalo_l/antelopev2 是真人脸模型，对动漫脸检出率低；本批过曝粉彩与竖条纹冲洗把面部特征大面积冲没，仪器对本批近乎全盲且偶有假阳性。(a) 只作记录，终审完全以肉眼为准。
- 工人初筛（只查硬伤：无脸、裁头、遮挡、变形、伪影）：淘汰 26 张，留候选 22 张（女 10 / 男 12）。
- **PlusFaceID × NoobAI 第三次整路崩坏**：12 张全废（女组过曝粉彩涂抹 + 横条纹伪影、男组纯粉彩斜纹水洗，零人物）——继 Pony（纯噪声）、WAI（条纹过曝）之后第三次实证，该组未进候选。
- **PuLID 在本底模近整路失效（新形态）**：全组竖条纹幽灵冲洗，女 6/6 脸溶解/糊脸全灭、男仅 s31002 一张侧脸可读入围——与它在 WAI 上脸最干净形成反转，PuLID 的可用性高度依赖底模。
- InstantID 切头病复发 3 张（女 s31001、s31004 脸出画；男 s31001 头全出画）——该病在 WAI 上曾痊愈。
- 本批通病（初筛已标注、交终审总判）：三病叠加——FaceID 高调过曝粉彩、InstantID 霓虹品红竖条海报化（四批中最艳）、PuLID 幽灵冲洗；画风离图1比 WAI 更远。

## 三方名单对账（工人初筛 / DeepSeek 初选 / Gemini 终审）
本批起审图链按用户定规走「DeepSeek 初选 → Gemini 终审」，工人初筛与 DeepSeek 初选两份名单独立产生后对账：

- **工人初筛：候选 22 张**（名单见 prescreen 文件第四节）。
- **DeepSeek 初选：候选 21 张**（对话 https://chat.deepseek.com/a/chat/s/8da49638-10ae-4a2a-993a-a076e24e991b ；其自报「27 张」系加总错误，逐组名单实为 21 张：女 FaceID 6、男 FaceID 6、女 InstantID 5、男 InstantID 3、女 PuLID 1、男 PuLID 0、PlusFaceID 男女均 0；另标存疑 3 张：女 InstantID s31005 霓虹背景、男 InstantID s31006 过曝白化、女 PuLID s31005 网格纹理）。
- **两份名单大体一致**：FaceID 男女均 6/6 全数入选、PlusFaceID 均 0、PuLID 男组近全灭，两边判断同向。
- **分歧点名（DeepSeek 放行、工人初筛淘汰，未进终审）**：
  - `noobai_instantid_female_s31001`：工人初筛判脸出画（画面顶部仅见下巴/颈，脸主体在框外）淘汰；DeepSeek 列入候选。
  - `noobai_pulid_female_s31005`：工人初筛判脸为空白线稿、五官不可读淘汰；DeepSeek 列入候选并标存疑（整图纵向网格纹理、脸发灰）。
  - 这两张按流程未送终审，终审裁决范围以工人初筛 22 张为准；分歧在此存档，如需复核可单独补送。
- 其余分歧（DeepSeek 比工人更严、淘汰了工人候选）：男 InstantID s31003（条纹糊成色块）、男 InstantID s31004（过曝条纹破坏脸部）、男 PuLID s31002（五官融化、横向错位色块）——其中男 PuLID s31002 与男 InstantID s31004 仍在终审范围内，终审裁决见下节。

## Gemini 终审结论（2026-12-02）
- 终审人：Gemini 网页版，Gemini 4 Neon，思考 High（开工前已核对模型选择器）。对话：https://gemini.google.com/app/19f9f3f8ae838d26
- 裁决范围：工人初筛候选 22 张逐张给保留/淘汰 + 理由，含 4 张存疑图重点裁决。
- **结果：保留 15 张，淘汰 7 张（全批 48 张最终存活 15 张，存活率 31.3%）。**

### 保留名单（15 张）
- 女 FaceID（6/6 全留）：`noobai_faceid_female_s31001`、`noobai_faceid_female_s31002`、`noobai_faceid_female_s31003`、`noobai_faceid_female_s31004`、`noobai_faceid_female_s31005`、`noobai_faceid_female_s31006`
- 女 InstantID（2/4）：`noobai_instantid_female_s31002`、`noobai_instantid_female_s31005`
- 男 FaceID（4/6）：`noobai_faceid_male_s31001`、`noobai_faceid_male_s31002`、`noobai_faceid_male_s31003`、`noobai_faceid_male_s31006`
- 男 InstantID（3/5）：`noobai_instantid_male_s31003`、`noobai_instantid_male_s31004`、`noobai_instantid_male_s31005`

### 终审淘汰（7 张，死因一句）
- `noobai_instantid_female_s31003`：人物占比过小、五官糊化且缺红眼与琵琶，背景大面积品红噪点竖条淹没主体。
- `noobai_instantid_female_s31006`：右侧手部明显畸变呈爪状、缺琵琶，背景霓虹青粉竖条与海报化色块严重破坏观感。
- `noobai_faceid_male_s31004`（存疑判杀）：眼白泛白失神叠加半闭眼，面容可读性塌陷，且缺黑色肩甲、男相偏弱。
- `noobai_faceid_male_s31005`：黑白长发与黑色肩甲两大核心特征全失，面部过曝发虚、气质偏幼偏中性。
- `noobai_instantid_male_s31002`（存疑判杀）：面部严重女性化呈明显少女相，服饰漂移为粉白无甲长裙，角色性别与设定双失。
- `noobai_instantid_male_s31006`：面部与体态明显女性化，服饰漂移为青蓝西幻女骑士盔甲裙，彻底偏离国风男主设定。
- `noobai_pulid_male_s31002`（存疑判杀）：重竖条纹幽灵冲洗贯穿头身，仅余惨白模糊侧脸且服饰全漂，不达基本成图底线，不为保路线留独苗。

（4 张存疑图裁决：男 InstantID s31004 勉强保留——眯眼半闭但五官未泛白崩坏，且长发、白袍、黑肩甲为本组最全；其余 3 张判杀，见上。）

终审后各路存活统计（总计 15/48）：女组 8/24（FaceID 6/6、InstantID 2/6、PuLID 0/6、PlusFaceID 0/6）；男组 7/24（FaceID 4/6、InstantID 3/6、PuLID 0/6、PlusFaceID 0/6）。

### 分组画风贴合度（对齐方案一 Animagine 最好组 78–80 基准）
| 组 | 画风分 | 总评一句 |
|---|---|---|
| 女 FaceID | 56 | 全批最高，古风衣袖意象尚在，但冷青/粉紫高光严重过曝、薄线稿粉彩涂抹，完全缺失暖光与厚涂笔触 |
| 男 FaceID | 49 | 过曝比女组更重，背景青粉/橙白彩虹光柱冲白，线条干瘪发虚，国风厚涂质感近乎归零 |
| 女 InstantID | 38 | 严重霓虹品红/青色竖条海报化，呈赛博故障噪点观感，部分服饰西化，与暖色国风背道而驰 |
| 男 InstantID | 36 | 大面积品红/紫青竖条纹与高对比海报化，服饰夹杂西幻盔甲感，画风污染极重 |
| 男 PuLID | 14 | 全组竖条纹幽灵冲洗，画面惨白发灰、结构溶蚀，无任何可用画风信号 |
| 女 PuLID | 11 | 全员重度竖条纹幽灵化，轮廓诡异失真，完全失去成图与风格语义 |
| 女 PlusFaceID | 0 | 纯过曝粉彩涂抹与横向扫描条纹，零人物、零场景，彻底崩坏废片 |
| 男 PlusFaceID | 0 | 纯粉白斜纹与色块噪点，零人物输出，彻底不可评分 |

### 总结论（两条 + 一条管线附带结论）
1. **不够格换主底模**：最高组（女 FaceID）画风仅 56 分，离换主门槛（Animagine 最好组 78–80 再高 10 分，即 88–90+）差 32 分以上，甚至比 Animagine 基准倒退超 20 分；主底模继续维持 Animagine。
2. **不值得进调整评估环，立即止损淘汰**：四条路线在同一管线下同时爆发强视觉故障（过曝粉彩、霓虹品红海报化、幽灵竖条纹、白屏斜纹），属底模推理特性与现有 SDXL 身份插件生态的底层冲突，非微调权重可收敛；且其原生画风上限（高饱和清透日系平涂）与暖色厚涂国风存在结构性断层，投入产出比为负。与 Pony、WAI 一并归档止损。
3. **附带管线结论**：PlusFaceID 已在 Pony、WAI、NoobAI 三个候选底模上连续 100% 整路崩坏（零人物）；后续再测其他非 Animagine 底模时可直接剔除 PlusFaceID 路线，节省约 25% 试错算力。

## 结论与去向
- 精选 **15 张**：已按终审名单在出图看板把原「初选入围」（candidate）改标「终审保留」（keep），终审淘汰 7 张改标「淘汰」（drop），其余 26 张维持初筛淘汰（drop）。
- 方案四的正式去留**待定案**：终审已给出止损建议，按流程还需 DeepSeek 拟案复核后正式定案；定案之前，本备忘不写「NoobAI 已淘汰」。
