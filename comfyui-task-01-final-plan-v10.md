# ComfyUI Task 01 计划 v10（全文重写版）

**文档状态**：全文重写（针对 Gate 1 对 v9 的 KILL 审稿意见及 Gate 2 对 v8 的历史否决项，按 P0 → P1 → P2 顺序彻底重构，非补丁版）  
**核心基调**：方向优先于配额；先测量再决策；证据诚实；环境版本、采样参数、D2 掩码规则、个体拆分统计与伪代码全链路闭合  
**执行纪律**：本阶段仅为计划文档定稿，不租赁算力、不下载模型、不生成图像。

---

## 0 目标、成功标准与方向优先原则

### 0.1 任务目标
在 ComfyUI + SDXL / Illustrious 动漫厚涂体系下，验证并交付一套可稳定运行的**双人角色同框生成与身份隔离工作流**：
1. 严格锁定图 1 的动漫厚涂画风与画面质感。
2. 永久锁定图 2 的男模角色身份。
3. 支持在不训练女模 LoRA、不建立女模固定图池的前提下，通过单张参考图插件链路（IPAdapter / FaceID / PuLID / InstantID）动态切换图 3 的任意女模角色。
4. 消除双人同框时的脸部特征串位、画风漂移与人体几何变形。

### 0.2 量化成功标准（硬底线与个体拆分铁律）
所有进入验收的候选工作流必须在标准评测集上同时满足以下四维指标与视觉保底铁律，且**所有身份类指标（M / F）一律按角色个体独立拆分统计，严禁跨个体合并平均或合并求中位数掩盖单人缺陷**：

| 维度代码 | 指标名称 | 量化硬底线 | 计算口径（按个体严格拆分） |
| :--- | :--- | :--- | :--- |
| **M** | 男模脸部相似度 | 中位数 ≥ 80（满分 100） | 10 图集取升序第 5、6 名均值；5 图个体集取升序第 3 名 |
| **F** | 女模脸部相似度 | 每位女模个体中位数分别 ≥ 80（满分 100） | 原女 10 图取升序第 5、6 名均值；换女每位新女模 5 图分别取升序第 3 名 |
| **S** | 风格与质感锚定 | 中位数 ≥ 90（满分 100） | 锚定图 1，含质感与无畸变一票否决 |
| **Z** | 双人零串位率 | 10 图集 ≥ 8 / 10；5 图个体集 ≥ 4 / 5 | 无串脸、无发色/瞳色/五官越界污染的有效张数 |
| **Q** | 零变形保底（前置门控） | 严重变形 / 变胖 / 歪眼 = 0 张 | 凡出现变胖、变形、眼睛歪斜，该图各维记 0 分且禁止降级放行 |

**女模相似度降级特例（仅限用户拍板触发）**：  
自动裁决流程严禁突破上述硬底线。若经实测证明，单张参考图插件在动漫厚涂双人场景下确实无法将某位或全部女模相似度稳定在 80 以上，自动流程必须触发 **E（停止并上报用户）**。此时用户有权书面拍板下调女模相似度（F）的接受阈值，但即便降级，以下三条铁律**绝不可退让**：
1. 质感与画风质量绝不能降（S 仍须 ≥ 90）。
2. 人物绝不能变形（不能变胖、不能躯干或脸型畸变）。
3. 脸部必须自然好看（眼睛绝不能歪斜、对眼或五官错位）。

### 0.3 方向优先原则（方向重于数量）
* **取消 676 / 716 全局硬上限**：v8 中的 676 / 716 仅为历史估算示例，不再作为任务终止红线。
* **方向对 → 允许追加预算**：当实测数据表明核心技术路线收敛、指标逼近底线且无结构性死胡同，单一配额桶耗尽时可按桶提交增量理由，经用户批准后追加预算继续推进。
* **方向错 → 立即停机止损**：当实测触发停止条件（如底模全败、双路径隔离预检全败、严重变形无法收敛、云端核心依赖编译失败、或三项以上核心指标同时崩塌），哪怕仅消耗了极少量配额，也必须立即裁决 **E** 停机并上报，绝不为了“把配额跑完”而继续烧卡。

### 0.4 保留自 v8 / v9 的有效方向、证据诚实声明与单图直训 LoRA 裁决
* **保留框架**：继续采用“先测量再决策（Measure First, Decide Second）”的两阶段结构，Stage 1 专注底模选型、插件臂横向对比与可行性证伪，Stage 2 专注独立复测与个体拆分换女泛化验收。
* **证据诚实**：本计划明确承认，截至定稿日，**无公开可复现证据**证明“动漫厚涂 + 双人同框 + FaceID / InstantID / PuLID + SDXL / Illustrious”能稳定达到 face ≥ 80。业内常引用的 Apatero 95% 指标仅适用于**写实照片单人场景**，不得外推至本项目。因此本任务的首要价值是实测证伪或证真，而非预设必然成功。
* **单图直训 LoRA 对照裁决（明确二选一：正式删除）**：v10 明确决定**彻底删除“单图直训 LoRA 对照实验”**，不为其分配配额，并同步修正历史第 4 条主张的表述为——**“女模严禁任何形式 LoRA 训练（含单图直训与 40 图重训），仅由单图零训练插件实时锁定；男模优先纯插件路线，仅在纯插件无法达标且经用户批准后，启用独立条件桶 B6 构建永久复用男模 LoRA。”** 删除理由：单图直训 LoRA 与女模“任意单图即插即用、零训练”的用户核心要求相悖，且单图训练极易过拟合构图与服饰，不具备对照放行价值。

### 0.5 内容安全底线
所有输入参考图（图 1 / 图 2 / 图 3）与全部生成图像的角色外观必须严格符合成年人（18+）视觉特征，严禁生成或引入任何不符合成年人外观特征的形象；任何测试批次一旦触发内容安全风险，立即作废该批次、留痕上报并终止对应分支。

---

## 1 参考图与资产（图 1/2/3 角色与女模可换流程）

### 1.1 三图角色严格定义
工作流输入端永久固定三个逻辑槽位，严禁混用或调换槽位语义：

| 槽位 | 角色定义 | 变更权限 | 资产定位与约束 |
| :--- | :--- | :--- | :--- |
| **图 1** | 风格 / 质感锚点（Style Anchor） | **永不换位** | 锁定动漫厚涂笔触、光影层次、皮肤质感与色彩体系，作为 S 维度评分唯一基准。 |
| **图 2** | 男模参考图（Male Identity） | **永不换位** | 永久锁定资产。Stage 1 先测纯插件零训练表现；若纯插件无法令 M ≥ 80，经用户批准后可启用独立条件桶（B6）构建永久复用男模 LoRA。 |
| **图 3** | 女模参考图（Female Identity） | **动态可换** | 每次更换女模时，由用户提供任意一张新单图。**严禁锁定某一张固定女模参考图，严禁规定每位女模固定 40 图池，严禁每换一次女模就做一次 40 图 LoRA 重训（亦不做单图直训 LoRA）。** |

### 1.2 女模动态可换（Zero-Shot 单图即插即用）标准流程
任意新女模接入必须满足以下五步零训练流水线：
1. **单图输入**：用户仅向图 3 槽位提供 1 张正面或微侧清晰女模参考图（无须多角度数据集、无须人工打标）。
2. **即时特征提取**：由入围插件（IPAdapter / FaceID / PuLID / InstantID）在推理前直接从单张图 3 提取面部嵌入向量（Embedding）与关键点，耗时控制在秒级。
3. **权重与隔离槽绑定**：特征向量自动绑定至工作流中的女模专属二值掩码区域（$M_2'$），不改动图 1 风格权重与图 2 男模资产。
4. **双人推理与质检**：按标准姿势与锁定采样参数出图，核查无变胖、无变形、无歪眼及零串位。
5. **换女边界处置**：若新女模在默认起点权重下相似度偏低，仅允许在 §3.2 扫表范围内微调该次推理插件权重（严禁训练 LoRA）；若仍无法令该女模个体中位数 ≥ 80，须优先守住 S ≥ 90 且脸部好看无变形，并按个体数据原样上报用户拍板。

---

## 2 环境与跨平台对齐（含 lock 文件清单、比对规则与显存卸载梯子）

本节彻底锁定双平台具体版本号（消除“待 T1 选定版本”的计划层缺口），明确 7 份锁文件写法与 T1 哈希回填铁律，并补齐本地 Windows 编译失败处置与显存卸载梯子。

### 2.1 运行时硬锁定版本与本地隔离规则
计划阶段即**写死以下全部核心版本号**，T1 建环不得自行升级、降级或漂移：

| 组件 | 云端 Linux（x86_64）锁定值 | 本地 Windows（win_amd64）锁定值 | 跨平台比对判定 |
| :--- | :--- | :--- | :--- |
| **Python** | `3.12.10` | `3.12.10` | 必须严格一致 |
| **PyTorch** | `torch==2.6.0+cu124` | `torch==2.6.0+cu124` | 主版本与 CUDA 标签均须一致 |
| **TorchVision** | `torchvision==0.21.0+cu124` | `torchvision==0.21.0+cu124` | 必须严格一致 |
| **TorchAudio** | `torchaudio==2.6.0+cu124` | `torchaudio==2.6.0+cu124` | 必须严格一致 |
| **PyTorch 源索引** | `https://download.pytorch.org/whl/cu124` | `https://download.pytorch.org/whl/cu124` | 同源索引，`.whl` SHA256 按平台放行 |
| **InsightFace** | `insightface==0.7.3`（sdist 源码编译 `.so`） | `insightface==0.7.3`（sdist 源码编译 `.pyd`） | 源码 `.tar.gz` SHA256 必须 100% 一致 |
| **ONNX Runtime** | `onnxruntime-gpu==1.20.1` | `onnxruntime-gpu==1.20.1` | 包名+版本号必须一致 |
| **核心公共科学栈** | `numpy==1.26.4`、`opencv-python==4.10.0.84`、`cython==3.0.11`、`safetensors==0.4.5`、`transformers==4.47.1`、`accelerate==1.2.1` | 与云端完全一致 | 包名+版本号必须一致 |

* **本地隔离铁律**：本地 Windows 必须新建独立的 `Python 3.12.10 venv`（如 `venv-task01-py312`），通过命令行直接启动目标 ComfyUI 实例，**完全绕过秋叶（Akige）启动器，绝不修改秋叶原有内置 Python 环境与任何已安装包**。

### 2.2 分平台与跨平台 Lock 文件清单及锁定值写法
Linux `manylinux` 与 Windows `win_amd64` 的二进制 `.whl` SHA256 必然不同，严禁要求两平台 `.whl` SHA256 相同。本任务共管理 **7 份锁/核验文件**，完整路径、锁定值写法、T1 采集命令及校验规则如下：

| 完整路径 | 适用平台 | 锁定值格式与计划阶段无法离线核实项的 T1 填值规则 | 跨平台比对策略 |
| :--- | :--- | :--- | :--- |
| `locks/requirements-py312-linux.lock` | 仅云端 Linux | 格式：`pkg==ver` 全量冻结行。T1 执行 `pip freeze --exclude-editable > locks/requirements-py312-linux.lock` 产出。 | 仅用于云端复现，**不与 Windows 比对 `.whl` SHA256** |
| `locks/requirements-py312-win.lock` | 仅本地 Windows | 格式：`pkg==ver` 全量冻结行。T3 本地建环后执行 `pip freeze --exclude-editable > locks/requirements-py312-win.lock` 产出。 | 仅用于本地复现，**不与 Linux 比对 `.whl` SHA256** |
| `locks/requirements-py312-common.txt` | 跨平台共有 | 计划阶段直接写死 §2.1 核心包 `pkg==ver`（含 `torch==2.6.0+cu124` 等）；T1 追加节点依赖公共包的固定 `pkg==ver`。 | **强制比对包名与版本号 100% 一致**（放行平台专属包如 `triton` / `pywin32` 与 `.whl` 后缀差异） |
| `locks/sdist-sha256.lock` | 跨平台共有 | 锁定条目：`insightface==0.7.3 \| https://files.pythonhosted.org/packages/source/i/insightface/insightface-0.7.3.tar.gz \| sha256:<64位小写hex>`。T1 执行 `pip download --no-deps --no-binary :all: insightface==0.7.3 && sha256sum insightface-0.7.3.tar.gz` 回填真实 SHA256。 | **强制比对版本号 `0.7.3` 与源码 `.tar.gz` SHA256 100% 一致**（放行 `.so` vs `.pyd` 编译产物差异） |
| `locks/nodes-py312.lock` | 跨平台共有 | 格式：`<repo_name> \| <git_url> \| <40位小写hex commit SHA>`。覆盖仓库：`comfyanonymous/ComfyUI`、`cubiq/ComfyUI_IPAdapter_plus`、`cubiq/ComfyUI_InstantID`、`cubiq/PuLID_ComfyUI`、`ltdrdata/ComfyUI-Impact-Pack`、`Fannovel16/comfyui_controlnet_aux`、`Danand/ComfyUI-Attention-Couple`。T1 拉取并通过 1 步干跑后执行 `git rev-parse HEAD` 回填各仓库 40 位 commit SHA。 | **强制 40 位 commit SHA 100% 一致** |
| `locks/models-sha256.lock` | 跨平台共有 | 格式：`<model_role> \| <filename> \| <download_url> \| <rel_path> \| sha256:<64位小写hex>`。覆盖主底模 `animagine-xl-4.0-opt.safetensors`、选型对照底模（Pony / WAI / NoobAI）、OpenPose ControlNet、IPAdapter / FaceID / PuLID / InstantID 权重及 InsightFace `antelopev2` / `buffalo_l` 压缩包与 `.onnx` 文件。T1 下载后执行 `sha256sum <file>` 回填真实 SHA256。 | **强制全部模型与权重 SHA256 100% 一致** |
| `locks/nodes-object-info.json` | 跨平台核验 | T1 启动 ComfyUI 后执行 `curl -sS http://127.0.0.1:8188/object_info > locks/nodes-object-info.json` 导出，用于 §4.3 节点类目与端口签名实机核验。 | 用于确认两端所选工作流节点类名与端口签名完全一致 |

**T1 填值不可变声明**：上述文件中凡因本计划阶段禁止下载而暂留 `<64位小写hex>` 或 `<40位小写hex>` 栏位者，T1 阶段仅允许填入实机校验计算出的真实哈希与 commit 值，**回填哈希严禁改变 §2.1、§3.1 已锁定的任何软件版本号、CUDA 标签或模型版本名称**；若 T1 发现已锁定版本存在不可解依赖冲突，必须暂停建环并走计划变更审批，严禁静默改版本。

### 2.3 `insightface==0.7.3`（sdist）构建与双平台失败处置规则
`insightface==0.7.3` 在 PyPI 上仅分发源码包（`insightface-0.7.3.tar.gz`，sdist）：
1. **云端 Linux 构建与失败处置**：
   * 前置依赖：`build-essential`、`g++`、`python3.12-dev`、`cython==3.0.11`、`numpy==1.26.4`。
   * 安装命令：`pip install --no-binary insightface insightface==0.7.3`，编译产物为 `.so`。
   * **云端编译失败处置（方向错即停）**：若云端 Linux 在补齐上述构建工具链后仍无法编译或加载 `insightface==0.7.3`（导致无法获取客观人脸评分），标记为 **“环境失败，未测”**，直接触发 §8.3 **方向错即停条件（裁决 E 停机并上报用户）**，严禁降级版本或伪造分数。
2. **本地 Windows 构建与失败处置（不阻塞云端、不破坏秋叶）**：
   * 前置依赖：Visual Studio C++ Build Tools（MSVC）、`cython==3.0.11`、`numpy==1.26.4`，在独立 `Python 3.12.10 venv` 中编译安装为 `.pyd`。
   * **本地 Windows 编译失败处置**：
     1. **绝不破坏秋叶（Akige）原环境**，绝不向秋叶目录复制或覆盖任何文件；
     2. **绝不降级使用未记录版本**（如 0.7.2 或来源不明的第三方非同源码轮子）；
     3. **绝不伪造人脸分数**；
     4. 立即将本地回迁状态标记为 **“环境失败，未测”**，**阻断 T3 本地回迁验收**（不得宣称完成跨平台本地交付）；
     5. **云端 T2 已产出的有效实验结果与测量报告不受影响、完整保留**，立即上报用户拍板（修复本地 MSVC 编译工具链后重跑 T3，或由用户书面批准以云端资产结项）。

### 2.4 非死锁三阶段时序（T1 → T2 → T3）
彻底消除“云端优先”与“实验前必须先跨平台比对”的死锁：
1. **阶段 T1（云端建环、实机回填哈希与 Gate 1B 放行）**：在云端 Linux 创建 `Python 3.12.10 venv`，按 §2.1 锁定版本装包、拉取节点并下载模型，回填 6 份云端锁/核验文件（不含 `win.lock`），并完成 §4.3 全部已选节点的 `/object_info` 检查与 1 步干跑。
2. **阶段 T2（云端立即执行 Stage 1 / Stage 2 实验）**：Gate 1B 通过后**立即启动实验**，不等待本地 Windows 建环，也不被本地比对阻塞。
3. **阶段 T3（云端收敛后回迁本地 Windows 与比对）**：在本地独立 `Python 3.12.10 venv` 按 `requirements-py312-common.txt`、`sdist-sha256.lock`、`nodes-py312.lock`、`models-sha256.lock` 复现并产出 `locks/requirements-py312-win.lock`。执行跨平台比对脚本：
   * **阻断项**：Python 版本非 `3.12.10`；`torch`/`torchvision`/`torchaudio` 版本或 `cu124` 标签不一致；公共核心包版本号不一致；`insightface-0.7.3.tar.gz` 源码 SHA256 不一致；任一节点 40 位 commit SHA 不一致；任一模型/权重 SHA256 不一致。
   * **放行项**：Linux `manylinux` 与 Windows `win_amd64` 的 `.whl` 文件名与 `.whl` SHA256 差异；系统专属包差异（如 `triton` vs `pywin32`）；`insightface` 编译产物后缀差异（`.so` vs `.pyd`）。

### 2.5 显存卸载梯子（默认关闭，仅 OOM 启用，失败即停机）
为应对双人插件叠加（底座 + ControlNet + IPAdapter / FaceID / PuLID）可能触发的显存溢出（OOM），制定以下硬性梯子规则：
* **默认状态**：**默认关闭**（以标准全显存模式运行，不主动挂载任何显存卸载参数）。
* **启动与升级原则**：仅当运行中捕获 `CUDA out of memory` 异常时，方按 `L0 → L1 → L2 → L3 → L4` 严格顺序逐档启用并重试当前失败单图（失败单图归入重跑桶 B4 记账，不计为算法失败）；一旦某档位稳定通过，当前环境后续批次可维持该档位运行并记录至运行日志。
* **采样参数不变铁律**：启用显存卸载梯子的任何档位，**严禁改变分辨率（`1216×832`）、采样器、调度器、CFG、步数、人物权重、风格权重或随机种子**，确保卸载前后的出图结果严格可比。

| 梯子档位 | 启用的卸载与分块参数 | 触发条件 | 失败处置 |
| :--- | :--- | :--- | :--- |
| **L0（默认）** | 关闭一切卸载（无额外显存旗标，标准 `VAEDecode`） | 正常实验启动默认态 | 出现 OOM → 升级至 L1 |
| **L1（轻度卸载）** | ComfyUI 启动参数 `--normalvram` + 将 `VAEDecode` 切换为 `VAEDecodeTiled`（`tile_size=512, overlap=64`） | L0 发生 `CUDA out of memory` | 仍出现 OOM → 升级至 L2 |
| **L2（中度卸载）** | ComfyUI 启动参数 `--lowvram` + `VAEDecodeTiled`（`tile_size=512, overlap=64`） | L1 发生 `CUDA out of memory` | 仍出现 OOM → 升级至 L3 |
| **L3（极限卸载）** | ComfyUI 启动参数 `--novram`（或等价 `--cpu-offload`）+ `VAEDecodeTiled`（`tile_size=256, overlap=64`） | L2 发生 `CUDA out of memory` | 仍出现 OOM 或单图推理超时 > 300s → 触发 L4 |
| **L4（熔断停机）** | 停止推理，释放显存 | L3 仍 OOM 或超时 > 300s | **立即停机并裁决 E 上报用户**（硬件显存不足，不得擅自降分辨率或降步数硬跑） |

---

## 3 Stage 1 测量设计

### 3.1 主底模锁定、平行选型程序（桶 B0）与固定控制变量

#### 3.1.1 预锁定主底模与平行底模选型程序（B0）
* **预锁定默认主底模**：**Animagine XL 4.0 Opt**
  * 权重文件名：`animagine-xl-4.0-opt.safetensors`
  * 官方来源 URL：`https://huggingface.co/cagliostrolc/animagine-xl-4.0/resolve/main/animagine-xl-4.0-opt.safetensors`
  * SHA256 栏位：`sha256:<T1 sha256sum 回填的64位小写hex，不改变已锁定版本 实机下载后由>`
  * 交付分辨率：**`1216×832`**（Animagine XL 4.0 官方推荐横版分辨率之一，用户书面锁死；单人基线采用同等像素密度 `832×1216`）。
* **Stage 1 前置小规模底模选型对比（独立桶 B0）**：
  * **平行对比臂（共 4 底模）**：
    1. **Animagine XL 4.0 Opt**（`animagine-xl-4.0-opt.safetensors`，默认预锁定基准）
    2. **Pony**（`ponyDiffusionV6XL_v6StartWithThisOne.safetensors`，源 URL 与 SHA256 在 T1 写入 `locks/models-sha256.lock`）
    3. **WAI**（`waiNSFWIllustrious_v110.safetensors` 或指定锁定版本，T1 写死精确文件名、URL 与 SHA256）
    4. **NoobAI**（`NoobAI-XL-v1.1.safetensors`，T1 写死精确文件名、URL 与 SHA256）
  * **选型方法与控制变量**：不挂载复杂身份插件，仅使用“底模 + 图 1 风格锚点（IPAdapter Style 权重 `0.50`）+ 双人 OpenPose 骨架”，检验各底模在目标动漫厚涂风格下的基础画风贴合度与零变形底盘。
  * **固定姿势、种子与图数**：固定 2 套代表性双人姿势（`Pose #01` 并肩正面、`Pose #05` 微侧对视）× 2 固定种子（`seed = 1001, 2002`）= **每底模 4 张**，4 底模合计 **16 张**。
  * **所用配额桶与总额算术变化**：单独设立前置独立桶 **B0**（基数 16 张 + 独立预留 4 张 = **20 张**）。原 B1a–B7c 主实验台账（含 B6 为 534 张、不含 B6 为 474 张）**一字不变、零挪用**；计入 B0 后全流程预算参考总额净增 20 张——含 B0+含 B6 为 **554 张**（基数 384 + 预留 170），含 B0+不含 B6 为 **494 张**（基数 344 + 预留 150）。
  * **淘汰与锁定标准**：
    1. 任一底模 4 图中出现 ≥ 1 张严重变形/变胖/歪眼，或图 1 风格分 S（4 图中位数）< 80，直接淘汰。
    2. 若预锁定底模 **Animagine XL 4.0 Opt** 通过底线且风格中位数不落后于其余存活底模超过 5 分，则正式锁死 **Animagine XL 4.0 Opt** 进入后续四条插件臂对比；仅当另一平行臂零变形通过且风格 S 中位数显著领先（≥ +5 分）时，记录切换理由并锁死其权重与 SHA256 作为胜出主底模进入四臂对比。
    3. 若 4 个底模全部淘汰，立即触发裁决 **E**（方向错即停）。

#### 3.1.2 冻结采样与权重起点参数（跨臂对比期间绝对冻结）
在 Stage 1 四条身份插件臂横向对比（B1a、B2 首轮、B3 正式组）期间，以下核心参数**写死并冻结**，确保跨臂对比具备严格实验可比性：

| 参数项 | 冻结起点值（跨臂对比基准） | 另列扫表范围（仅 B5 定向迭代启用） |
| :--- | :--- | :--- |
| **人物身份权重** | **`0.75`** | `[0.55, 0.65, 0.75, 0.85, 0.95]` |
| **风格锚点权重** | **`0.50`** | `[0.35, 0.50, 0.65, 0.80]` |
| **采样器（Sampler）** | **`euler_ancestral`**（Euler a） | 冻结不扫表（仅防崩溃例外需审批） |
| **调度器（Scheduler）** | **`normal`** | 冻结不扫表 |
| **CFG Scale** | **`5.0`** | `[4.5, 5.0, 6.0]` |
| **采样步数（Steps）** | **`28`** | `[24, 28, 32]` |
| **CLIP Skip** | **`2`** | 冻结不扫表 |
| **交付分辨率** | 双人 **`1216×832`** / 单人 **`832×1216`** | 严禁改变（用户书面锁死） |
| **固定双人姿势集** | 10 套标准 OpenPose 骨架（`Pose #01`–`#10`） | 覆盖并肩、微侧对视、前后错位、手部互动等高频场景 |
| **固定随机种子集** | 3 组种子：`S1 = 1001..1010`、`S2 = 2001..2010`、`S3 = 3001..3010` | `S1` 为主决策种子组，与 `Pose #01`–`#10` 一一绑定 |

### 3.2 四条候选身份锁定臂（Arms）
| 臂编号 | 技术路线（挂载于胜出主底模） | 核心考察点 |
| :--- | :--- | :--- |
| **Arm 1** | IPAdapter FaceID Plus v2（SDXL / Illustrious） | 动漫厚涂兼容性、面部还原与画风保真平衡 |
| **Arm 2** | PuLID（SDXL / Illustrious 兼容链路） | 单图零样本身份锁定上限、对图 1 风格侵蚀度 |
| **Arm 3** | InstantID + ControlNet（OpenPose + 面部关键点） | 强几何约束下的五官防歪斜能力、是否引发写实化偏色 |
| **Arm 4** | 分离权重对照臂（IPAdapter Style 独立强锚定 + 轻量 FaceID） | 剥离风格冲突，测定风格保底（S ≥ 90）下的身份上限 |

### 3.3 Stage 1 执行顺序与批次抽样对应规则
1. **前置底模选型（桶 B0，16+4=20 图）**：按 §3.1.1 锁定胜出主底模。
2. **单人基线测量（桶 B1a，48+12=60 图）**：4 臂 × 2 角色个体（男模 6 构图/种子、女模 6 构图/种子）= 48 图。**按男模、女模个体分别统计 6 图中位数，严禁男女混算**。某臂若在任一单人个体上出现严重变形/歪眼或 S 中位数 < 80，直接淘汰。
3. **D2 去噪强度 3 档标定（独立桶 B1b，24+8=32 图）**：
   * 标定方案：取 B1a 单人基线综合得分前 2 臂，在 2 个代表性双人姿势（`Pose #01, #05`）× 2 固定种子（`1001, 2001`）上扫描 3 档去噪强度 **`denoise ∈ {0.35, 0.45, 0.55}`**（`2 × 2 × 3 × 2 = 24` 张，起点参照 `0.45`）。
   * 收敛窗判定：逐档测量男/女个体身份分、风格分 S、是否串位及像素回贴前的掩码外 PSNR/SSIM。若最优去噪落在相邻两档之间，动用 B1b 独立预留 8 张加密测试中间档（`0.40 / 0.50`）；若 3 档全部出现身份无法写入或边界割裂/畸变，则判定 D2 无收敛窗，提前预警/淘汰 D2。
4. **D1 / D2 双路径隔离预检（独立桶 B2，16+32=48 图）**：
   * **B2 首轮 16 图对应规则**：`4 臂（或存活臂）× 2 代表性姿势（Pose #01, #05）× (D1 1 张 + D2 1 张)`，统一使用 `seed = 1001`，每臂首轮恰好 4 张（D1 2 张 + D2 2 张）。
   * **预检判定与非决策表边界**：B2 首轮 16 图**不送入 §7 的 10 图决策表**，仅执行隔离快速门控——某臂某路径的 2 张图均零串位且无严重变形/歪眼即通过预检；任一张不通过则启动该路径独立预检调整（每路径最多 2 轮 × 2 张 = 4 张，4 臂双路径最坏合计 `4 × (4 + 4) = 32` 张，与 B2 独立预留 32 张精确闭合）。
   * **进入 B3 的路径收口规则**：每条存活臂经 B2 预检后择优选定 1 条胜出隔离路径（D1 或 D2）进入 B3；若某臂 D1 与 D2 均通过且需并行实测，须作为独立候选方案（如 `Arm1-D1`、`Arm1-D2`）立项，且进入 B3 的总并行候选方案数上限严格锁定为 **≤ 4 个**（确保 B3 120 图与 B5 80 图算术严格闭合；若超过 4 个须提前按桶申请追加预算）。
5. **双人正式测量组（独立桶 B3，120+20=140 图）与 10 图决策批次抽样对应规则**：
   * 每个入围候选方案（≤ 4 个）生成严格 **30 张** = 固定 10 套双人姿势（`Pose #01`–`#10`）× 3 组固定种子，**事前固定划分为 3 个 10 图批次，严禁事后挑高分批次送审**：
     * **批次 S1（主决策 10 图批次，Seeds `1001..1010`，`Pose #01`–`#10` 各 1 张）**：**唯一直接送入 §7 决策表 `decide_dual_batch()` 进行 A / ITER / E 裁决的标准 10 图批次**。
     * **批次 S2（稳定性对照批次，Seeds `2001..2010`）**与 **批次 S3（稳定性对照批次，Seeds `3001..3010`）**：各 10 张，用于评估跨种子稳定性。若 S1 进入 `R01` 但 S2 或 S3 出现变形图（> 0 张）或 M / F / S 任一维中位数较 S1 骤降 > 10 分，判定为“高方差不稳定”，须暂停晋级并上报排查。
   * **个体拆分铁律**：每个 10 图批次内，男模 M 与女模 F 必须分别计算 10 图中位数，严禁合并 M 与 F 求平均分。

### 3.4 评分与反挑图纪律
* **人脸相似度（M / F）**：基于 `insightface==0.7.3`（`antelopev2` / `buffalo_l`，在 B1a 实测动漫脸检出率后锁定主模型）计算余弦相似度并线性映射至 0–100 分；若动漫脸未被检出，记录“检出失败”，严禁人工估分替代。
* **风格与质感（S）**：基于图 1 风格视觉量表（笔触、厚涂光影、色彩统一、皮肤质感、无写实割裂）结构化盲审打分，辅以 CLIP 风格相似度交叉校验。
* **零串位（Z）**：人工+双特征交叉比对（男脸位置与图 3 相似度显著低于图 2，女脸位置反之，且发色/瞳色/妆容无跨人污染）。
* **反挑图铁律**：仅环境崩溃（OOM 升级重试、超时、空白图）允许动用重跑桶（B4）补齐；凡由算法导致的变胖、变形、眼睛歪斜或串位图，**必须保留在评测集内并计为失败（0 分）**，严禁借重跑挑好图作弊。

---

## 4 D1/D2/D3 处置链（含 D2 完整参数与节点核实表）

### 4.1 正式决定：彻底删除 D3，确立 D1 / D2 双路径无矛盾处置链
**v10 延续彻底废除 D3 的决定**（全文不保留任何 D3 概念、分支或暗门）。唯一合法的预检状态转移规则：
1. B2 预检同步测试 **D1（潜空间区域条件并行隔离）** 与 **D2（潜空间分步遮罩局部重绘）**。
2. D1 与 D2 各自独立享有最多 **2 轮**预检调整（记账至 B2 独立预留 32 张，互不挤占）。
3. 调整 2 轮后的唯一出路（零矛盾）：
   * 仅 D1 通过 → 淘汰 D2，D1 进入 B3；
   * 仅 D2 通过 → 淘汰 D1，D2 进入 B3；
   * D1 与 D2 均通过 → 择优或按总候选方案 ≤ 4 上限并行进入 B3；
   * **D1 失败两次 且 D2 失败两次 → 唯一出路为立即触发裁决 E（停止并上报用户）**。

### 4.2 D2 四类掩码优先级、重绘顺序与明确节点参数（废除未定义代号 N7）
本节彻底补齐 Gate 1 指出的 D2 核心规则缺口，并**正式废除 v8 遗留的未定义代号“N7”，全文一律使用具体 ComfyUI 节点类名与显式参数**：

#### 4.2.1 D2 四类掩码优先级（从高到低）
| 优先级 | 掩码类别 | 符号 | 冲突仲裁与保护规则 |
| :---: | :--- | :---: | :--- |
| **1（最高）** | 前景人物面部与头部核心掩码 | $M_{\text{face\_front}}$ | 绝对保护区，任何后序步骤不得侵蚀其像素或潜空间特征 |
| **2** | 次位/后景人物面部与头部核心掩码 | $M_{\text{face\_back}}$ | 扣减与优先级 1 的交集（$M_{\text{face\_back}} \setminus M_{\text{face\_front}}$），确保面部零重叠 |
| **3** | 人物躯干与服饰掩码（前景优先于后景） | $M_{\text{body\_front}}, M_{\text{body\_back}}$ | 合并构成角色完整掩码 $M_1', M_2'$，强制执行 $O = M_1 \cap M_2$、$M_1' = M_1$、$M_2' = M_2 \setminus O$ |
| **4（最低）** | 公共背景补集掩码 | $M_{\text{bg}}$ | 严格定义为全画布补集 $M_{\text{bg}} = U \setminus (M_1' \cup M_2')$；仅注入背景词与图 1 风格，**严禁注入任何人脸特征** |

#### 4.2.2 D2 严格三步重绘顺序与具体节点参数
1. **Step 1（全局结构底图生成）**：输入图 1 风格锚点 + 双人 OpenPose 骨架 + 全局双人提示词，用核心节点 `KSampler`（`sampler_name="euler_ancestral"`, `scheduler="normal"`, `steps=28`, `cfg=5.0`, `denoise=1.0`）在 `1216×832` 生成结构正确、无变形底图。
2. **Step 2（男模区域局部重绘，图 2 永久男模）**：
   * 掩码预处理：使用核心节点 `MaskComposite`（`operation="subtract"` / `"or"`, `x=0, y=0`）与二值化阈值 `0.5` 生成严格 $\{0,1\}$ 二值男模掩码 $M_1'$；`GrowMask` 参数锁死 `expand=0, tapered_corners=False`（禁止正向外扩破坏零重叠）。
   * 潜空间挂载：使用**ComfyUI 核心内置节点 `SetLatentNoiseMask`**（参数：`samples=Step1潜空间`, `mask=`$M_1'$）。
   * 局部采样：使用核心节点 `KSampler`（`sampler_name="euler_ancestral"`, `scheduler="normal"`, `steps=28`, `cfg=5.0`, `denoise=`B1b 标定锁定值，默认起点 `0.45`），仅在男模条件分支挂载图 2 插件（权重起点 `0.75`）+ 图 1 风格（权重起点 `0.50`）。
   * 像素空间保真回贴：经 `VAEDecode`（或 OOM 时的 `VAEDecodeTiled`）解码后，调用核心节点 **`ImageCompositeMasked`**（`destination=Step1底图`, `source=男模重绘解码图`, `mask=`$M_1'$, `x=0, y=0`, `resize_source=False`），保证掩码外像素差严格为 `0`。
3. **Step 3（女模区域局部重绘，图 3 动态女模）**：
   * 将 Step 2 回贴图经 `VAEEncode` 编码为潜空间，使用核心节点 **`SetLatentNoiseMask`** 挂载严格二值互斥女模掩码 $M_2'$（已扣减 $O$，与 $M_1'$ 零重叠），注入图 3 单张女模插件特征（权重起点 `0.75`）+ 图 1 风格（权重起点 `0.50`），以相同锁定 `KSampler` 与 B1b 标定 `denoise` 执行重绘。
   * 解码后再次调用核心节点 **`ImageCompositeMasked`**（`destination=Step2回贴图`, `source=女模重绘解码图`, `mask=`$M_2'$, `x=0, y=0`, `resize_source=False`）输出最终双人图。

### 4.3 保留的关键物理与数学纠偏
1. **废除 `FeatherMask` 8px 羽化**：D1 与 D2 跨人物边界全程使用 $\{0,1\}$ 严格二值硬掩码，绝不向对方区域做 8px 羽化外溢。若像素回贴存在微弱锯齿，仅允许在单目标掩码内部安全缩进带（`GrowMask` `expand=-2`）内做像素级过渡，不宣称羽化掩码满足零重叠。
2. **废除“经 SDXL VAE 解码后掩码外像素差 ≤ 1/255”断言**：物理不可实现，彻底删除。改以核心节点 `ImageCompositeMasked` 像素空间回贴保证掩码外像素差严格为 0；潜空间阶段以掩码外 `Latent L1 Diff` 及像素回贴前的 `PSNR / SSIM` 作为观测指标。
3. **废除 $A \setminus B = A \setminus B$ 布尔恒等式谬误**：改用 §4.2.1 定义的全画布严格三分划（$M_1' \cup M_2' \cup M_{\text{bg}} = U$ 且两两交集为空）。紧密接触时的掩码内部细碎孔洞处理（形态学闭运算边缘侵占测试）列入尚待验证清单。

### 4.4 节点归属与存在性核实表
下表逐一核实全部核心与第三方节点真实归属（明确 **`SetLatentNoiseMask` 为 ComfyUI 核心内置节点，绝非第三方 KJNodes**，且全文无未定义代号 N7）：

| 节点类名 | 真实归属 | 适用路径 | 当前核验状态 | T1 云端验证步骤 | 验证失败时的确定性替代方案 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SetLatentNoiseMask` | **ComfyUI 核心内置节点** | D2 | 核心内置 | 检索 `nodes-object-info.json` 核对 `samples`/`mask` 端口并跑 1 步干跑 | 不可缺失（缺失即安装损坏，中断建环） |
| `ConditioningSetMask` / `ConditioningCombine` | **ComfyUI 核心内置节点** | D1 | 核心内置 | 检索 `nodes-object-info.json` 核对条件掩码与合并端口 | 不可缺失 |
| `MaskComposite` / `InvertMask` / `GrowMask` / `ThresholdMask` | **ComfyUI 核心内置节点** | D1 / D2 | 核心内置 | 检索 `nodes-object-info.json` 验证 `subtract`/`or` 枚举与二值化输出 | 若缺某算子，用固定 Python 预处理脚本离线生成严格二值三分划 PNG 掩码并由核心 `LoadImageMask` 加载 |
| `ImageCompositeMasked` / `KSampler` / `VAEDecodeTiled` / `LoadImageMask` | **ComfyUI 核心内置节点** | D1 / D2 / OOM 梯子 | 核心内置 | 检索 `nodes-object-info.json` 核对端口与参数名 | 不可缺失 |
| `AttentionCouple` | 第三方插件（`ComfyUI-Attention-Couple`） | D1（优先方案） | 尚待 T1 实机核验 | 查询 `/object_info` 并在云端与 Animagine XL 4.0 Opt + FaceID 跑 1 步干跑 | 若报错或维度冲突，**立即退回纯核心内置 `ConditioningSetMask` + `ConditioningCombine` 方案** |
| `UltralyticsDetectorProvider` / `SAMDetectorCombined` | 第三方插件（`ComfyUI-Impact-Pack`） | D1 / D2（动态掩码） | 尚待 T1 实机核验 | 查询 `/object_info` 并在 2 张动漫厚涂双人样图测试头部/人物检出与无粘连 | 若动漫厚涂漏检或双人粘连，**切换为基于固定 10 姿势 OpenPose 骨架预制的静态二值三分划 PNG 掩码（`LoadImageMask`）** |
| `DWPreprocessor` | 第三方插件（`comfyui_controlnet_aux`） | 姿态控制 | 尚待 T1 实机核验 | 查询 `/object_info` 验证 ONNX 权重与骨架输出 | 退回预生成并静态锁定的 10 张 OpenPose PNG 骨架图（核心 `LoadImage` + `ControlNetApplyAdvanced`） |
| IPAdapter / FaceID / PuLID / InstantID 节点群 | 对应第三方插件（`ComfyUI_IPAdapter_plus`、`PuLID_ComfyUI`、`ComfyUI_InstantID`） | 四条候选臂 | 尚待 T1 实机核验 | 逐臂查询 `/object_info` 验证与 `Python 3.12.10` + `torch 2.6.0+cu124` + `insightface 0.7.3` 兼容并 1 步干跑 | 哪条臂节点无法加载或报不可解依赖冲突，该臂标记 **“环境失败，未测”** 并剔除，不得冒充算法失败 |

---

## 5 Stage 2 复测（单人 20、双人 10、换女 10 与按个体拆分裁决规则）

本节彻底修复 Gate 1 最强反对意见 1（B7c 合并中位数掩盖单人失败漏洞），并将“按角色个体独立拆分统计”原则覆盖全部三个严格独立、严禁跨桶挪用的 Stage 2 验收子集（合计 40 张有效基线图）。

### 5.1 三个独立复测子集定义与个体拆分验收标准

| 子集名称 | 所属独立子桶 | 强制有效图数 | 构成方式与个体拆分粒度 | 量化裁决标准（严禁跨个体合并计算） |
| :--- | :--- | :--- | :--- | :--- |
| **子集 1：单人复测（单人 20）** | **B7a** | 严格 20 张（男 10 + 女 10） | 拆分为 **男模个体 10 张** 与 **原女模个体 10 张**，严禁合并 20 张计算平均脸分 | 男模 10 图：`M_single` 10 图中位数 ≥ 80 且 `S_single_m` ≥ 90；原女 10 图：`F_single` 10 图中位数 ≥ 80 且 `S_single_f` ≥ 90；全部 20 图零变形（`Q = True`）。单人不计 Z。 |
| **子集 2：双人原女复测（双人 10）** | **B7b** | 严格 10 张 | 图 1 + 图 2 + 原图 3，固定 10 套双人姿势独立复现；男、女身份分各自独立统计 | `M_dual` 10 图中位数 ≥ 80；`F_dual` 10 图中位数 ≥ 80；`S_dual` 10 图中位数 ≥ 90；`Z_dual` ≥ 8 / 10；全 10 图零变形。 |
| **子集 3：换女泛化复测（换女 10）** | **B7c** | 严格 10 张（**新女模 A 5 张 + 新女模 B 5 张**） | 引入 **2 位全新未参与调参的女模参考图**（均仅单张图 3 零训练输入），**强制按个体拆分为 2 个独立 5 图子样本分别裁决，严禁合并 10 张求 F 中位数** | **新女模 A（5 张）**：`F_swap_A` 5 图中位数 ≥ 80、`M_swap_A` 5 图中位数 ≥ 80、`S_swap_A` 5 图中位数 ≥ 90、`Z_swap_A` ≥ 4 / 5、全 5 图零变形；<br>**新女模 B（5 张）**：`F_swap_B` 5 图中位数 ≥ 80、`M_swap_B` 5 图中位数 ≥ 80、`S_swap_B` 5 图中位数 ≥ 90、`Z_swap_B` ≥ 4 / 5、全 5 图零变形。<br>**两位全新女模必须同时全部达标，任一位不达标即 B7c 不通过。** |

### 5.2 中位数数学公式、合并反例警示与换女独立裁决规则
* **严格中位数公式**：
  * **10 图集**（升序 $x_{(1)} \le \dots \le x_{(10)}$）：$\text{Median}_{10} = \frac{x_{(5)} + x_{(6)}}{2}$
  * **5 图个体集**（升序 $y_{(1)} \le \dots \le y_{(5)}$）：$\text{Median}_{5} = y_{(3)}$（严格第 3 名）
* **禁止合并统计反例（B7c 警示铁律）**：  
  假设 B7c 中新女模 A 的 5 张图 F 相似度均为 `70` 分（完全不达标），而新女模 B 的 5 张图 F 相似度均为 `90` 分。若错误地将 10 张图合并求中位数，升序排列为 `[70, 70, 70, 70, 70, 90, 90, 90, 90, 90]`，第 5 名为 `70`、第 6 名为 `90`，合并中位数恰好为 $(70 + 90)/2 = 80$，系统将把一位完全锁不住脸的女模错误放行！按 v10 个体拆分规则，新女模 A 的 5 图中位数为 `70`（< 80），新女模 B 为 `90`（≥ 80），**因新女模 A 不达标，B7c 必须强制判定不通过**。
* **禁止图数缩水**：严禁任何 LoRA 补充图或前置试验图挪用 B7a / B7b / B7c 配额；任何因系统崩溃导致的缺图，必须先由该子桶独立预留补足规定张数（10 张或每女模 5 张），方可计算中位数与 Z。
* **换女个体不达标时的唯一出口**：即使 B7a（单人 20）与 B7b（双人 10）全过，只要新女模 A 或新女模 B 任一位未过，Stage 2 绝不得裁决 **A**。若仅某位（或两位）女模的 F 个体中位数未达 80，但全部子集的男模 M、风格 S、零串位 Z 均达标且全部 40 图零变形、女模五官自然好看，则触发裁决 **E（停止并上报用户）**，明确列出每位女模各自的个体 F 中位数与样图，请用户拍板是否批准女模相似度降级特例。

---

## 6 配额台账（重建后的独立分桶表）

本节**完整保留 v9 已通过的 B1a–B7c 主实验配额台账（含 B6 为 534 张，不含 B6 为 474 张）**，并按协调员补漏要求单列前置独立桶 **B0（底模选型，20 张）**，明确标出全流程总额算术变化。全部桶严格独立核算、独立预留、严禁跨桶挪用、无 676 / 716 全局硬上限。

### 6.1 重建后的全流程分桶配额台账表

| 桶编号 | 桶名称与唯一用途 | 基数（张） | 独立预留（张） | 桶合计（张） | 计算依据与严禁事项 | 本桶超支规则 |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **B0** | 前置平行底模选型（新增独立桶） | 16 | 4 | **20** | 4 底模（Animagine XL 4.0 Opt / Pony / WAI / NoobAI）× 2 姿势 × 2 种子 = 16；预留 4 仅用于底模偶发故障或平分复核。严禁挪用 B1a–B7c。 | 4 底模全败直接停机（E），不追加 B0 预算。 |
| **B1a** | 单人基线测量 | 48 | 12 | **60** | 4 臂 × 2 角色个体（男 6 + 女 6，分个体算）= 48；预留 12 供单人参数核查。严禁塞入 D2 去噪扫描。 | 方向对可按桶审批追加；单人即严重畸变直接淘汰该臂。 |
| **B1b** | D2 去噪强度 3 档扫描 | 24 | 8 | **32** | 前 2 臂 × 2 姿势 × 3 档（`0.35/0.45/0.55`）× 2 种子 = 24；独立预留 8 供加密中间档（`0.40/0.50`）标定收敛窗。 | 3 档全无收敛窗则淘汰 D2，不无限加档。 |
| **B2** | D1 / D2 双路径隔离预检（含 2 轮调整） | 16 | 32 | **48** | 首轮 4 臂 × 2 姿势 × (D1 1 + D2 1) = 16（每臂 D1 2 张 + D2 2 张）；**独立预留 32** 精确覆盖最坏情况：每臂 D1 最多 2 轮×2 张（4）+ D2 最多 2 轮×2 张（4），4 臂合计 `4×(4+4)=32`，双路径额度互不挤占。 | 超过 2 轮仍失败须淘汰该路径，**严禁用追加配额突破 2 轮上限**。 |
| **B3** | Stage 1 双人正式测量组 | 120 | 20 | **140** | ≤ 4 候选方案 × 10 姿势 × 3 固定种子组（S1 主决策 10 图 + S2/S3 稳定性各 10 图）= 120；预留 20 仅用于补充对照。**严禁被重跑或迭代挪用；M/F 分个体算。** | 若需并行对比超过 4 个候选方案（如多臂同时保留 D1+D2），须提前按每方案 30 张申请追加。 |
| **B4** | 环境/偶发失败专用重跑桶 | 40 | 20 | **60** | 独立覆盖 B0–B3 因 OOM 梯子升级重试、超时、节点崩溃等非算法故障重跑。**严禁用于算法变形/串位图挑好图。** | 耗尽 60 张仍频发崩溃，判定环境不稳定，停机排查。 |
| **B5** | 遮罩隔离与参数迭代桶 | 40 | 40 | **80** | 承接 §7 决策表定向迭代（每次完整出满 10 张双人图）：基数 40 覆盖 4 轮、预留 40 覆盖 4 轮，合计 8 轮 = 80 张，**与“≤ 4 候选方案 × 跨动作全局上限 2 轮 × 10 图 = 80 张”精确闭合**。 | 单候选方案跨动作总计封顶 2 轮（20 张），不因行切换重置；如需增补新方案迭代，须按桶审批追加。 |
| **B6** | 永久男模 LoRA 专项桶（条件触发） | 40 | 20 | **60** | **仅当全部纯插件臂仅因男模 M < 80 落入 R09 触 E 且经用户书面批准后启用**，用于永久男模资产构建与自检。**严禁与 Stage 2 共享；严禁用于女模。** | 未触发消耗为 0；触发后严禁借用 B7 配额。 |
| **B7a** | Stage 2 单人复测子桶 | 20 | 6 | **26** | 男模 10 张 + 原女模 10 张（**按男、女个体分别计算 10 图中位数，严禁合并**）；独立预留 6 专用于本子桶故障重跑。不可挪用。 | 禁止挪用；故障耗尽预留须排查环境并单独补额。 |
| **B7b** | Stage 2 双人原女复测子桶 | 10 | 4 | **14** | 固定 10 姿势双人图，M 与 F 分别计算 10 图中位数；独立预留 4 供故障重跑。不可挪用。 | 严禁缩水至 10 张以下；换参重验须单列新一轮 10 图并审批。 |
| **B7c** | Stage 2 换女泛化复测子桶 | 10 | 4 | **14** | **2 位全新女模各 5 张零训练双人图（新女模 A 5 张 + 新女模 B 5 张），强制按女模个体分别计算 5 图中位数（各自 F ≥ 80）与各自 Z ≥ 4/5，严禁合并 10 张求中位数**；独立预留 4 专供本子桶故障重跑。不可挪用。 | 严禁缩水至每女模 5 张以下；若用户追加第 3、4 位换女测试，按每位 5 张独立申请追加。 |
| **小计（保留基线）** | **主实验台账（B1a–B7c，与 v9 完全一致）** | **368**（不含B6: **328**） | **166**（不含B6: **146**） | **534**（不含B6: **474**） | **完整保留已通过的 534（含 B6）/ 474（不含 B6）分桶算术，零重叠、零共享池。** | 无全局硬上限；方向对按桶追加，方向错即停。 |
| **总计（含 B0）** | **全流程预算参考（B0–B7c）** | **384**（不含B6: **344**） | **170**（不含B6: **150**） | **554**（不含B6: **494**） | **在保留 534 / 474 基础上净增独立前置选型桶 B0（16+4=20 张）。** | 同上。 |

### 6.2 台账审计与跨动作迭代配额占用硬规则
1. **一图一桶一日志**：每张图元数据必须写入 `bucket_id`、`candidate_id`、`round_idx`、`from_row_id`、`action_name`、`pose_id`、`subject_id`（男模/原女/新女A/新女B）与 `status`（有效评测 / 环境失败重跑），自动校验不得跨桶记账。
2. **预留物理冻结**：所有桶的“独立预留”在台账中物理冻结，仅在对应触发事件发生时解冻。
3. **跨动作迭代配额占用规则（B5）**：单个候选方案在 §7 决策循环中，每次执行 `ITER` 动作（无论停留在同一决策行，还是由某行切换至另一行，例如第 1 轮 `R02` 后全维重检状态切换至 `R04`），均严格从 B5 扣减 **10 张**，并累加至该方案的跨动作全局计数器 `total_rounds_used`。单个候选方案在 B5 的配额硬封顶为 `2 轮 × 10 张 = 20 张`，不因行切换重置计数。

---

## 7 决策表与伪代码（行等价对照）

### 7.1 四维 16 组合完整决策表（仅 A / ITER / E 三类裁决，无第四类暗门）

**前置硬门控（按角色个体独立拆分计算）**：进入下表的每个双人评测批次必须严格满 10 张有效图（B3 固定取批次 S1，B5 每轮新产 10 图）：
* `M = (median_10(male_scores) >= 80) and no_male_deform`
* `F = (median_10(female_scores) >= 80) and no_female_deform`
* `S = (median_10(style_scores) >= 90) and no_body_deform`
* `Z = (zero_bleed_count >= 8)`

**重检铁律与跨动作计数铁律**：
1. 任何 `ITER` 行在产出新 10 张双人图后，**必须完整调用 `evaluate_4d()` 重检全部四维 `M、F、S、Z`（及零变形门控）并重新查表裁决**，严禁只重检 `Z` 或只重检 `Z + S` 即跳至 `A`；**唯一接受入口为 `R01`**。
2. **行切换跨动作累计规则**：每个候选方案同时受单行动作上限（`row_max_rounds`）与**跨动作全局上限（`max_total_rounds = 2`）**双重约束。例如：第 1 轮落入 `R02` 执行 `iterate_mask_isolation`（`total_rounds_used` 变为 1，扣 B5 10 张）；新 10 图全检后状态转入 `R04`（`iterate_isolation_and_style`，该动作已用 0 轮但全局已用 1 轮），则仅允许再执行 1 轮 `R04`（`total_rounds_used` 变为 2，累计扣 B5 20 张）；若全检仍未入 `R01`，触及全局上限 2，立即终止迭代并裁决 **E**。
3. **R13 单动作 1 轮上限适用场景**：仅当 `S = True` 且 `Z = True` 且全集零变形，唯独男、女双人身份分同时低于 80（`M = F, F = F`）时触发，用于快速验证“构图/画风/隔离均健康时，上调 1 档身份权重（如 `0.75 → 0.85`）能否一步拉过 80”。仅给 1 轮机会：若 1 轮后直接进 `R01` 则 **A**；若单边达标转入 `R05` 或 `R09`，受跨动作全局上限 2 约束最多再允许 1 轮单边精调；若仍滞留 `R13`（触及 R13 单动作上限 1）或导致 `S`/`Z` 跌破底线落入多维失败行，立即裁决 **E**。

| 行号 | M（男脸≥80） | F（女脸≥80） | S（风格≥90） | Z（零串位≥8） | 裁决类别 | 迭代动作与单动作上限 | 迭代后全维重检出口（行等价规则） |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **R01** | T | T | T | T | **A** | 无（直接接受） | 唯一接受入口：四维全真且零变形，直接裁决 **A** |
| **R02** | T | T | T | F | **ITER** | `iterate_mask_isolation`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；否则按新行重判，触单动作或全局上限 2 → **E** |
| **R03** | T | T | F | T | **ITER** | `iterate_style_anchor`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；否则按新行重判，触上限 → **E** |
| **R04** | T | T | F | F | **ITER** | `iterate_isolation_and_style`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → **仅当 Z 真、S 真且 M、F 仍保持为真（入 R01）→ A**；否则按新行重判，触上限 → **E** |
| **R05** | T | F | T | T | **ITER** | `iterate_female_plugin_weight`（上限 2 轮，严禁训女模 LoRA） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；耗尽仍仅 F=F（M/S/Z 全真且零变形好看）→ **E（上报用户拍板是否批准女模相似度降级）** |
| **R06** | T | F | T | F | **ITER** | `iterate_isolation_and_female`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；否则按新行重判，触上限 → **E** |
| **R07** | T | F | F | T | **ITER** | `iterate_style_and_female`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；否则按新行重判，触上限 → **E** |
| **R08** | T | F | F | F | **E** | 无（禁止继续迭代） | 三维同败，方向失效 → 立即裁决 **E（停止并上报用户）** |
| **R09** | F | T | T | T | **ITER** | `iterate_male_identity`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；耗尽仍仅 M=F → **E（上报用户是否批准二级换栈：启用 B6 建永久男模 LoRA）** |
| **R10** | F | T | T | F | **ITER** | `iterate_isolation_and_male`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；否则按新行重判，触上限 → **E** |
| **R11** | F | T | F | T | **ITER** | `iterate_style_and_male`（上限 2 轮） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；否则按新行重判，触上限 → **E** |
| **R12** | F | T | F | F | **E** | 无（禁止继续迭代） | 三维同败，方向失效 → 立即裁决 **E（停止并上报用户）** |
| **R13** | F | F | T | T | **ITER** | `iterate_dual_identity_boost`（**上限 1 轮**快速验证） | 产新 10 图（扣 B5 10 张）→ **重检 M、F、S、Z** → 全真（入 R01）→ **A**；若滞留 R13 触单动作上限 1 → **E**；若转单边缺失行且未触全局上限 2 按新行重判 |
| **R14** | F | F | T | F | **E** | 无（禁止继续迭代） | 双人身份与隔离同败，方向失效 → 立即裁决 **E** |
| **R15** | F | F | F | T | **E** | 无（禁止继续迭代） | 双人身份与风格同败，方向失效 → 立即裁决 **E** |
| **R16** | F | F | F | F | **E** | 无（禁止继续迭代） | 四维全败，方向彻底失效 → 立即裁决 **E** |

### 7.2 与决策表逐行等价的伪代码（含按个体拆分的 Stage 2 复测裁决）

```python
from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Tuple


class Verdict(Enum):
    A = "ACCEPT"          # 唯一接受裁决
    ITER = "ITERATE"      # 有上限迭代（中间态，绝不直接放行）
    E = "STOP_ESCALATE"   # 停止并上报用户（无第四类暗门）


def median_10(scores: List[float]) -> float:
    assert len(scores) == 10, "10 图批次中位数必须严格基于 10 张有效图"
    ordered = sorted(scores)
    return (ordered[4] + ordered[5]) / 2.0


def median_5(scores: List[float]) -> float:
    assert len(scores) == 5, "5 图个体批次中位数必须严格基于 5 张有效图"
    ordered = sorted(scores)
    return ordered[2]


@dataclass(frozen=True)
class EvalDualSubset:
    subject_label: str    # 个体标识，如 "orig_female" / "swap_female_A" / "swap_female_B"
    m_median: float       # 男模个体中位数（严禁与女模合并）
    f_median: float       # 该女模个体中位数（严禁与其他女模合并）
    s_median: float       # 风格锚定中位数
    z_count: int          # 零串位张数
    z_threshold: int      # 10 图集为 8；5 图个体集为 4
    no_deform: bool       # 必须为 True：无变胖、无变形、无歪眼
    valid_count: int      # 严格为 10 或 5

    @property
    def flags(self) -> Tuple[bool, bool, bool, bool]:
        assert self.valid_count in (5, 10), "仅允许严格 10 图或 5 图个体批次"
        M = (self.m_median >= 80.0) and self.no_deform
        F = (self.f_median >= 80.0) and self.no_deform
        S = (self.s_median >= 90.0) and self.no_deform
        Z = (self.z_count >= self.z_threshold)
        return (M, F, S, Z)


def evaluate_dual_subset(
    batch_images,
    expected_count: int,
    subject_label: str,
) -> EvalDualSubset:
    """
    强制按角色个体独立评估 M、F、S、Z 四维与零变形前置门控。
    任何单图出现变胖、变形、眼睛歪斜时，该图各维记 0 分且 no_deform=False。
    """
    assert expected_count in (5, 10), "expected_count 仅支持 10（标准双人）或 5（换女单个体）"
    assert len(batch_images) == expected_count, f"必须先由独立预留重跑补足 {expected_count} 张有效图"

    m_scores, f_scores, s_scores = [], [], []
    z_ok = 0
    all_no_deform = True

    for img in batch_images:
        if check_deform_fat_crosseyed(img):  # 变胖 / 变形 / 眼睛歪斜门控
            all_no_deform = False
            m_scores.append(0.0)
            f_scores.append(0.0)
            s_scores.append(0.0)
            continue
        m_scores.append(score_male_face(img))
        f_scores.append(score_female_face(img, subject_label=subject_label))
        s_scores.append(score_style_anchor(img))
        if check_zero_bleed(img):
            z_ok += 1

    calc_median = median_10 if expected_count == 10 else median_5
    z_min = 8 if expected_count == 10 else 4

    return EvalDualSubset(
        subject_label=subject_label,
        m_median=calc_median(m_scores),
        f_median=calc_median(f_scores),
        s_median=calc_median(s_scores),
        z_count=z_ok,
        z_threshold=z_min,
        no_deform=all_no_deform,
        valid_count=len(batch_images),
    )


def evaluate_4d(batch_10_images, subject_label: str = "orig_female") -> EvalDualSubset:
    """用于 §7.1 决策表的标准 10 图四维评估封装。"""
    return evaluate_dual_subset(
        batch_images=batch_10_images,
        expected_count=10,
        subject_label=subject_label,
    )


# 逐行等价映射表：严格一一对应 §7.1 的 R01 - R16
# 格式: (M, F, S, Z) -> (row_id, verdict, action_name, row_max_rounds)
DECISION_TABLE_16 = {
    (True,  True,  True,  True ): ("R01", Verdict.A,    None,                           0),
    (True,  True,  True,  False): ("R02", Verdict.ITER, "iterate_mask_isolation",       2),
    (True,  True,  False, True ): ("R03", Verdict.ITER, "iterate_style_anchor",         2),
    (True,  True,  False, False): ("R04", Verdict.ITER, "iterate_isolation_and_style",  2),
    (True,  False, True,  True ): ("R05", Verdict.ITER, "iterate_female_plugin_weight", 2),
    (True,  False, True,  False): ("R06", Verdict.ITER, "iterate_isolation_and_female", 2),
    (True,  False, False, True ): ("R07", Verdict.ITER, "iterate_style_and_female",     2),
    (True,  False, False, False): ("R08", Verdict.E,    None,                           0),
    (False, True,  True,  True ): ("R09", Verdict.ITER, "iterate_male_identity",        2),
    (False, True,  True,  False): ("R10", Verdict.ITER, "iterate_isolation_and_male",   2),
    (False, True,  False, True ): ("R11", Verdict.ITER, "iterate_style_and_male",       2),
    (False, True,  False, False): ("R12", Verdict.E,    None,                           0),
    (False, False, True,  True ): ("R13", Verdict.ITER, "iterate_dual_identity_boost",  1),
    (False, False, True,  False): ("R14", Verdict.E,    None,                           0),
    (False, False, False, True ): ("R15", Verdict.E,    None,                           0),
    (False, False, False, False): ("R16", Verdict.E,    None,                           0),
}


def decide_dual_batch(
    candidate_id: str,
    workflow_cfg,
    b3_batch_s1_10,
    max_total_rounds: int = 2,
) -> Tuple[Verdict, str, EvalDualSubset, int]:
    """
    核心决策循环（输入严格限定为 B3 主决策批次 S1 的 10 张图）：
    1. 任何迭代产生新 10 图后，必须调用 evaluate_4d() 全量重检 M、F、S、Z + 零变形。
    2. 双重上限：单行动作上限 row_max_rounds 与跨动作全局上限 max_total_rounds=2。
       例如 R02 执行 1 轮后切换至 R04，total_rounds_used 保持累计（不重置），最多再执行 1 轮。
    3. 每次迭代严格从独立桶 B5 扣减 10 张，单候选方案 B5 消耗封顶 20 张。
    """
    current_eval = evaluate_4d(b3_batch_s1_10, subject_label="orig_female")
    total_rounds_used = 0
    action_rounds_used: Dict[str, int] = {}
    b5_images_consumed = 0

    while True:
        M, F, S, Z = current_eval.flags
        row_id, verdict, action_name, row_max_rounds = DECISION_TABLE_16[(M, F, S, Z)]

        # 唯一接受出口 R01
        if verdict == Verdict.A:
            return (Verdict.A, f"{row_id}: 四维全真且零变形，接受", current_eval, b5_images_consumed)

        # 方向失效行（R08, R12, R14, R15, R16）立即停机
        if verdict == Verdict.E:
            return (Verdict.E, f"{row_id}: 多维同败，方向失效，停止并上报用户", current_eval, b5_images_consumed)

        # 核查双重轮次上限（跨动作全局上限 2 OR 单行动作上限）
        used_for_action = action_rounds_used.get(action_name, 0)
        if total_rounds_used >= max_total_rounds or used_for_action >= row_max_rounds:
            if row_id == "R05" and current_eval.no_deform and current_eval.s_median >= 90.0:
                reason = (
                    "R05 迭代耗尽：M/S/Z 达标且零变形好看，仅女模 F 未达 80；"
                    "停止并上报用户拍板是否批准女模相似度降级条款"
                )
            elif row_id == "R09":
                reason = (
                    "R09 迭代耗尽：F/S/Z 达标，仅男模 M 未达 80；"
                    "停止并上报用户是否批准二级换栈（启用独立桶 B6 构建永久男模 LoRA）"
                )
            else:
                reason = (
                    f"{row_id} ({action_name}) 触及轮次上限"
                    f"(total={total_rounds_used}/{max_total_rounds}, action={used_for_action}/{row_max_rounds})，"
                    "停止并上报用户"
                )
            return (Verdict.E, reason, current_eval, b5_images_consumed)

        # 执行定向迭代：严格从 B5 扣减 10 张，产出全新 10 张双人评测图
        workflow_cfg, new_batch_10 = run_iteration_action(
            candidate_id=candidate_id,
            from_row_id=row_id,
            action_name=action_name,
            workflow_cfg=workflow_cfg,
            bucket_id="B5",
            round_idx=total_rounds_used + 1,
        )
        total_rounds_used += 1
        action_rounds_used[action_name] = used_for_action + 1
        b5_images_consumed += 10

        # 铁律：产生任何新图后必须全量重检 M、F、S、Z + 零变形，严禁只检 Z 或 Z+S 放行
        current_eval = evaluate_4d(new_batch_10, subject_label="orig_female")


def evaluate_stage2_retest(
    single_male_10,
    single_female_10,
    dual_orig_10,
    dual_swap_female_a_5,
    dual_swap_female_b_5,
) -> Tuple[Verdict, str]:
    """
    Stage 2 完整 40 图复测裁决（严格按个体拆分统计，严禁合并中位数）：
    - B7a 单人 20：男模 10 图与原女模 10 图分别统计。
    - B7b 双人原女 10：男模 M 与原女模 F 分别统计 10 图中位数。
    - B7c 换女 10：强制拆分为新女模 A（5 图）与新女模 B（5 图）两个独立子样本，
      分别计算各自 5 图中位数（F_swap_A >= 80 且 F_swap_B >= 80）与各自 Z >= 4/5，
      严禁将 10 张合并计算中位数掩盖单人失败！
    """
    assert len(single_male_10) == 10 and len(single_female_10) == 10, "B7a 必须严格满男10+女10"
    assert len(dual_orig_10) == 10, "B7b 必须严格满 10 图"
    assert len(dual_swap_female_a_5) == 5, "B7c 新女模 A 必须严格满 5 图"
    assert len(dual_swap_female_b_5) == 5, "B7c 新女模 B 必须严格满 5 图"

    # 1. B7a 单人 20（男、女个体分别统计，严禁合并）
    sm_no_deform = all(not check_deform_fat_crosseyed(x) for x in single_male_10)
    sf_no_deform = all(not check_deform_fat_crosseyed(x) for x in single_female_10)
    sm_m_med = median_10([0.0 if check_deform_fat_crosseyed(x) else score_male_face(x) for x in single_male_10])
    sm_s_med = median_10([0.0 if check_deform_fat_crosseyed(x) else score_style_anchor(x) for x in single_male_10])
    sf_f_med = median_10([0.0 if check_deform_fat_crosseyed(x) else score_female_face(x, "orig_female") for x in single_female_10])
    sf_s_med = median_10([0.0 if check_deform_fat_crosseyed(x) else score_style_anchor(x) for x in single_female_10])

    sm_ok = sm_no_deform and (sm_m_med >= 80.0) and (sm_s_med >= 90.0)
    sf_style_ok = sf_no_deform and (sf_s_med >= 90.0)
    sf_ok = sf_style_ok and (sf_f_med >= 80.0)

    # 2. B7b 双人原女 10（全四维检验）
    dual_orig_eval = evaluate_dual_subset(dual_orig_10, expected_count=10, subject_label="orig_female")
    dual_orig_ok = all(dual_orig_eval.flags)

    # 3. B7c 换女 10（强制按 2 位全新女模个体分别检验、分别裁决，严禁合并！）
    swap_a_eval = evaluate_dual_subset(dual_swap_female_a_5, expected_count=5, subject_label="swap_female_A")
    swap_b_eval = evaluate_dual_subset(dual_swap_female_b_5, expected_count=5, subject_label="swap_female_B")
    swap_a_ok = all(swap_a_eval.flags)
    swap_b_ok = all(swap_b_eval.flags)
    b7c_ok = swap_a_ok and swap_b_ok

    if sm_ok and sf_ok and dual_orig_ok and b7c_ok:
        return (
            Verdict.A,
            "Stage 2 全部 40 图（B7a 单人男10/女10、B7b 双人原女10、B7c 新女模A 5图 + 新女模B 5图）"
            "均按个体拆分四维达标且零变形，验收通过",
        )

    # 专项 E 上报分支：仅女模个体相似度未达 80，其余 M/S/Z 与全集 40 图零变形好看全部达标
    om, of, os_, oz = dual_orig_eval.flags
    am, af, as_, az = swap_a_eval.flags
    bm, bf, bs, bz = swap_b_eval.flags

    all_non_female_dims_ok = (
        sm_ok
        and sf_style_ok
        and (om and os_ and oz and dual_orig_eval.no_deform)
        and (am and as_ and az and swap_a_eval.no_deform)
        and (bm and bs and bz and swap_b_eval.no_deform)
    )
    any_female_shortfall = (not sf_ok) or (not of) or (not af) or (not bf)

    if all_non_female_dims_ok and any_female_shortfall:
        return (
            Verdict.E,
            "Stage 2 仅女模个体相似度未达 80（"
            f"orig_single_F={sf_f_med:.1f}, orig_dual_F={dual_orig_eval.f_median:.1f}, "
            f"swap_A_F={swap_a_eval.f_median:.1f}, swap_B_F={swap_b_eval.f_median:.1f}），"
            "男脸/风格/零串位及全集 40 图零变形好看均达标；"
            "停止并上报用户拍板是否批准女模相似度降级条款",
        )

    return (
        Verdict.E,
        f"Stage 2 复测未通过（sm_ok={sm_ok}, sf_ok={sf_ok}, "
        f"dual_orig={dual_orig_eval.flags}, "
        f"swap_A={swap_a_eval.flags}[F={swap_a_eval.f_median:.1f}], "
        f"swap_B={swap_b_eval.flags}[F={swap_b_eval.f_median:.1f}]）；停止并上报用户",
    )
```

---

## 8 门控 Gate 1 / Gate 2、换栈触发与停止条件

### 8.1 Gate 1（拆分为计划文档终审 Gate 1A 与云端 T1 实机放行 Gate 1B，消除执行时序张力）

* **Gate 1A（计划文档终审门控，租卡建环前审）**：
  1. **版本与参数锁定**：`Python 3.12.10`、`torch==2.6.0+cu124`、`insightface==0.7.3`、预锁定主底模 `Animagine XL 4.0 Opt`、`1216×832`、扫表起点（人物 `0.75` / 风格 `0.50` / `euler_ancestral` / `CFG 5.0` / `28 steps`）、D2 四类掩码优先级与实名节点参数、显存卸载梯子、内容安全底线均已成文写死，无未定义代号 N7。
  2. **数学与代码自洽**：16 行决策表与伪代码逐行等价，R01 为唯一 A 入口；B7c 按 2 位女模各自 5 图独立裁决，无合并中位数漏洞；所有分桶算术闭合（主实验 534/474，含 B0 为 554/494）。
* **Gate 1B（云端 T1 实机放行门控，租卡建环后、启动 Stage 1 实验前审）**：
  1. **云端 6 份锁/核验文件齐备**：`locks/requirements-py312-linux.lock`、`requirements-py312-common.txt`、`sdist-sha256.lock`、`nodes-py312.lock`、`models-sha256.lock`、`nodes-object-info.json` 全部回填真实哈希与 40 位 commit SHA，且未修改已锁定版本号。
  2. **节点实测存在与 1 步干跑**：§4.4 所选路径节点均已在云端 `/object_info` 验证存在并完成 1 步干跑；若某第三方节点不可用，已切换至表内确定性替代方案并落档。
  3. **资产归位**：图 1、图 2、初始图 3、2 位全新换女图 3、10 套双人 OpenPose 骨架与 3 组固定种子表核验归位。

### 8.2 Gate 2（对抗终审门控，验收前审）
1. **数学与台账审计**：复核每张图像元数据 `bucket_id` 与 `subject_id`，确认 B7a（20）、B7b（10）、B7c（新女模 A 5 + 新女模 B 5）未被任何训练集挪用，且各子集严格按满额张数计算中位数与 Z。
2. **换女零训练与个体拆分审计**：核实 B7c 的 2 位全新女模完全以单张图 3 零训练方式生成，无任何临时 LoRA 或 40 图微调痕迹；**重点复核新女模 A 与新女模 B 各自的 5 图中位数（`F_swap_A ≥ 80` 且 `F_swap_B ≥ 80`）与各自零串位（`Z ≥ 4/5`），严查是否存在合并 10 张掩盖单人失败**。
3. **反挑图与显存梯子审计**：比对 B4 重跑日志与 OOM 卸载日志，确认无变形/歪眼/串位失败图被伪装成环境崩溃重跑，且显存梯子启用后未改动任何采样参数。
4. **跨平台回迁审计**：核查本地独立 `Python 3.12.10 venv`（绕过秋叶）已产出 `locks/requirements-py312-win.lock` 并通过跨平台比对；若本地因 `insightface` 编译失败触发“环境失败，未测”，核实已按 §2.3 阻断 T3 并呈交用户审批而非强行宣称回迁通过。

### 8.3 三级换栈路线的触发条件与执行流程（未达 80 换栈或停，绝不私自降线）
当实测未能稳定达到硬底线（M/F ≥ 80、S ≥ 90、Z 达标）时，严禁私自下调阈值，必须按以下三级换栈阶梯执行：
1. **一级换栈（同底座下切换身份插件臂）**：
   * **触发条件**：某候选臂在 B1a 淘汰、B2 双路径均败、或 B3/B5 触 E。
   * **执行流程**：自动切至其余存活候选臂（Arm 1–4 其余未淘汰臂）继续横向测量，不中断总任务。
2. **二级换栈（条件启用 B6：永久男模 LoRA + 女模零训练插件混合栈）**：
   * **触发条件**：全部纯插件候选臂均未达 `R01`，且最优臂在 B5 迭代耗尽时落入 **`R09`**（仅男模 `M < 80`，而女模 `F ≥ 80`、风格 `S ≥ 90`、零串位 `Z ≥ 8` 且零变形）。
   * **执行流程**：先触发裁决 **E** 停机上报；**经用户书面批准后**解冻独立条件桶 B6 构建永久复用男模 LoRA（严禁对女模训 LoRA），挂载后以“男模 LoRA + 女模单图插件”混合栈重走 B3/B5 达标验证，通过后进入 Stage 2（B7a/B7b/B7c）独立复测。
3. **三级换栈（跨模型架构重立项）**：
   * **触发条件**：B0 四底模全败；或 Stage 1 全部纯插件臂（及已批准的二级混合栈）均触 E；或 Stage 2 复测在非女模单独降级情形下失败。
   * **执行流程**：**立即裁决 E 终止当前 SDXL/Illustrious 任务栈**，严禁在 v10 内私自换用 Flux / SD3.5 等未锁定架构；提交完整证伪报告，由用户决定终止项目或另行立项启动新架构计划。

### 8.4 全局方向错即停条件（触发任一条即刻裁决 E 并上报用户）
无论当前已消耗多少配额，触发以下任一条立即停机：
1. **底模全败**：B0 选型中 4 个平行底模全部出现严重变形或风格中位数 S < 80。
2. **单人全崩**：全部 4 条插件臂在 B1a 单人基线均无法避免严重变形/歪眼，或 S 均低于 80。
3. **隔离全溃**：所有存活臂的 D1（含最多 2 轮调整）与 D2（含最多 2 轮调整）在 B2 预检双双失败。
4. **正式组与迭代全员触 E**：全部入围方案在 B3 与 B5（跨动作上限 2 轮）后均触 E。
5. **云端系统性环境阻断或显存熔断**：云端 `insightface==0.7.3` 源码编译失败无法修复，或核心插件不可解冲突导致全臂标“环境失败，未测”，或显存卸载梯子达到 **L4（熔断停机）**。
6. **质感/几何不可逆塌陷或内容安全触发**：尝试提分导致图 1 厚涂质感不可逆写实化（S 持续 < 90）、人物反复变胖歪眼，或触发 §0.5 内容安全红线。

---

## 9 风险、证据诚实与未解决项

| 风险编号 | 风险描述 | 诚实评估与应对策略 |
| :--- | :--- | :--- |
| **Risk 1** | **动漫厚涂 + 双人 + 插件无法稳定达到 face ≥ 80** | 无公开可复现证据支撑该组合必达 80 分（Apatero 95% 仅限写实单人）。应对：不预设成功，以 Stage 1 客观测量定生死；达不到则按 §8.3 走换栈或停机，仅女模 F 短板且守住 S ≥ 90 与零变形好看时，经 E 交用户拍板。 |
| **Risk 2** | **InsightFace 在动漫厚涂脸上的检出率与打分漂移** | `antelopev2` / `buffalo_l` 主要基于写实人脸训练，在厚涂动漫脸上可能漏检或分数偏低。应对：B1a 首轮即实测检出率与分数分布，检出率不足立即触发熔断上报校准标尺，绝不捏造分数。 |
| **Risk 3** | **纯二值硬掩码边界接缝与紧密互动孔洞** | 废除 8px 羽化后，D1/D2 边界可能出现轻微硬边；形态学闭运算补内部细碎孔洞时可能侵占邻域。应对：像素空间 `ImageCompositeMasked` 回贴配合内部安全缩进（≤ 2px），并将边界效果列入 Stage 1 验证项。 |
| **Risk 4** | **SDXL VAE 反复编解码导致细节糊化与色偏** | D2 经 VAE 编解码必然有损（无法实现 ≤ 1/255）。应对：强制像素空间二值回贴保证掩码外像素差为 0，并在 B1b 标定最优去噪收敛窗。 |
| **Risk 5** | **本地 Windows `insightface==0.7.3` sdist 编译失败** | Windows 缺少匹配 MSVC 工具链易编译失败。应对：T1→T2 云端先行不被阻塞；本地失败立即标“环境失败，未测”，不破坏秋叶、不降级、不造假，阻断 T3 并保留云端结果上报用户。 |
| **Risk 6** | **高分辨率多插件叠加触发 OOM** | 双人插件叠加显存占用高。应对：默认 L0 全显存，仅 OOM 时按 §2.5 四档梯子逐级卸载，不改采样参数，L4 失败即停机。 |

---

## 10 交付物与验收清单

任务通过 Gate 2 后，须交付以下完整资产包：
1. **跨平台锁定包（`locks/` 目录 7 文件 + 比对报告）**：
   * `locks/requirements-py312-linux.lock`
   * `locks/requirements-py312-win.lock`（若 T3 受阻则附本地“环境失败，未测”阻断报告）
   * `locks/requirements-py312-common.txt`
   * `locks/sdist-sha256.lock`
   * `locks/nodes-py312.lock`
   * `locks/models-sha256.lock`
   * `locks/nodes-object-info.json` 与跨平台比对脚本报告。
2. **可复现工作流资产**：
   * 最终优胜 ComfyUI 工作流 JSON（显式标注图 1 / 图 2 / 图 3 输入槽位与冻结采样参数，支持单图替换图 3 零训练即插即用）。
   * 若触发并获批 B6，交付永久男模 LoRA 权重及 SHA256；绝不附带任何女模 LoRA。
   * 固定 10 套双人 OpenPose 骨架模板与（若启用）静态二值三分划掩码集。
3. **完整测量、个体拆分统计与台账证据包**：
   * B0 底模选型、B1a 单人基线、B1b D2 去噪收敛窗标定、B2 双路径预检、B3 双人正式组（S1/S2/S3 完整标注）及 B5 跨动作迭代完整 CSV 与样图索引。
   * Stage 2 独立 40 图复测完整交付（B7a 男 10/女 10 分算、B7b 双人原女 10、B7c 新女模 A 5 图与新女模 B 5 图**按个体分算中位数与 Z 明细**、零变形核查表）。
   * 按桶实耗对账单（含每图 `bucket_id`/`subject_id`、B4 故障日志与显存卸载梯子触发日志）。
4. **最终裁决报告**：明确给出 **A（验收通过）** 或 **E（停止并上报用户，附根因数据与三级换栈或女模降级拍板项）**。

---

## 尚待验证清单

以下 8 项在 v10 计划定稿时尚未经云端实机或实验确认，每项均绑定明确的 Stage 1 验证节点与失败熔断规则（彻底补齐 v9 中断的第 5 项及以后全部内容）：

1. **第三方节点存在性、端口签名与版本兼容性**（`AttentionCouple`、`ComfyUI-Impact-Pack`、`DWPreprocessor` 及 IPAdapter / FaceID / PuLID / InstantID 在 `Python 3.12.10` + `torch==2.6.0+cu124` + `insightface==0.7.3` 下的实机加载与 1 步干跑）。
   * **验证节点**：T1 建环与 Gate 1B 放行门控（核验 `locks/nodes-object-info.json`）。
   * **失败熔断规则**：`AttentionCouple` 失败退回核心 `ConditioningSetMask + ConditioningCombine`；`Impact-Pack` / `DWPreprocessor` 失败退回静态二值掩码 / 静态 OpenPose PNG；任一插件臂无法加载标“环境失败，未测”并剔除；若全部 4 臂均不可加载，立即熔断裁决 **E** 停机。
2. **底模与目标厚涂画风的基础适配性**（`Animagine XL 4.0 Opt` 对 `Pony`、`WAI`、`NoobAI` 在 `1216×832` 下的零变形与图 1 风格贴合度）。
   * **验证节点**：Stage 1 前置桶 **B0**（16+4 图）。
   * **失败熔断规则**：单底模出现 ≥ 1 张严重变形或 S < 80 即淘汰；4 底模全部淘汰立即熔断裁决 **E** 停机（触发三级换栈评估）。
3. **`insightface==0.7.3`（`antelopev2` / `buffalo_l`）在动漫厚涂脸上的真实检出率与分数分布**。
   * **验证节点**：Stage 1 **B1a** 单人基线首轮（男 6 + 女 6）。
   * **失败熔断规则**：若在清晰动漫正面单人图上检出率低于 80%（两模型均漏检），立即熔断暂停评分，上报用户校准客观评测标尺，严禁人工估算填分。
4. **四条候选插件臂在胜出主底模下的单人兼容表现、风格保真与变形率**。
   * **验证节点**：Stage 1 **B1a** 单人基线（按男、女个体分别统计 6 图中位数）。
   * **失败熔断规则**：任一臂在任一单人个体上出现严重变形/歪眼或 S 中位数 < 80 直接淘汰；4 臂全淘汰立即熔断裁决 **E**。
5. **D2 局部重绘去噪强度收敛窗标定与像素回贴前掩码外 PSNR / SSIM 工程基线**（补齐 v9 中断项）：
   * **标定方案**：在独立桶 **B1b** 对前 2 臂 × 2 姿势 × 3 档去噪（`0.35 / 0.45 / 0.55`）× 2 种子（24 图）执行扫描，必要时启用预留 8 图加密中间档（`0.40 / 0.50`），锁定“身份可写入、画风不崩塌、无明显边界断层”的连续去噪区间，并记录像素回贴前的潜空间 `Latent L1 Diff` 与解码后掩码外 `PSNR / SSIM` 观测基线。
   * **验证节点**：Stage 1 **B1b**（24+8 图）。
   * **失败熔断规则**：若全部扫描档位均无法同时避免“特征写不进”与“边界割裂/畸变”，判定 D2 无可用收敛窗，直接淘汰 D2 路径；若 D1 在 B2 亦 2 轮失败，立即熔断裁决 **E**。
6. **严格二值三分划掩码在双人紧密互动姿势下的边界接缝及形态学闭运算侵占影响**。
   * **验证节点**：Stage 1 **B2** 双路径隔离预检（16+32 图）。
   * **失败熔断规则**：若纯二值掩码及 ≤ 2px 内缩平滑在 2 轮调整内仍产生明显可见接缝或闭运算导致跨人串位（不满足零串位），淘汰对应路径；D1 与 D2 双双 2 轮失败立即熔断裁决 **E**。
7. **单张图 3 零训练插件在更换 2 位全新女模时的真实个体 `F_swap` 上限与视觉稳定性**。
   * **验证节点**：Stage 2 **B7c** 换女泛化复测（新女模 A 5 图与新女模 B 5 图分别验算）。
   * **失败熔断规则**：任一位全新女模个体 F 中位数 < 80 或 Z < 4/5 或出现任意变形，B7c 立即判不通过并触发 **E**（若仅个体 F 未达 80 且其余全达标、零变形好看，上报用户拍板降级特例；否则停机评估换栈）。
8. **本地 Windows 独立 `Python 3.12.10 venv` 中 `insightface-0.7.3.tar.gz` 的 MSVC 源码编译通过性及本地显存表现**。
   * **验证节点**：云端收敛后的 **T3** 本地回迁与 Gate 2 跨平台审计。
   * **失败熔断规则**：本地编译失败立即标记“环境失败，未测”，阻断 T3 本地回迁验收（不破坏秋叶、不降级、不造假），保留云端 T2 有效成果并上报用户决策；本地显存 OOM 按 §2.5 梯子执行，达 L4 熔断阻断本地运行并上报。

---
---

## 甲、v10 自核对表（计划正文之外）

| 优先级与整改条目 | 核心要求落实摘要 | 落实章节 |
| :--- | :--- | :--- |
| **P0-1：B7c 按女模个体拆分统计** | 2 位全新女模各 5 张分别计算 `F_swap_A` / `F_swap_B`（5 图中位数 ≥ 80）与各自 `Z ≥ 4/5`，严禁合并 10 张求中位数；写入 70×5 + 90×5 合并为 80 的反例；同步更新 §5 表格、§6 B7c 说明、§7.2 `evaluate_stage2_retest` 与 §8.2 换女审计。 | §0.2、§5.1、§5.2、§6.1、§7.2、§8.2 |
| **P0-2：环境锁定写死具体版本号与本地失败处置** | 云端 Linux 与本地 Windows 均写死 `Python 3.12.10` + `torch==2.6.0+cu124` / `torchvision==0.21.0+cu124` / `torchaudio==2.6.0+cu124` 及核心包版本；给出全部 7 份锁文件完整路径、格式、URL、T1 采集命令与“填哈希不改版本”声明；写死本地 Windows `insightface` 编译失败不破秋叶、不降级、不造假、标“环境失败，未测”、阻断 T3、保留云端 T2 并上报，云端失败仍为方向错即停。 | §2.1、§2.2、§2.3、§2.4、§8.1、§8.2、§8.4 |
| **P0-3：主底模与核心实验规则补齐** | 预锁定主底模 `Animagine XL 4.0 Opt`（含文件名、官方 URL、SHA256 栏位、`1216×832`）；写死冻结起点参数（人物 `0.75`、风格 `0.50`、`euler_ancestral`、`normal`、`CFG 5.0`、`28 steps`、`CLIP Skip 2`）及另列扫表范围；补全 D2 四类掩码优先级、3 步重绘顺序及实名节点参数（废除未定义代号 N7）；写明 B2 16 图非决策表边界及 B3 每臂 30 图拆 S1/S2/S3（S1 进决策表）；补全 L0–L4 显存卸载梯子（默认关闭、仅 OOM 启用、L4 停机、不改采样参数）；成年人外观底线词仅写入第 0.5 节内容安全底线处，全文出现次数为 **1 次**；完整补齐尚待验证清单第 5–8 项。 | §0.5、§2.5、§3.1、§3.3、§4.2、§4.4、§8.4、尚待验证清单 |
| **P1：双路径配额、行切换计数、D2 收敛窗、换栈、单图 LoRA 裁决** | 核实并写明 B2 48 张（首轮 16 + 双路径 2 轮预留 32）与 B5 80 张（≤ 4 方案 × 全局 2 轮 × 10 图 = 80）精确闭合；明确 R02 转 R04 等行切换场景的跨动作全局累计计数（不重置，上限 2）；补齐 B1b 去噪收敛窗标定方案与每项验证节点/熔断规则；明确三级换栈触发条件与流程；正式删除单图直训 LoRA 对照并修正第 4 条主张表述。 | §0.4、§3.3、§6.1、§6.2、§7.1、§7.2、§8.3、尚待验证清单 |
| **P2：全身份指标个体拆分与 R13 / 跨动作规则** | 将个体拆分统计推广至 B1a、B3、B7a、B7b、B7c 全部身份类指标；明确 R13 单动作 1 轮快速验证上限的适用场景，补全决策循环跨动作迭代在 B5 的配额占用规则（每轮扣 10 张、单方案封顶 20 张）。 | §0.2、§3.3、§5.1、§6.2、§7.1、§7.2 |
| **协调员补漏：前置底模选型程序（B0）** | 在 §3.1.1 补回 Animagine XL 4.0 Opt 对 Pony、WAI、NoobAI 的平行底模选型（2 姿势 × 2 种子 = 每底模 4 图，共 16 图 + 预留 4 图 = 独立桶 B0 20 张）；明示原主实验台账 534/474 保留不变，计入 B0 后全流程参考总额变为 554（含 B6）/ 494（不含 B6）；写明淘汰与胜出锁定标准。 | §3.1.1、§3.3、§6.1、§8.4 |

---

## 乙、仍未验证的事项短清单（计划正文之外）

1. **云端第三方节点实机存在性、端口签名及 1 步干跑兼容性**（`AttentionCouple`、`ComfyUI-Impact-Pack`、`DWPreprocessor`、IPAdapter / FaceID / PuLID / InstantID）——验证节点：**T1 建环 / Gate 1B**。
2. **全部 7 份锁文件中 `insightface-0.7.3.tar.gz` SHA256、节点 40 位 commit SHA 与全部模型/权重 SHA256 的实机计算与回填**——验证节点：**T1 建环 / Gate 1B**。
3. **Animagine XL 4.0 Opt 与 Pony、WAI、NoobAI 四平行底模的基础厚涂适配性与零变形表现**——验证节点：**Stage 1 桶 B0**。
4. **`insightface==0.7.3`（`antelopev2` / `buffalo_l`）在目标动漫厚涂画风上的人脸检出率与分数分布**——验证节点：**Stage 1 桶 B1a**。
5. **四条身份插件臂在胜出主底模下的单人个体基线表现与变形率**——验证节点：**Stage 1 桶 B1a**。
6. **D2 局部重绘去噪强度 3 档（`0.35 / 0.45 / 0.55`）收敛窗及像素回贴前掩码外 PSNR / SSIM 基线**——验证节点：**Stage 1 桶 B1b**。
7. **严格二值三分划掩码在双人紧密互动姿势下的边界接缝及形态学闭运算侵占影响**——验证节点：**Stage 1 桶 B2**。
8. **单图零训练插件在 2 位全新女模上的个体 `F_swap` 上限及稳定性**——验证节点：**Stage 2 子桶 B7c**。
9. **本地 Windows 独立 `Python 3.12.10 venv` 编译 `insightface==0.7.3` sdist 通过性及本地显存占用**——验证节点：**T3 本地回迁 / Gate 2**。