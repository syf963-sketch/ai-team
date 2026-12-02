# Step 2 执行结果备忘（方案三 · WAI-Illustrious v16.0 单人四臂）

执行：2026-12-02（Vancouver 上午），实例 63708568，ComfyUI http://localhost:18188，经 ~/workspace/scripts/vast-ssh.sh。
配套文件：初筛与量测原文 `comfyui-task-01-step2-wai-prescreen.md`；拼图联系表 `comfyui-task-01-step2-wai-contact-{faceid,plusfaceid,instantid,pulid}-{female,male}.png`（8 张）。

## 生成结果：48/48 成功
- 底模：WAI-Illustrious v16.0（`waiIllustriousSDXL_v160.safetensors`，SHA256 `a5f58eb1c33616c4f06bca55af39876a7b817913cd829caa8acb111b770c85cc`，与要求值逐字一致；VAE 内置，配套只有底模一项增量）。
- 四路线 × 男女 × 种子 31001–31006 = 48 张：faceid / plusfaceid / instantid / pulid，每组 6 张。
- 尺寸 1216×832；参数：CFG 6、Euler a 25 步、CLIP skip 2、Illustrious 方言提示词、身份 0.75 / 风格 0.5 与前臂镜像。第一张出图 2026-12-02 16:40:55 UTC（wai_faceid_female_s31001）。
- 输出：实例 /workspace/ComfyUI/output/step2_wai/，已同步本地 files/outputs/step2_wai/（48/48，全部有效 PNG），平均约 11.3 秒/张。

## 量测与初筛（2026-12-02，审图岗机械量测 + 硬伤初筛）
- (a) 相似度量测：主测检出 11/48（23%），三遍合并 15/48；可测分数全部 ≤50，最高一组仍是 InstantID 女（主测均值 44、最高 50）；PuLID 女三遍 0 检出但肉眼脸干净。全文见 `comfyui-task-01-step2-wai-prescreen.md`。
- 尺子局限（必须连同分数看）：buffalo_l/antelopev2 是真人脸模型，对动漫脸检出率低且与肉眼严重背离——与前两批同一问题。(a) 只作记录，终审不以仪器分为准。
- 初筛（只查硬伤：无脸、裁头、遮挡、变形、伪影）：淘汰 13 张，留候选 35 张（女 18 / 男 17）。
- **PlusFaceID × WAI 整路崩坏**：12 张全图高频条纹伪影 + 过曝（男组另伴发色反转、肩甲消失）——与 Pony 上的纯噪声同为路线×底模不兼容，第二次实证，该组未进候选。
- 其余 1 张初筛淘汰：`wai_pulid_male_s31003`（下巴横贯白色月牙状伪影 + 面部大面积阴影）。
- 本批通病（初筛已标注、交终审总判）：全批粉紫色偏、扁平/过饱和海报化，与图1暖色厚涂差距明显；漂移点位转到男组挑染（FaceID 青蓝挑染、InstantID 红发绺）。

## Gemini 终审结论（2026-12-02）
- 终审人：Gemini 网页版，Gemini 4 Neon，思考 High（开工前已核对模型选择器）。对话：https://gemini.google.com/app/db3babc47fc5315e
- 裁决范围：初筛候选 35 张逐张给入选/淘汰 + 理由；PlusFaceID 12 张终审确认条纹伪影 + 过曝，**整路淘汰维持**。
- **结果：入选 20 张，淘汰 15 张；7 张存疑图全部判杀。**

### 入选名单（20 张）
- 女 FaceID（4/6）：`wai_faceid_female_s31001`、`wai_faceid_female_s31003`、`wai_faceid_female_s31005`、`wai_faceid_female_s31006`
- 男 FaceID（4/6）：`wai_faceid_male_s31002`、`wai_faceid_male_s31003`、`wai_faceid_male_s31004`、`wai_faceid_male_s31006`
- 女 InstantID（4/6）：`wai_instantid_female_s31001`、`wai_instantid_female_s31003`、`wai_instantid_female_s31005`、`wai_instantid_female_s31006`
- 男 InstantID（4/6）：`wai_instantid_male_s31001`、`wai_instantid_male_s31002`、`wai_instantid_male_s31005`、`wai_instantid_male_s31006`
- 女 PuLID（2/6）：`wai_pulid_female_s31002`、`wai_pulid_female_s31005`
- 男 PuLID（2/5）：`wai_pulid_male_s31001`、`wai_pulid_male_s31002`

### 终审淘汰（15 张，死因一句）
- `wai_faceid_female_s31002`：琵琶残缺。`wai_faceid_female_s31004`：面部过曝。
- `wai_faceid_male_s31001`：丢失长发。`wai_faceid_male_s31005`：闭眼（存疑判杀，见下）。
- `wai_instantid_female_s31002`：头部截断。`wai_instantid_female_s31004`：远景糊脸。
- `wai_instantid_male_s31003`、`wai_instantid_male_s31004`：存疑判杀（见下）。
- `wai_pulid_female_s31001`：过曝糊脸。`wai_pulid_female_s31003`：琵琶失真且失红眼。`wai_pulid_female_s31004`：远景白袍失琵琶。`wai_pulid_female_s31006`：存疑判杀（见下）。
- `wai_pulid_male_s31004`、`wai_pulid_male_s31005`、`wai_pulid_male_s31006`：存疑判杀（见下）。

### 7 张存疑图逐张裁决（全部判杀）
1. `wai_pulid_female_s31006`：杀 — 琥珀瞳且手持圆形杂物，红眼与琵琶两项核心特征同时丢失。
2. `wai_pulid_male_s31005`：杀 — 红发粉袍导致发色与服装整项漂移，彻底偏离角色设定。
3. `wai_instantid_male_s31003`：杀 — 左上角存在明显文字残影属硬伤，且人物半闭眼、面部发白。
4. `wai_faceid_male_s31005`：杀 — 双眼紧闭无法核验瞳色眼神，叠加面部过曝。
5. `wai_instantid_male_s31004`：杀 — 闭眼状态缺失眼神校验，且景别偏远、紫红过曝。
6. `wai_pulid_male_s31006`：杀 — 龇牙咧嘴表情崩坏违和，且远景小脸、肩甲单侧缺失。
7. `wai_pulid_male_s31004`：杀 — 远景小脸糊脸叠加闭眼，面部质量不达标。

### 分组画风贴合度（对齐方案一 Animagine 最好组 78–80 基准）
| 组 | 画风分 | 总评一句 |
|---|---|---|
| 女 FaceID | 56 | 人物特征与脸型相对稳健，但整体粉紫泛白过曝、偏日系平涂 |
| 男 FaceID | 54 | 五官尚稳但全员肩甲漂移为浅灰，高光泛白且缺乏暖色厚涂质感 |
| 女 InstantID | 50 | 荧光紫红过饱和、描边生硬，强反差海报感明显偏离目标国风 |
| 男 InstantID | 52 | 黑肩甲还原度最佳，但霓虹紫蓝光污染与扁平海报感依然严重 |
| 女 PuLID | 46 | 强红粉过曝叠加幼态化漂移，服装道具与画风稳定性双双失守 |
| 男 PuLID | 45 | 赛博粉紫高反差叠加杂色伪影，整组可用率与画风贴合度垫底 |

（注：终审只给出了画风贴合度一项分数，未单独列「脸」一项的中位数分数；结论以画风差距已足够定案为据。）

### 总结论（两条）
1. **不够格换主底模**：换主门槛是脸与画风双项中位数高出 Animagine 最好组 10 分以上；本批画风仅 45–56 分，远低于 Animagine 的 78–80 分基准，主底模继续维持 Animagine。
2. **不值得进调整评估环，建议直接止损淘汰**：粉紫过饱和、高光过曝与扁平海报感是贯穿全路线的底模先验画风错配，叠加 PlusFaceID 整路崩坏与 PuLID 严重漂移，后续调参边际收益极低。

## 结论与去向
- 精选 **20 张**：已按终审名单在出图看板标「终审保留」（keep），其余 28 张标「淘汰」（drop）。
- 方案三的正式去留**待定案**：终审已给出止损建议，按流程还需 DeepSeek 拟案复核后正式定案；定案之前，本备忘不写「WAI 已淘汰」。

## 终局（2026-12-02）

- **DeepSeek 拟案：不救**（对话 https://chat.deepseek.com/a/chat/s/7af086a2-3594-446e-aaa2-d94292f616b8）。要点：
  - 画风差距是量级性的：WAI 最好组 56 分 vs 方案一 Animagine 78–80 分，离换主门槛反向差 30 多分，不是调参能追的档位差。
  - PlusFaceID 第二次整路崩坏，完成了「路线×底模不兼容」的跨底模实证（Pony 噪点、WAI 条纹伪影+过曝），属架构级问题。
  - PuLID 的身份信号被 WAI 的强审美先验吞噬（红发粉袍、幼态化），加 LoRA 只会加剧冲突，无帕累托改进点。
  - 四条路线画风全在 45–56 分不及格区间，是底模上限问题，不是路线取舍问题。
  - 20 张入选属「能用但画风全错」，对暖色厚涂国风目标等于零产出，继续投入是沉没成本。
- **Gemini 终审：不值得救、建议直接止损淘汰**（结论见上节）。
- **定案**：拟案与终审两方一致，命中调整评估环的终局出口——**方案三 WAI 正式否决出局**（2026-12-02），不再调整、不再出图，不进 Antigravity 仲裁。20 张入选图保留在出图看板（终审保留）存档。
