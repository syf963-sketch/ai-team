# 方案一 Animagine 调整拟案 — Gemini 审核意见（调整评估环第二步）

- 审核人：Gemini（网页版 Gemini 4 Neon，思考 High）
- 日期：2026-12-02
- 对话：https://gemini.google.com/app/9393779d50d1081e
- 被审文件：comfyui-task-01-animagine-adjustment-draft-deepseek.md
- 总结论：**暂不放行，修订后执行**

## 总览

认可总判断：Animagine 值得做主线、淘汰 PlusFaceID、参数对齐官方方向对。

全局盲区：拟案只用 11–26 秒裸底图，浪费了用户定的 180 秒全流程上限中 150+ 秒余量，导致女组锁脸与双人小脸两个痛点没有工程解法。

## 逐条裁决

### 1. 2.1 路线取舍

- 核心问题：PuLID 精选 6/12 为四路线最高，不该雪藏；男 InstantID 4/6 切头不该留额度。
- 改法要点：停用 PlusFaceID + 男组 InstantID；女 InstantID 主 + PuLID 平行对照（FaceID 备选）；男 FaceID 主 + PuLID 补。

### 2. 2.2 权重

- 核心问题：女 InstantID 整体降权与「未锁死」现状矛盾；ApplyInstantID 的 ip_weight 与 cn_strength 本就分离。
- 改法要点：ip_weight 0.65–0.80，cn_strength 0.35–0.50，end_at 0.70–0.80；锁脸尾段交给 FaceDetailer 二阶段补。男 FaceID 0.60–0.70；PuLID 0.55–0.70。

### 3. 2.3 参数

- 核心问题：底图参数可过（CFG 4.5–5.0、Euler a、28 步；注意清理 Pony 的 score_9 等残余质量词，换 Animagine 官方标签）。缺的是全流程。
- 改法要点：三段式——底图约 20–26 秒 → 动漫脸 FaceDetailer 锁脸（动漫 YOLO 检测器如 face_yolov8m，denoise 0.35–0.45 挂角色嵌入，约 20–35 秒）→ 1.25×–1.5× 放大精修（denoise 0.25–0.35、15–20 步，约 40–60 秒）；总 90–130 秒/张，给双人留 ≥50 秒余量。

### 4. 2.4 构图修复

- 核心问题：Crop 会加重切头（根因是 IdentityNet 把竖版大头参考关键点按比例映射到横图），负面词对空间控制网权重极弱。
- 替代要点：放弃男 InstantID；女 InstantID 用 image_kps 构图参考图或 Pad 留白缩放 + cn_strength 0.35–0.50 + 景别词（upper body / cowboy shot / medium shot）。

### 5. 2.5 LoRA

- 核心问题：不训角色 LoRA 可过；画风 LoRA 不该无条件前置。
- 改法要点：画风 LoRA 降为条件触发（精修后画风 <80 才启用；须 Animagine 4.0/Illustrious 兼容体系；起始 0.25–0.35，脸漂回退 0.15–0.20）；增设备选 IPAdapter-Style 0.25–0.35 锚画风参考图。另指出拟案笔误：测 0.3、回退也写 0.3。

### 6. 执行顺序

- 核心问题：原顺序先加 LoRA 再扫锁脸权重，变量倒挂；判过线 ≥15/48 低于剔除废路线后的真实旧基线 15/36≈41.7%，等于允许倒退。
- 改法要点（总盘仍 48 张）：第一步底图对齐+淘汰赛 24 张（女 InstantID/女 PuLID/男 FaceID/男 PuLID 各 6；判过 切头≤1/6、画风≥75、每性别选 1 主线）→ 第二步全流程闭环 12 张（判过 全程≤180 秒目标≤130、女组锁脸肉眼明显收紧、画风不掉分）→ 第三步条件补短板 12 张（锁脸不够扫 FaceDetailer 幅度×ip_weight；画风<80 测兼容 LoRA/IPAdapter-Style）。总验收上调 ≥22/48（≥45%）；裁决用统一人工视觉量表，逐张记录三段耗时。

### 7. 双人时机

- 核心问题：同意暂缓，但须排在第二步全流程闭环之后（无 FaceDetailer 时双人小脸必崩）；底图禁混挂双路线（串脸/抢构图风险）。
- 改法要点：隔离式架构——OpenPose+区域提示词底图（约 25 秒）→ 动漫检测器分框、男女脸各自独立 FaceDetailer 锁脸（约 50–60 秒）→ 全图轻度精修（约 40–50 秒），全程 115–140 秒；判过加硬线：零串脸/零服饰互串、全程 ≤180 秒。

## 放行条件

DeepSeek 确认补齐三段式全流程、弃男 InstantID 保 PuLID、按「底图对齐→全流程锁脸→条件补画风→隔离式双人」推进、总验收 ≥22/48，修订稿即可直接放行执行。对接已于 2026-12-02 发回 DeepSeek。
