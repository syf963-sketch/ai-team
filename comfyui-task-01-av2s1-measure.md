# 方案一 Animagine v2 第一步 — buffalo_l 量测汇总

- 日期：2026-12-02
- 对象：`outputs/step2_animagine_v2_s1/` 共 24 张（av2_ 前缀）
- 口径：与前几批相同——insightface buffalo_l，det_size 640 与 1024 两遍；任一遍检出即记检出，相似度分数（与对应性别参考图余弦相似度 ×100）取两遍高值。原始结果在实例 `/workspace/sim_results_av2s1_buffalo_l_640.json`、`/workspace/sim_results_av2s1_buffalo_l_1024.json`。

## 汇总（各组检出数 / 最高分）

| 组 | 检出 | 最高分 |
|---|---|---|
| 女 InstantID | 5/6 | 46 |
| 女 PuLID | 0/6 | —（无检出） |
| 男 FaceID | 4/6 | 38 |
| 男 PuLID | 1/6 | 32 |
| **全批** | **10/24** | **46** |

## 注明

buffalo_l 是真人脸模型，对动漫脸检出率历来很低（前几批同样大面积检不出，女 PuLID 整组 0 检出在 WAI 批也出现过、当时肉眼脸是干净的）。本表数字**仅作机械参考，不代表脸的好坏**，不能据此淘汰或入选；视觉初选由 DeepSeek 做，终审由 Gemini 做。
