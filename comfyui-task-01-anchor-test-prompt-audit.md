# 新底版验证图提示词核查（2026-12-03，只查未重跑）

核查对象：`outputs/qwen21_anchor_test/qwen21_anchor_s31011_00001_.png`（人脸数 1，女主缺席）
证据来源：该 PNG 嵌入元数据（ComfyUI prompt 全文）、本轮台账 `comfyui-task-01-anchor-test-results.md`、基线 `qwen-dual-workflow.json`（自保留图元数据提取的冻结双人工作流）。

## 本轮实际提示词全文（元数据原样）
An adult woman, in a grand palace interior, a magnificent golden palace hall with towering ornate pillars, warm lantern glow, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, thick paint, together in the same scene with an adult man with long black hair with white streaks and a stern expression, wearing a white robe with black shoulder armour and gold tassels and a black belt, standing in a calm confident pose, in a grand palace interior, a magnificent golden palace hall with towering ornate pillars, warm lantern glow, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, thick paint, 18+

## 基线提示词全文（qwen-dual-workflow.json 节点 4 原样）
An adult woman with long white silver hair tied in a bun and red eyes, holding a pipa Chinese lute, wearing a dark blue dress with sheer white sleeves and gold jewellery, standing with a gentle expression, in a bright palace hall, warm lighting on skin and fabric, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, thick paint, together in the same scene with an adult man with long black hair with white streaks and a stern expression, wearing a white robe with black shoulder armour and gold tassels and a black belt, standing in a calm confident pose, in a bright palace hall, warm lighting on skin and fabric, teal and gold temple palace hall, ornate pillars, warm lantern glow, detailed hair, detailed fabric and gold jewellery, cinematic composition, clean painterly anime illustration, high-quality Chinese fantasy style, soft warm light, thick paint, 18+

## 逐项对照

| 项 | 基线（冻结工作流） | 本轮 | 判定 |
|---|---|---|---|
| 女段 | 完整描述：白银发髻、红眼、抱琵琶、深蓝裙白纱袖金饰、温柔表情（约 40 词） | 仅 "An adult woman,"（3 词），发/眼/琵琶/服装/表情全删 | **重大差异·头号嫌疑** |
| 男段 | 锁定原文 | 与基线逐字一致 | 无差异 |
| 人数明写 | 无数字人数词，靠两段人物描述＋"together in the same scene with an adult man" | 同样无数字人数词，同句保留 | 无差异（但女段被掏空后该句的女方锚点大幅变弱） |
| 场景段 | bright palace hall 一套场景词，出现 2 次（女段后、男段后） | grand palace interior 新场景词，同样出现 2 次，篇幅更长 | 有差异：场景词总量约 70 词 vs 女段 3 词，权重严重失衡（基线女段与男段权重相当） |
| "18+" | 1 次（末尾） | 1 次（末尾） | 无差异 |
| 参考顺序/槽位 | image_1=ref_female.png、image_2=ref_male.png、image_3=ref_style.png | image_1=ref_female.png、image_2=ref_male.png、image_3=ref_style_anchor_v1.png | 顺序未变；风格槽确实换入新底版（MD5 0a04ffc5…与本地底版一致；原 ref_style.png 未动，MD5 157717ec…前后一致） |
| 风格参考图源文件 | ref_style.png 1536×1024 | 新底版 2528×1686（同为 3:2） | 次要差异：源图边长约 1.65 倍；TextEncode resolution 参数两边同为 1024，编码处理口径未变 |
| 模型/编码器/VAE | Q6_K / 官方 qwen3vl_8b_bf16 / qwen_image_2.1_vae | 同 | 无差异 |
| seed/步数/CFG/采样器 | 31011 / 25 / 1.0 / euler·simple·denoise 1.0 | 同 | 无差异 |
| 尺寸/负面/LoRA | 1216×832 / 空 / 无 | 同 | 无差异 |

## 口径矛盾（附带发现）
本轮台账与阶段结果卡把女段写作极简 "An adult woman," 并称之为配方口径，但冻结工作流 JSON（保留图元数据原文）的女段是完整描述。极简口径实际出自 nofem 测试 A 组，本轮执行时套用了 A 组口径而非冻结工作流原文。此矛盾是本轮女段被删减的直接来源。
