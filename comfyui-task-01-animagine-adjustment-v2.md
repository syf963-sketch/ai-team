# 方案一 Animagine 调整方案 v2（定稿）

## 元信息

- 性质：调整评估环产出——拟案方与审核方对接达成一致，**放行执行**。
- 拟案：DeepSeek；审核：Gemini（网页版 Gemini 4 Neon，思考 High）。
- 定稿日期：2026-12-02，两方对接达成一致。
- 对话留档：
  - DeepSeek（拟案 + 对接）：https://chat.deepseek.com/a/chat/s/7af086a2-3594-446e-aaa2-d94292f616b8
  - Gemini（审核）：https://gemini.google.com/app/9393779d50d1081e
- 源文件：
  - v1 拟案：`comfyui-task-01-animagine-adjustment-draft-deepseek.md`
  - 审核意见：`comfyui-task-01-animagine-adjustment-review-gemini.md`
- 本文件为执行定稿；与 v1 / 审核意见冲突处，以本文件为准。

## 定稿参数

### 底图

- CFG 4.5–5.0、采样器 Euler a、步数 28、尺寸 1216×832（锁定）。
- 提示词用 Animagine 官方质量标签体系；清理 Pony 时代残余词（如 score_9 等）。

### 三段式全流程（90–130 秒/张，上限 180 秒）

| 段 | 内容 | 耗时 |
|---|---|---|
| 一 | 底图生成（参数如上） | 20–26s |
| 二 | 动漫脸 FaceDetailer 锁脸：face_yolov8m 动漫检测器框脸（不用真人脸检测器）；局部重绘 denoise 女 0.40–0.45 / 男 0.35–0.40（DeepSeek 补的执行细则，在 Gemini 给的 0.35–0.45 区间内），挂目标角色锁脸嵌入 | 20–35s |
| 三 | 放大精修：1.25×–1.5×，denoise 0.25–0.35，15–20 步 | 40–60s |

## 路线定稿

- **停用**：PlusFaceID（画风漂移，整组弃）、男组 InstantID（切头 4/6，不再抢救）。
- **女组**：InstantID 主力 + PuLID 平行对照；FaceID 备选。
- **男组**：FaceID 主力 + PuLID 补位。
- 权重：
  - 女 InstantID：ip_weight 0.65–0.80 / cn_strength 0.35–0.50 / end_at 0.70–0.80（锁脸与构图拆开调，不整体降权）。
  - 男 FaceID：0.60–0.70。
  - PuLID：0.55–0.70。

## 构图（女 InstantID 输入端修）

- 独立 image_kps 管「脸放哪」、身份图管「脸像谁」，两路分开喂。
- 第一步女 InstantID 6 张做 A/B 对照：3 张用独立 image_kps、3 张用 Pad 留白缩放（DeepSeek 补的执行细则），哪种构图稳用哪种。
- 配景别词：upper body / cowboy shot / medium shot。
- 不用 resize_type=Crop（会加重切头）。

## 画风补丁（条件触发）

- 仅当三段式精修后画风贴合度仍 <80 才启用，二选一：
  - 厚涂国风 LoRA：须 Animagine 4.0 / Illustrious 兼容体系训练，权重 0.25–0.35；脸漂回退 0.15–0.20 或弃用。
  - IPAdapter-Style：权重 0.25–0.35，直接锚图1画风参考。
- 不训角色 LoRA。

## 执行三步（总盘 48 张）

1. **第一步·淘汰赛 24 张**：女 InstantID、女 PuLID、男 FaceID、男 PuLID 各 6 张（底图参数对齐 + 构图 A/B）。
   - 判过：切头率 ≤1/6、画风 ≥75、无整组废弃；每性别选出 1 条主线进第二步。
2. **第二步·全流程闭环 12 张**：男女主线各 6 张，跑通三段式全流程。
   - 判过：全程 ≤180 秒/张（目标 ≤130 秒）、女组锁脸肉眼明显收紧、画风不掉分。
3. **第三步·条件补短板 12 张**（按第二步结果二选一）：
   - 锁脸仍不够 → 扫 FaceDetailer 重绘幅度 × ip_weight 组合；
   - 画风 <80 → 测兼容 LoRA / IPAdapter-Style。

- **总验收**：精选 ≥22/48（≥45%）；裁决用统一人工视觉量表（真人脸尺子不可靠，不作判据）；逐张记录三段耗时。

## 双人测试（第二步之后）

- 隔离式架构：OpenPose + 区域提示词底图定站位/服饰 → 动漫检测器分框、男女脸各自独立 FaceDetailer 锁脸 → 全图轻度精修。全程约 115–140 秒/张。
- 首批 12 张。判过在原标准上加两条硬线：**零串脸 / 零服饰互串**、**全程 ≤180 秒/张**。

## 执行排队

- NoobAI 批次完成后，机器下一棒**先跑本方案第一步 24 张淘汰赛**，再继续 FLUX.2 Klein / FLUX.1（用户定的方案一优先）。
