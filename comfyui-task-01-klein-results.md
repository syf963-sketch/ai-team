# FLUX.2 Klein 4B 第一轮测试 — 终审结果备忘

- 初选方：DeepSeek（25/36 入选 candidate）
- 初选备忘：comfyui-task-01-klein-prescreen.md
- 初选对话：https://chat.deepseek.com/a/chat/s/24a31573-2d2e-420e-9550-e8b270c8503c
- 终审方：Gemini（终审留用 19/36）
- 终审对话：https://gemini.google.com/app/fc8ecdd28234f039
- 文件名以 `outputs/flux2_klein_t1/` 实际文件名为准。

## 画风分（Gemini 终审）

| 组别 | 画风分 |
|---|---:|
| B 女 | 76 |
| A 女 | 75 |
| A 男 | 72 |
| B 男 | 72 |
| C 组 | 62 |

## 初选 / 终审名单对照

### A 女

初选（6）：
- klein_A_female_s31001_00001_.png
- klein_A_female_s31001_00002_.png
- klein_A_female_s31002_00002_.png
- klein_A_female_s31003_00001_.png
- klein_A_female_s31003_00002_.png
- klein_A_female_s31004_00002_.png

终审留用（5）：
- klein_A_female_s31001_00001_.png
- klein_A_female_s31001_00002_.png
- klein_A_female_s31002_00001_.png
- klein_A_female_s31003_00002_.png
- klein_A_female_s31004_00001_.png

### A 男

初选（6）：
- klein_A_male_s31001_00001_.png
- klein_A_male_s31001_00002_.png
- klein_A_male_s31002_00002_.png
- klein_A_male_s31003_00001_.png
- klein_A_male_s31003_00002_.png
- klein_A_male_s31004_00002_.png

终审留用（4）：
- klein_A_male_s31001_00001_.png
- klein_A_male_s31002_00001_.png
- klein_A_male_s31003_00001_.png
- klein_A_male_s31004_00002_.png

### B 女

初选（6）：
- klein_B_female_s31001_00001_.png
- klein_B_female_s31001_00002_.png
- klein_B_female_s31002_00001_.png
- klein_B_female_s31002_00002_.png
- klein_B_female_s31003_00001_.png
- klein_B_female_s31003_00002_.png

终审留用（6）：
- klein_B_female_s31001_00001_.png
- klein_B_female_s31001_00002_.png
- klein_B_female_s31002_00001_.png
- klein_B_female_s31002_00002_.png
- klein_B_female_s31003_00002_.png
- klein_B_female_s31004_00001_.png

### B 男

初选（6）：
- klein_B_male_s31001_00001_.png
- klein_B_male_s31001_00002_.png
- klein_B_male_s31002_00002_.png
- klein_B_male_s31003_00001_.png
- klein_B_male_s31003_00002_.png
- klein_B_male_s31004_00001_.png

终审留用（4，与 A 男名单相同）：
- klein_B_male_s31001_00001_.png
- klein_B_male_s31002_00001_.png
- klein_B_male_s31003_00001_.png
- klein_B_male_s31004_00002_.png

### C 组

初选（1）：
- klein_C_female_s31001_00001_.png

终审留用（0/4）：无。

## 主线裁决

- Klein 最佳组画风分 76，未达到换主线门槛 88–90。
- 主线 Animagine 不动。
- Klein 留作备选：原生锁脸稳、量测 36/36 全检出、出图约 5.7 秒/张，为本轮最快。

## 正确用法与待排查项

- 正确用法是 A 组。
- B 组与 A 组约 95% 同源，图1风格参考疑似未生效。
- B 组停用待排查；在查清风格参考链路前，不再按 B 组口径出图。

## 调整评估环记录

- **拟案（DeepSeek）**：『不值得调整、备选封存』（对话标题「Klein 4B 不值得调整」）。要点：B 组图1风格参考未生效属实，但修复最乐观仅 +3–5 分，冲不到 85，更够不着 88–90 的换主线门槛，不值得再烧一轮测试。
- **审核（Gemini）**：『同意拟案』（对话 https://gemini.google.com/app/db090a209d8fd054 ）。理由：12–14 分的差距是风格底座差距，无法靠推理期拉高参考权重补齐。
- **结论**：拟案与审核一致，无需 Antigravity 仲裁。Klein 正式以备选身份封存，主线 Animagine 不动。
