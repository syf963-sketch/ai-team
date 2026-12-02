# Step 2 执行结果备忘（最小可跑规格 · 单人四臂）

执行：2026-12-02（Vancouver 上午），实例 63708568，ComfyUI http://localhost:18188，经 ~/workspace/scripts/vast-ssh.sh。
驱动：实例 /workspace/step2_driver.py；结果 /workspace/step2_results.json；评分 /workspace/step2_scores.json；日志 step2_run.log / step2_run2.log / step2_run3.log。

## 生成结果：48/48 成功
- 四臂 × 两人 × 种子 31001–31006：faceid 12/12、plusfaceid 12/12、pulid 12/12、instantid 12/12。
- 输出：实例 /workspace/ComfyUI/output/step2/，每张 1.17–1.51 MB；已同步本地 files/outputs/（平铺）。
- 冻结参数：animagine-xl-4.0-opt、1216×832、euler_ancestral、CFG 5.0、28 步、CLIP Skip 2、身份权重 0.75、风格权重 0.50（每臂都带 Fig1 风格链 weight_type="style transfer"）。
- 参考图（上实例 input/）：ref_style.png 2,484,617 B（图1 风格锚）、ref_female.png 2,043,544 B（98001046.png，实际看图确认为女角）、ref_male.png 1,358,967 B（8eda…2310.png，实际看图确认为男角）。图4 benchmark 未上实例。

## Step 1 部署缺陷（Step 2 中发现并修复）
1. models/ipadapter/ 目录从未创建，§3.1 四个权重下载全部失败缺失：ip-adapter-plus_sdxl_vit-h.safetensors (847,517,512 B)、ip-adapter-faceid-plusv2_sdxl.bin (1,487,555,181 B)、ip-adapter_pulid_sdxl_fp16.safetensors (791,372,856 B)、InstantID ip-adapter.bin (1,691,134,141 B)。已补下载，SHA256 全部与规格 §3.1 一致；PuLID/InstantID 各自目录加了符号链接。
2. 根源 bug：Step 1 的 setup 把 ComfyUI 的 python 解析成了 /venv/main/bin/tclsh8.6（Tcl shell），所有 pip 安装静默失效：insightface sdist 下载失败（哈希校验 FAILED、文件缺失），节点依赖从未装上 → PuLID / InstantID / Impact-Pack / controlnet_aux 四个节点包 IMPORT FAILED。用真正的 /venv/main/bin/python 修复：insightface 0.7.3 从 sdist 安装（SHA256 与规格一致 f191f719…668ddf7）、opencv（cv2 5.1.0）、facexlib、ftfy、timm、piexif、dill、segment-anything。重启后零 IMPORT FAILED。
3. insightface 模型布局：antelopev2 zip 解压多套一层目录，两个根（/root/.insightface 与 ComfyUI/models/insightface）都已拍平；buffalo_l 两处都放了。
4. onnxruntime CUDA provider 不可用（ORT 1.20 是 CUDA 12 构建、机器是 CUDA 13，缺 libcublasLt.so.12）→ 所有 FaceAnalysis 用 CPU provider（参考图检测正常：男 0.853、女 0.771）。
5. PuLID 的 EVA-CLIP 需要 xformers 注意力，缺 mslk：已从 PyTorch cu130 官方索引装上匹配构建，实测 memory_efficient_attention 可在 GPU 执行。

## 偏差（如实记录）
- onnxruntime-gpu 规格钉 1.20.1 在 PyPI 不存在（只有 1.20.0 → 1.20.2），装了 1.20.2。
- 规格 §2 的 torch==2.6.0+cu124 未装、也不能装：Blackwell 5070 Ti 需 cu128+；保留模板自带 torch 2.10.0+cu130（可跑），重建环境会弄坏正在工作的 ComfyUI。
- opencv 未强装规格的 4.10.0.84 pin（现 5.1.0 可用）；FaceID LoRA 强度规格未钉，用 1.0（节点默认 0.6）。

## 首轮错误（修复后重跑成功，原文存于 step2_run.log）
- PuLID 首轮 12/12 失败于 PulidInsightFaceLoader：AssertionError（insightface 模型嵌套布局）。
- InstantID 首轮 7 张失败于 InstantIDFaceAnalysis：AssertionError，同根源（例 prompt_id 9a7357f2-efbb-4bd2-b0d2-892e00b08cf2）。
- PuLID 第二轮 12/12 失败于 ApplyPulid：AttributeError "xformers.ops.memory_efficient_attention and the related symbols are unavailable because mslk could not be imported: No module named 'mslk'"（例 prompt_id 4b6ad2b0-2b30-4a2a-98e1-52b2ade3bbb6）。

## 机器评分（antelopev2 余弦 ×100，CPU；仅记录、按既定规则不作门槛）
| 臂 | 女 中位数 | 女 检出/未检出 | 男 中位数 | 男 检出/未检出 |
|---|---|---|---|---|
| faceid | 6.9 | 3/3 | 23.2 | 2/4 |
| plusfaceid | 10.4 | 1/5 | —（0 检出） | 0/6 |
| pulid | —（0 检出） | 0/6 | —（0 检出） | 0/6 |
| instantid | 25.6 | 5/1 | 12.7 | 2/4 |

- 未检出共 28/48。检测器对风格化动漫脸不可靠：pulid_female_s31001 人眼看是清晰正脸，检测器仍漏检——漏检≠图坏。
- 可测中位数全部 <70：若只按机器分，规格停机条件 2 形式上触发；但按项目既定规则机器分只记录、验收靠人眼中位数评分，故未据此停机，交人工评分定夺。

## 人眼抽查（种子 31001）
- pulid 女：完整连贯，白发红眼琵琶宫殿齐全，脸偏通用动漫脸，与参考女角相似度弱-中；画风比 Fig1 更亮更平。
- plusfaceid 男：白袍黑饰齐全，但脸半阴影、眼不可读，对比过重。
- instantid 女：服饰琵琶精细，但取景把脸裁掉上半（构图缺陷）。
- faceid 女：四张里构图最接近参考女角（发髻红饰、红眼、琵琶），画风偏平。
- 四张均无肥胖/变形/歪眼等硬伤。

## Step 3 建议（未执行，按指令停在 Step 2）
- 不要按机器分选臂（检测失败率太高、分数不可信）。
- 先对 48 张做人眼中位数评分再选臂；抽查观感：InstantID 检出率与女角机器分最高但有裁脸样本，FaceID 构图最稳。
- 若人眼评分也全臂不达标，按既定规则走"换栈或停"，不要降线。
