# ComfyUI 任务 01 — Gate 1 重启问题 3 决策备忘：云端环境怎么对齐秋叶 v3.2

- 日期：2026-12-02（温哥华 2026-12-01 晚），修订 2026-12-02 14:07 CST（加入显存不够时的卸载兜底，用户批准问题 3 时追加）
- 问题：显卡锁死 RTX 5070 Ti 16G 之后，云端（Vast.ai）环境和秋叶 v3.2 之间还差什么，怎么对齐？
- 结论先说：**选 C）混合、分阶段：云端先不追秋叶的版本号，先跑通功能。主路线是“Vast 官方模板原样用（Python 3.12）+ 按清单只装必须的节点/模型”，InsightFace 先测新版 2.1，装不上就走已定的 Plus 退路；只有某节点明确要求 Python 3.13 / Torch 2.13 时，才升级到 3.13 venv，绝不在第一天就自建 Docker 镜像。**
- **追加 2026-12-02 14:07 CST（用户批准问题 3 时追加，见 §5.5）：显存不够时有一条卸载兜底——把不用的模型放到系统内存（CPU RAM）里，显存只留正在算的那部分，等效容量变大，但会变慢。只是兜底，不是主路线；只有报 OOM 时才开，不要一开始就开。**
- 本备忘只定问题 3，不定单图 LoRA（问题 1，已批）、双人遮罩（问题 2，已修订）、验收量化（问题 4）、Animagine vs Pony（问题 5）。
- 前提已定：问题 1 混合 C（先 IPAdapter+FaceID，后训 LoRA）；问题 2 男锁死、女可换。硬件已锁死（用户 2026-12-02 14:03 CST）：**RTX 5070 Ti 16G，CPU 和显存不是大问题，就按这个锁。本备忘不再问他选显卡。**
- 只做文字讨论，不下载、不租卡、不执行。明天早上温哥华时间租卡后，在云端按 §4 的顺序验证。

## 0. verdict（裁决）

**C）混合三步，先功能、后版本号：**

- **第 1 步（明天租卡后先做，约 1–2 小时）：C + A' —— 官方模板原样用，不升级 Python。** 用 Vast 官方 ComfyUI 模板（`vastai/comfy`，端口 8188，工作区 `/workspace`，ComfyUI-Manager 预装），**不把它的 Python 3.12 升级到 3.13.11**。按最终方案 §3 MUST 组装节点、下载模型，先跑一张 Animagine 纯文生图冒烟测试，证明底模 + 采样 + VAE 这条主链是通的。版本号对齐的目标是“同一套节点、同一批模型、同一张工作流能跑出同一张图”，不是“Python 小版本号逐字相同”。
- **第 2 步（同一天接着做，约 30 分钟，只测不死磕）：D1 —— InsightFace 先测新版 2.1。** `pip install insightface` 装新版（2.1，见 §2），再测 `FaceAnalysis` 能不能加载 `buffalo_l` / `antelopev2`、能不能认出图 2 / 图 3 的脸、FaceID 节点能不能加载。**测得通就用，测不通就停，最多给 60 分钟**，不要现场编译、不要到处找第三方轮子。测不通的后果已在问题 1 定好：只用 IPAdapter-Plus（B1），FaceID / InstantID / PuLID 那一档当天不跑，不算任务失败。
- **第 3 步（只有第 1–2 步证明“某节点明确要求 3.13 / 2.13”时才开）：B 的轻量版 —— 新建一个 Python 3.13 venv，不动模板自带的 3.12。** 用 `uv` / `venv` 另建 `py313` 环境，装 Torch 2.13.0+cu130，clone ComfyUI v0.30.2 指定 tag，重装节点，重跑冒烟测试。**不自建 Docker 镜像、不推镜像仓库**，除非第 3 步跑通且后面还要反复租同一套环境——那时再把跑通的环境存成 Vast “My Templates” + `PROVISIONING_SCRIPT`，留给以后复用。
- **兜底（不是第 4 步，只有报 OOM 时才开，见 §5.5）：显存不够 → 卸载到系统内存。** 默认已开的 Dynamic VRAM + 异步卸载先顶着；真报 OOM 时按梯子一级一级加（先工作流内降级，再 `--disable-smart-memory` / `--cache-none`，再 `--novram`），每级只测一张图，记下时间和显存峰值。不要一开始就开最狠的一档。
- **否决：A 原版（现场把模板 Python 从 3.12 就地升级到 3.13.11）和 B 全量版（第一天就自建 Docker 镜像、原样复刻秋叶 v3.2）。** 前者最容易把模板自带的 supervisor / ComfyUI 服务搞坏，且回退困难；后者第一天就要花 1–2 小时以上的租卡时间去建镜像，建好了还不一定比模板快。两者都不是“先出图”的路。

## 1. 锁死显卡之后，到底还剩什么问题（先列清单，再一条一条过）

用户问得对：显卡锁死后，CPU 和显存确实不是大问题。剩下的对齐点不是显卡，是下面 6 条，按“堵不堵死主路线”排：

| # | 对齐点 | 堵不堵主路线 | 本备忘的结论 |
|---|---|---|---|
| 1 | Python 版本：秋叶 3.13.11 vs Vast 模板 3.12 | 不堵 | 官方说 3.12 是 3.13 的回退版，核心能跑；先不升级（§2） |
| 2 | Torch / CUDA：秋叶 2.13.0+cu130 vs Vast 模板 2.10.0+cu130 | 不堵主链，个别节点未核实 | 先用模板的 2.10 跑冒烟，节点报错再升级（§2） |
| 3 | ComfyUI 核心：秋叶 v0.30.2 vs Vast 模板自动重建版 | 不堵 | 租卡时在版本下拉里挑最接近 v0.30.2 的 tag，记下实际版本号（§2） |
| 4 | InsightFace / ReActor：有没有 Python 3.13 的 Linux 预编译包 | **只堵 FaceID / InstantID / PuLID，不堵主路线** | 先测 2.1，60 分钟上限，失败走 Plus 退路（§2、§3-D） |
| 5 | 操作系统：秋叶是 Windows 包（.exe 启动器），Vast 是 Linux Docker | 不堵云端，堵“原样搬包” | 云端只抄节点清单 + 工作流 + 模型，不搬 .exe（§2） |
| 6 | 节点版本漂移 + 本地回迁：云端 Manager 装的节点，和本地秋叶包预装的版本可能不一样 | 不堵云端第一天，堵“搬回本地”那一步 | 每天记 `pip freeze` + 节点清单 + 工作流 JSON，留给本地对账（§4） |
| 7 | 显存不够时的卸载：16G 显存装不下“底模 + IPAdapter + FaceID + ControlNet + 放大”全链路时怎么办 | **不堵主路线，是兜底** | 默认的 Dynamic VRAM 已在卸载；真报 OOM 时按 §5.5 的梯子一级一级加，不要一开始就开 |

**一句话回答用户的问题：锁了显卡之后，团队的意见是——没有新的大问题，只剩上面这 7 条，其中真正要动手测的只有第 4 条（InsightFace）和第 7 条（只在报 OOM 时才测的卸载梯子），其他 5 条都是“先记下实际版本、跑通再说”，不用在今天开会定。**

## 2. 先纠正 Gate 1 的两个说法（不纠正，后面全错）

### 纠正 1：Vast 模板默认不是 Python 3.10 / 3.11

Gate 1 反对 3 说“Vast 官方 ComfyUI 模板默认 Python 3.10/3.11”，**这个数字没有来源，本备忘不引用它当事实，实查结果是错的**。

- 实查到的典型 tag：`vastai/comfy:v0.27.0-cuda-13.2-py312`，即 **Python 3.12、Torch 2.10.0+cu130、CUDA 13.2**。来源：ComfySprites 的 Vast 部署文档（https://github.com/hakim3i/comfysprites/blob/HEAD/.cursor/skills/host-vast-comfy/SKILL.md），其中写明“Typical ComfyUI template (`vastai/comfy:v0.27.0-cuda-13.2-py312`): **Python 3.12**, **torch 2.10.0+cu130**, **cu130** backend”，且模板里的 ComfyUI Python 是 `/venv/main/bin/python`。
- Vast 官方模板说明也写明：镜像 tag 里带 CUDA 版本，如 `v0.8.2-cuda-12.9-py312`；镜像“在检测到新 ComfyUI 发布时自动重建，默认 tag 更新较慢以便 QA”，可以在模板配置页的版本下拉里选一个具体版本。来源：https://github.com/vast-ai/base-image/blob/HEAD/derivatives/pytorch/derivatives/comfyui/README.template.md
- **结论：版本差不是“3.13 vs 3.10/3.11”（差两三个小版本），而是“3.13.11 vs 3.12”（差一个小版本）。** 而且租卡那天的实际 tag 要以当时下拉列表为准，不要把今天查到的 `v0.27.0` 当成明天的 tag。

### 纠正 2：秋叶的版本号是“Windows 包快照”，不是“云端合同”

- 秋叶 v3.2 的 v0.30.2 / Python 3.13.11 / Torch 2.13.0+cu130，只来自用户发来的更新文字，夸克页面本身没有任何版本说明（最终方案 §1.2 已诚实记录）。它是秋叶在 Windows 上打包时的一组快照，不是“云端必须逐字复刻”的合同。
- ComfyUI 官方（docs.comfy.org，2026-12-01 更新）说：**Python 3.12–3.14 都推荐；3.13 “very well supported”，3.12 是“某个自定义节点不支持时”的回退版；PyTorch 2.7 是最低支持，用最新大版本 + 最新 CUDA；20 系以上显卡要求 cu130 或更新的 PyTorch；Windows 便携版自带 Python 3.13 + PyTorch CUDA 13.0。**来源：https://docs.comfy.org/installation/system_requirements
- 另一份对照（spareilleux，2026-09-16 实测）：ComfyUI v0.36.0 + Python 3.13.14 + PyTorch 2.13.0 for CUDA 13.0，说明 Torch 2.13 + CUDA 13 这条线本身是真实存在的，不是秋叶独家编出来的。来源：https://spareilleux.github.io/learn/comfyui/01-install-first-image/
- **结论：云端对齐的标准应该是“功能对齐”（同一套节点、模型、工作流能跑、能出图、能复现），不是“版本号逐字对齐”。** 追逐 3.13.11 这个补丁号本身不产生任何一张图。

### 纠正 3：Gourieff 的 cp313 轮子是 Windows 的，云端 Linux 用不上

- ReActor 官方文档 / Issue #163 说：Python 3.13 下可以用 Gourieff 的预编译轮子 `insightface-0.7.3-cp313-cp313-win_amd64.whl`。**注意文件名里的 `win_amd64`——它是 Windows 轮子。**来源：https://github.com/Gourieff/ComfyUI-ReActor/issues/163
- PyPI 上 `insightface 0.7.3`（2023-04-02）**只有一个源码包（sdist），没有预编译轮子**；`pip install insightface==0.7.3` 在 Linux 上会尝试现场编译，需要 C++ 工具链。来源：https://pypi.org/project/insightface/0.7.3/（搜索结果页显示 0.7.3 只有 1 个 release file）
- 搜到的 Linux 轮子只有 `insightface-0.7.3-cp310-cp310-linux_x86_64.whl`（HF simwalo/Wan2.1 仓库里列出的文件之一），**没有找到 cp313 的 Linux 轮子**。来源：https://huggingface.co/simwalo/Wan2.1/tree/main
- **结论：Gate 1 说的“InsightFace 没有 Python 3.13 预编译包”在 Linux 云端这个场景下基本是对的，但原因要说准——不是“全世界都没有”，而是“有 Windows 的 cp313 轮子，没有 Linux 的；PyPI 0.7.3 只有源码”。** 不要在云端去装那个 Windows 轮子，装不上是正常的，不是操作失误。

## 3. 正方：各条路线最强的 3 个论点

### A）Vast 官方模板 + 现场升级 Python/Torch 到 3.13.11 / 2.13.0

1. **版本号最像秋叶。** 升级后 Python、Torch、ComfyUI 三个数都和秋叶 v3.2 对上，本地 Windows 包和云端 Linux 环境的差异只剩操作系统本身，以后搬回本地时对账最少。
2. **不用另学一套部署。** 还是在官方模板里改，不用写 Dockerfile、不用推镜像、不用配镜像仓库，Muse 在浏览器 + Jupyter 终端里就能做。
3. **Torch 2.13 + CUDA 13 这条线是真实存在的。** 便携版已发货 Python 3.13 + PyTorch CUDA 13.0（见 §2 纠正 2），`pip install torch --index-url https://download.pytorch.org/whl/cu130` 是官方给的安装口径，不是野路子。

### B）自建 Docker 镜像，把秋叶 v3.2 的 Python/Torch/ComfyUI 原样搬进云端

1. **唯一能做到“逐字复刻”的办法。** Dockerfile 里写死 `FROM` 基础镜像、Python 3.13.11、Torch 2.13.0+cu130、ComfyUI v0.30.2 指定 commit，建好一次，以后每次租卡都是同一套环境，不用每次现装现测。
2. **Vast 官方支持这条路。** 官方高级设置文档说：两种定制方式，一是 `PROVISIONING_SCRIPT`，二是“Build custom Docker images”，可以 `FROM vastai/base-image` 或 `FROM vastai/pytorch` 起步，获得内置安全功能和 Instance Portal 集成；示例里就有 `FROM vastai/base-image:cuda-12.6.3-cudnn-devel-ubuntu22.04-py313` 这种带 `py313` 的基础镜像。来源：https://docs.vast.ai/guides/templates/advanced-setup
3. **可复用、可留档。** 建好的镜像 + `PROVISIONING_SCRIPT` 可以存成自己的模板（My Templates），以后换卡、换机器、换人都能一键复现；这也是最终方案 §7.3 想留下的东西（工作流 JSON + 模型 + 出图一起备份）。

### C）云端不用秋叶整包，只按清单装 ComfyUI + 必须的节点/模型

1. **这已经是最终方案 §1.4 锁定的做法，不用重新发明。** 原话：“秋叶包是 Windows 包。Vast.ai 云端是 Linux Docker 官方 ComfyUI 模板，不能跑秋叶的 .exe 启动器。云端做法：用 Vast 官方模板作底，用 ComfyUI-Manager 装同样的节点，按同样目录放同样的模型——抄秋叶的节点清单和工作流，不搬秋叶 .exe 上 Linux。”
2. **最快出图。** 模板自带 ComfyUI + Manager + CUDA + Jupyter + SSH，第一天的工作是“装节点 + 下模型 + 跑冒烟”，不是“建环境”。200G 盘、MUST 组约 13–15G，空间不是问题。
3. **失败面最小。** 不动模板的 Python、不动 supervisor、不升级 Torch，模板自带的那套服务（ComfyUI 8188、Jupyter 8080、Instance Portal）原样工作；出问题时回退就是“重启实例”，不是“重建镜像”。

### D）InsightFace / ReActor 在 Python 3.13 下的替代方案

1. **D1：测新版 InsightFace 2.1。** PyPI 上 `insightface` 2.1（2026-10-03 发布）写明：Python 3.10 或更新，要求；普通安装不需要 C++ 编译器（可选的 `face3d` 扩展默认不编译）；装完把默认的 `onnxruntime` 换成 `onnxruntime-gpu` 即可。来源：https://pypi.org/project/insightface/（2.1 说明页）——**这是目前最便宜的一次尝试：一条 `pip install` + 一次 `FaceAnalysis` 加载测试，15 分钟见分晓。**
2. **D2：从源码编译 0.7.3。** Linux 上有 gcc / cmake，可以从 PyPI 的源码包现场编译；ReActor 文档里 Windows 上要装 Visual Studio 2022 就是为了这一步，Linux 上对应的是 `build-essential` + `cmake`。编译成功就和 0.7.3 的 FaceID / InstantID / PuLID 完全兼容，不用换版本。
3. **D3：不用 FaceID，改用 InstantID / PuLID。** SDXL 上 InstantID 通常比 FaceID 更紧（问题 1 §4，aiofm 照片口径 InstantID 88% / FaceID 79% / PuLID 73%，只作排序），PuLID 风格拖得最少；三者换着测，总有一档能用。
4. **D4：不用 InsightFace，改用 IPAdapter-Plus Face + LoRA。** IPAdapter Plus Face 只用 CLIP 图像编码器，不用 InsightFace（iimagined 实测指南原话：“For a face, the Plus Face model on a cropped face works without InsightFace”）；问题 1 阶段 2 的角色 LoRA 训好后，脸锁也不再依赖 InsightFace。来源：https://iimagined.ai/blog/comfyui-consistent-character-workflow

## 4. 唱反调：攻击每条路线

### 攻击 A（现场升级 Python/Torch）

- **升级系统 Python 是最容易把模板搞坏的操作。** 模板的 ComfyUI 跑在 `/venv/main/bin/python`（Python 3.12）上，supervisor、Jupyter、Instance Portal 都指着这套环境；就地把它换成 3.13.11，Torch 再换成 2.13.0，任何一个依赖对不上（例如某个节点 pin 死了 `torch<2.11` 或 `numpy` 版本），ComfyUI 可能直接起不来，且回退要重建实例、重下模型，**第一天的时间全烧在环境上，一张图都没出**。
- **“升级”不等于“对齐”。** 就算 Python 升到 3.13.11，节点版本、Manager 版本、CUDA 驱动版本还是模板自带的，和秋叶包里的预装节点版本未必一致；版本号对上三个数，不等于工作流能 1:1 跑通。对齐的真正验收是“冒烟图出来了”，不是“`python --version` 打印 3.13.11”。
- **Torch 2.13 的 Linux + Python 3.13.11 精确组合未核实。** 便携版证明的是 Windows 上的 Python 3.13 + Torch CUDA 13.0，`whl/cu130` 的安装口径是真实的，但“`pip install torch==2.13.0+cu130` 在 Linux + Python 3.13.11 上一次成功”**没有实测**，不要把它当成已验证的命令。

### 攻击 B（第一天就自建 Docker 镜像）

- **第一天建镜像是在租卡的钟上烧钱。** 镜像构建本身要拉基础镜像、装 Torch（几个 GB）、装节点、跑测试，1–2 小时是起步价，且构建失败一次就要重来一次；这段时间 GPU 在计费，但一张测试图都没出。最终方案 §7.2 的参考价约 $0.20–0.24/小时，建镜像的钱不多，但**第一天的时间比钱贵**——用户明天早上租卡，是要“直接落地执行”，不是要“先看建镜像”。
- **推镜像要多一个仓库步骤。** Vast 自定义镜像要先推到 Docker Hub 或其他镜像仓库才能被实例拉取，这一步需要账号、登录、推送权限，今天是文字日，没准备好这一步；明天现做，等于在执行日又加一个未准备的环节。
- **镜像建好了也可能白建。** 如果第 1 步冒烟测试证明模板 3.12 就能跑通主链，那个“逐字复刻 3.13.11”的镜像就没有任何一张图是它独家能出的——它解决的是一个不存在的问题。

### 攻击 C（只按清单装，不搬整包）

- **节点版本漂移是真实的。** Manager 当天装到的 `ComfyUI_IPAdapter_plus`、`ComfyUI-Impact-Pack`、`comfyui_controlnet_aux`、BiRefNet 等，版本可能比秋叶 v3.2 包里预装的新或旧；某个节点的新版改了参数名、某个旧版有 bug，工作流拖进去可能报“节点缺失 / 参数不认”，要现场一个一个对。
- **本地回迁要二次对账。** 云端跑通的工作流 JSON 拿到本地秋叶 v3.2 包里，不一定一次就能跑——本地包的节点版本、模型路径（Windows `D:\AI_Tools\ComfyUI-AKI` vs 云端 `/workspace/ComfyUI`）都要再对一遍。C 路线把“对账”推迟到本地机到货那天，不是消灭了对账。
- **秋叶包里可能有清单上没写的节点。** 最终方案 §3.1 的节点清单是“核对、缺的再装”，不是“秋叶包内节点全量清单”；云端第一天如果发现某个工作流节点在 Manager 里搜不到、或名字对不上，要有“先记下来、用替代节点顶、不要现猜”的纪律。

### 攻击 D（InsightFace 替代方案）——这一节最重要，逐条打

- **攻击 D3：InstantID / PuLID 逃不掉 InsightFace。** 这是 D 路线里最容易踩的坑：InstantID 要 InsightFace 的 `antelopev2` 做人脸检测 + 关键点，PuLID 同样要 `antelopev2`（iimagined 对照表原话：PuLID “Needs InsightFace models (research only)”，InstantID “About 4.2GB plus InsightFace antelopev2”）。来源：https://iimagined.ai/blog/consistent-character-without-lora ；https://iimagined.ai/blog/face-lora-vs-instantid ——**所以“FaceID 装不上就改 InstantID/PuLID”是不成立的，三者是同一个依赖。** 只有 D4（Plus Face）和 D1（新版 2.1）才是真正的替代。
- **攻击 D1：InsightFace 2.1 能不能接 ComfyUI 的 FaceID 节点，未核实。** 2.1 的 PyPI 页只说“Python 3.10+、普通安装不用 C++ 编译器”，没说“ComfyUI_IPAdapter_plus 的 FaceID Plus V2 节点认 2.1 的 API”。FaceID 节点是按 0.7.3 的 `FaceAnalysis` / `buffalo_l` / `antelopev2` 写的，2.1 的模型包名、加载方式、返回结构是否一致，**没有实测，不要假设**。D1 的测试必须包括“FaceID 节点真的加载成功、真的出了一张脸没漂的图”，不只是“`import insightface` 没报错”。
- **攻击 D2：源码编译是时间黑洞。** PyPI 0.7.3 源码包 + `build-essential` + `cmake` + `onnxruntime-gpu` 的组合，在 Linux 上理论上能编，但编译时间、依赖版本、CUDA 对齐都没有实测；一旦编到一半报错，排错的时间不可控。**本备忘给 D2 的上限是：D1 失败后才考虑，且只在“当天没有别的测试可做”时才开，不许在第一天上午开。**
- **攻击 D4：Plus Face 是退路，不是等价替代。** Plus Face 不用 InsightFace 是真的，但它锁脸的紧度低于 FaceID / InstantID（问题 1 §4 已写：FaceID 是加强，Plus 是主力）；只用 Plus 时，脸 80% 的天花板要重新实测，不能把 FaceID 那档的分数直接套过来。
- **攻击 ReActor 本身：它根本不在主路线上。** 最终方案 §1.4 已锁定：ReActor 只在“脸换错、FaceDetailer 修不好”的最后一步才用；它装不上时改用蒙版局部重绘。**所以“ReActor 装不上”不等于“方案失败”，不要为它单独开一条升级路线。**

## 5. 为什么是混合 C，而不是单选一条

- A 的长处（版本号像秋叶）正是 C 的短处（版本号差一个小版本）；C 的长处（第一天就能出图、失败面最小）正是 A 的短处（升级可能把模板搞坏、回退要重建）。
- B 的长处（可复现、可留档）是对的，但时机错了：**复现的前提是“已经跑通一次”，不是“还没跑通就先复现”。** 先按 C 跑通一次，把 `pip freeze` + 节点清单 + 工作流 JSON + `PROVISIONING_SCRIPT` 留下来，那时再存成 My Templates，B 的价值才兑现；第一天就建镜像，是把顺序颠倒了。
- D 的教训是：**InsightFace 的问题要先分清“堵谁”。** 它堵的是 FaceID / InstantID / PuLID 这一档，不堵 IPAdapter-Plus 主链、不堵文生图、不堵风格分支。所以 D1 只给 60 分钟，超时就走已定的退路，不要为一个“加强档”烧掉第一天。
- Gate 1 反对 3 只打中了一半：**“只抄节点清单跑不全链路”是对的**（节点版本、模型路径、InsightFace 都要实测）；但“版本对不上 = 跑不通”是错的——版本差一个小版本时，决定成败的是实测，不是版本号。**所以修补不是“把版本号追平”，是“先跑通、再记下实际版本、最后对账”。**

## 5.5 追加：显存不够时的卸载兜底（用户 2026-12-02 14:07 CST 追加，问题 3 批准时加）

用户原话（他自己说不知道准确叫法）：“加一条可以释放内存……当显存不够的时候可以释放掉一部分，放到（系统）内存里头，这样的话可以让它这个容量大一些。”**先纠正一个口误：放到的不是“显存里头”，是系统内存（CPU RAM）里头。** 显存（VRAM，5070 Ti 是 16G）不够时，把暂时不用的模型/权重搬到系统内存里，显存只留正在算的那一层、那一个模型，用的时候再搬回来。等效能装下的东西变多了，但每次搬运要走 PCIe，会变慢——这是“拿速度换容量”，不是“白白多出显存”。

### 先正名：现在 ComfyUI 里这套东西到底叫什么

- **正确的总称是“模型卸载 / offload”——在现行 ComfyUI（v0.30.2 这一代）里，它主要就是两样已默认开启的东西：Dynamic VRAM（动态显存）+ 异步权重卸载（async offload）。** ComfyUI 官方启动参数文档原话：“Async weight offloading is on by default on Nvidia and AMD GPUs, and dynamic VRAM is enabled automatically where it is supported.” 来源：https://github.com/Comfy-Org/docs/blob/main/development/comfyui-server/startup-flags.mdx（§VRAM & Memory）
- **不要再用 `--cpu-offload` 这个名字。** 它不在现行官方 `comfy/cli_args.py` 的启动参数表里（上面那份官方文档的 VRAM 一节只列了 `--gpu-only` / `--highvram` / `--lowvram` / `--novram` / `--cpu`，没有 `--cpu-offload`）。老教程里出现的 `--cpu-offload` / `--attention-split` 是旧版 ComfyUI / 其他分支的叫法，在 v0.30.2 上照抄可能直接报错“不认识这个参数”。**租卡当天以 `python main.py --help` 打印出来的参数表为准，不要凭记忆抄老教程。**
- **`--lowvram` 在现行版里基本不起作用，不要把它当成主开关。** 官方文档原话：“`--lowvram` — No effect when dynamic VRAM is enabled. Otherwise, runs text encoders on CPU.” 动态显存开着的时候它没效果；只有把动态显存关掉（`--disable-dynamic-vram`）它才起作用——而关掉动态显存本身就是倒退。老教程说“`--lowvram` 把文本编码器放 CPU”是对旧版的描述，不是现行版的行为。
- **真正能用的现行开关（官方文档原文，VRAM 模式五选一，互斥，只能用一个）：**

| 开关 | 官方原意 | 在本任务里的意思 |
|---|---|---|
| （默认，不加参数） | Dynamic VRAM + 异步卸载已开，用不着的模型自动搬去系统内存 | **主路线就是这个，什么都不用加。** 5070 Ti 16G 上 Animagine 6.94G + CLIP + VAE 这一套，默认就能跑 |
| `--highvram` | 模型用完留在显存里，不搬去 CPU | 只有反复跑同一张工作流、想省重载时间时才用；显存不够时不要用 |
| `--lowvram` | 动态显存开着时无效；关掉动态显存后，把文本编码器放 CPU | 现行版不推荐当主开关，见上 |
| `--novram` | “Minimal VRAM usage when `--lowvram` is not enough.” 最小显存占用 | **兜底梯子的最后一级**，最慢，但最能装 |
| `--cpu` | 全部用 CPU 算 | 最后的最后，只用来证明“工作流逻辑没错”，不用来出图，太慢 |
| `--disable-smart-memory` | “Aggressively offload to RAM instead of keeping models in VRAM.” 用完就搬去内存，不留在显存 | 兜底梯子的一级，重启生效 |
| `--cache-none` | 不缓存节点结果，每次重算，RAM/VRAM 占用最低 | 兜底梯子的一级，重启生效；代价是每次都重算 |
| `--reserve-vram N` / `--vram-headroom N` | 预留 N GB 显存不用，让动态显存留出余量 | OOM 时先试这个，N 从 1 开始 |
| `--cpu-vae` | VAE 放 CPU 上算 | 只在 VAE 解码那一步报 OOM 时用，解码会变慢 |
| `--async-offload [N]` | 异步权重卸载，默认开，默认 2 条流 | 一般不动；出问题才试 `--disable-async-offload` |

- **工作流里不用重启就能用的两招（不用改启动参数）：**
  - **分块 VAE 解码（Tiled VAE）：** 把 `VAEDecode` 换成 `VAEDecodeTiled`，一张大图切成小块逐块解码、拼起来，解码那一步的显存峰值就下来了。代价是慢一点、切块处有极小的接缝风险。只在“出图到 VAE 解码才 OOM”时用，平时不用。
  - **顺序跑、不要并行堆模型：** 一次只留一个大模型在显存里——先文生图出图，存盘；再另开一遍跑 IPAdapter / FaceID / 放大，不要把底模 + ControlNet + 两个 IPAdapter + 放大器全塞进一张工作流一次跑完。ComfyUI 默认会在节点用完后把模型搬走，工作流写得越“分段”，卸载越有效。

### 每种做法省多少、慢多少（诚实版：没有现成的数字，只有方向）

- **不要编数字。** 本备忘没有在 5070 Ti 16G 上实测过“开 `--novram` 省 X GB、慢 Y%”——网上流传的“normal 慢 20%、aggressive 慢 2–3 倍”之类的数字来自不同卡、不同模型、不同版本，不能直接套到 Animagine + IPAdapter + FaceID 这一套上。**租卡当天按 §6 的梯子实测，记下每级的真实耗时和显存峰值，那才是本任务的数字。**
- 方向上可以肯定三点：(1) 搬去系统内存的东西越多，显存峰值越低，但 PCIe 搬运越频繁，单张图越慢；(2) `--novram` / `--cpu` 是最慢的两档，只用来“跑通”，不用来“批量出图”；(3) 卸载不能突破系统内存的上限——系统内存多大，租卡当天 `free -h` 看（用户新电脑是 64G 内存，云端那台是不是 64G **未核实**，见 §7-10）；系统内存也满了，卸载也救不了，那时只能降分辨率、换 FP8 模型、或分段跑。

### 定位：只是兜底，不是主路线

- **主路线不变：** Vast 官方模板 Python 3.12 原样跑、Animagine 先冒烟、InsightFace 2.1 先测（§0 第 1–2 步）。**不要一开始就加 `--novram` / `--lowvram` / `--disable-smart-memory`。** 一开始就开最狠的一档，等于默认就接受“每张图慢几倍”，而 16G 卡跑 Animagine 这一套本来就不需要。
- **只在报 OOM 时才开，见 §6 新增的梯子。** OOM 的信号是 `CUDA out of memory` / `RuntimeError: CUDA error`，不是“感觉有点慢”。没报 OOM，就不要动启动参数。
- **秋叶包那边的叫法未核实：** 秋叶 v3.2 的 Windows 启动器（`A绘世启动器.exe`）里有没有 lowvram / 卸载的开关、叫什么名字，**未核实**，见 §7-11。云端这一套按 ComfyUI 官方参数写，本地回迁时再对秋叶启动器的选项，不要把云端的参数名直接抄到本地启动器上。

## 6. 先测什么（云端第一天，租卡后按顺序，不许跳步）

**前提：** 已租到 RTX 5070 Ti 16G on-demand，200G 盘，官方 ComfyUI 模板，端口 8188 能打开，`/workspace` 能写。今天只验证环境，不跑问题 1 的扫表（扫表是环境通过之后的事）。

**第 0 步（10 分钟，租卡后立刻做，记下实际值，不要凭记忆填）：**

```bash
nvidia-smi
/venv/main/bin/python --version
/venv/main/bin/python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"
/venv/main/bin/python -c "import sys; print(sys.version)"
# ComfyUI 版本：在 ComfyUI 界面 / 启动日志里看，或 git -C /workspace/ComfyUI log --oneline -1
# 再看模板 tag：Vast 控制台模板配置页的版本下拉，记下实际 tag（例如 v0.27.0-cuda-13.2-py312）
```

**通过标准：** `nvidia-smi` 能看到 5070 Ti、显存 16G；Python 是 3.12（以实测为准）；Torch 能 `import`、CUDA 可用；ComfyUI 能打开 8188 页面。**任何一步不通过，先截图/抄日志，不要现猜。**

**第 1 步（约 1–2 小时，主路线冒烟）：**

| 顺序 | 做什么 | 通过标准 |
|---|---|---|
| 1-1 | 进 ComfyUI-Manager，核对最终方案 §3.1 节点清单：`ComfyUI_IPAdapter_plus`、`ComfyUI-Impact-Pack` + `Impact-Subpack`、`comfyui_controlnet_aux`、BiRefNet、Ultimate SD Upscale；缺的装上，重启 ComfyUI | Manager 里每个节点都显示已安装，重启后 ComfyUI 能打开、无红字报错 |
| 1-2 | 按 MUST 组 M1–M13 下载模型，放 `/workspace/ComfyUI/models/…` 对应目录，文件名与最终方案 §3 完全一致 | 每个文件 `ls -lh` 能看到，大小与清单对得上（M1 6.94G、M2 335M、M7 约 2.5G 是已核实数，其他以 HF 页为准） |
| 1-3 | 跑一张纯文生图冒烟：Animagine XL 4.0 Opt、Euler a、25 步、CFG 5、1024×1024、batch 1，不带任何 IPAdapter / FaceID / ControlNet | 能出图、无 OOM、无报错；记下耗时和显存峰值 |
| 1-4 | 加 IPAdapter-Plus 风格分支（图 1，0.5）+ 人物分支（图 2 抠图，0.75），再出一张 | 能出图、节点不报错；这一步只证明“Plus 链路通”，不打分、不验收脸 |
| 1-5 | 记环境快照：`/venv/main/bin/python -m pip freeze > /workspace/env-freeze-py312.txt`，节点清单截图/列表，工作流 JSON 另存 | 快照文件已存进 `/workspace`，当天备份时一起带走 |

**第 1 步通过关口（进第 2 步的条件，全部都要）：** ComfyUI 能打开；冒烟图能出；Plus 分支能加载；快照已存。**达不到就停下来修环境，不要进问题 1 的扫表。**

**第 1 步里报 OOM 时才开的梯子（§5.5 兜底，平常不走这条）：** 先在终端记下系统内存 `free -h` 和 `nvidia-smi` 的显存占用，再按下面顺序一级一级加，每级只测一张 1024×1024 冒烟图，记下耗时和 `nvidia-smi` 峰值，**过一级就停，不要一次全加上**；哪一级过了就用哪一级继续，不要贪“更省显存”。

| 级别 | 怎么做 | 说明 |
|---|---|---|
| 0 级（默认） | 什么都不加，Dynamic VRAM + 异步卸载已开 | 先确认是不是真的 OOM，还是只是某一步（通常是 VAE 解码 / 放大）峰值高 |
| 1 级（工作流内，不用重启） | 把 `VAEDecode` 换成 `VAEDecodeTiled`；分辨率先降到 1024×1024、batch 1；分段跑，不要把底模 + ControlNet + 两个 IPAdapter + 放大器全塞一张工作流 | 只改工作流，不改启动参数，最便宜 |
| 2 级（重启，加一个参数） | 启动时加 `--reserve-vram 1`（还不够就 2）；或加 `--disable-smart-memory`；或加 `--cache-none`（三者先试一个，不要一次全加） | 重启 ComfyUI 生效，记下改了哪个参数 |
| 3 级（重启，换模式） | 启动时加 `--novram`（可再配 `--cache-none`） | 最小显存占用，最慢；只用来“跑通”，不用来批量出图 |
| 4 级（只证明逻辑） | 启动时加 `--cpu-vae`（只在 VAE 解码报 OOM 时）；或 `--cpu`（全部 CPU） | `--cpu` 只证明工作流逻辑没错，出图太慢，不要用它跑扫表 |
| 停 | 3 级还报 OOM → 停下来汇报，不要再试 | 记下报错日志、每级的耗时和显存峰值，团队再定是降分辨率、换 FP8 模型、还是分段跑；不要现场再编新参数 |

**不要用的参数：** `--cpu-offload`（现行官方参数表里没有，见 §5.5，照抄会启动报错）；`--lowvram` + `--novram` 一起加（VRAM 模式五选一，互斥，只能用一个）。

**第 2 步（约 30 分钟，InsightFace 只测不死磕，上限 60 分钟）：**

```bash
/venv/main/bin/python -m pip install -U insightface
/venv/main/bin/python -m pip uninstall -y onnxruntime
/venv/main/bin/python -m pip install onnxruntime-gpu
/venv/main/bin/python -c "import insightface; print(insightface.__version__)"
/venv/main/bin/python -c "from insightface.app import FaceAnalysis; app = FaceAnalysis(name='buffalo_l', providers=['CUDAExecutionProvider','CPUExecutionProvider']); app.prepare(ctx_id=0, det_size=(640,640)); print('FaceAnalysis OK')"
```

| 顺序 | 做什么 | 通过 / 不通过怎么办 |
|---|---|---|
| 2-1 | 装 InsightFace 2.1 + `onnxruntime-gpu`（注意：不要同时留 `onnxruntime` 和 `onnxruntime-gpu`，PyPI 页原话：不要两个一起装） | 装不上 → 记下报错，进 2-4 退路 |
| 2-2 | 加载 `FaceAnalysis`，用图 2 / 图 3 的紧裁脸图各测一次，看能不能检出脸、返回关键点 | 检不出动漫脸 → 记为“认不出”，进 2-4 退路（问题 1 已写：认不出是正常分支） |
| 2-3 | 在 ComfyUI 里加载 FaceID Plus V2 节点（M6 文件已下好），跑一张带 FaceID 的单人图 | 节点报错 / 出图脸漂 → 记下报错和权重，进 2-4 退路 |
| 2-4 | **退路（已定，不用现想）：** 只用 IPAdapter-Plus（B1），FaceID / InstantID / PuLID 当天不跑；ReActor 不装，修脸用蒙版局部重绘（最终方案 §1.4） | 退路不是失败，记下“InsightFace 状态：失败/认不出/节点不认 2.1”，继续问题 1 阶段 1 的 B1 测试 |

**第 2 步通过关口：** 2-1～2-3 全过 = FaceID 可用，问题 1 按 B1+B2+B3 全测；任何一步不过 = 记下状态、走退路，问题 1 只测 B1（Plus）和 B3（PuLID 也要 InsightFace，所以 PuLID 同样不测——不要把 PuLID 当成“不用 InsightFace”的退路，见 §4 攻击 D3）。

**第 3 步（只有第 1–2 步证明“某节点明确要求 3.13 / 2.13”时才开，不许提前开）：**

```bash
# 新建 venv，不动 /venv/main
uv venv /workspace/venv-py313 --python 3.13
/workspace/venv-py313/bin/python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu130
git clone https://github.com/comfyanonymous/ComfyUI.git /workspace/ComfyUI-py313
cd /workspace/ComfyUI-py313 && git checkout v0.30.2  # 以实际 tag 为准，先 git tag | grep 0.30 核对
/workspace/venv-py313/bin/python -m pip install -r requirements.txt
# 重装第 1 步的节点，重跑第 1 步冒烟（1-3、1-4），再重跑第 2 步
```

**第 3 步通过关口：** 冒烟图能出、且第 1 步那个“明确要求 3.13 / 2.13”的节点报错消失。**达不到就回退到第 1 步的 3.12 环境，不要在两个环境之间来回跳。** 第 3 步跑通且后面还要反复租同一套环境时，才把跑通的环境存成 Vast My Templates + `PROVISIONING_SCRIPT`（Vast 官方文档：模板不能直接改，点 Edit 改完存成自己的模板，见 My Templates）。

**记录：** 每天记日志：模板实际 tag、Python / Torch / CUDA / ComfyUI 实际版本、节点清单与版本、InsightFace 状态（版本、能不能加载、能不能认出图 2/图 3、FaceID 节点能不能用）、冒烟图耗时与显存、快照文件路径；工作流 JSON 随 PNG 元数据一起备份；**每天下班前备份，Stop 不 Destroy。**

## 7. 仍未核实（不要当成已定）

1. 租卡那天的 Vast 模板实际 tag、Python / Torch / ComfyUI 实际版本**未核实**，以第 0 步实测为准；今天查到的 `v0.27.0-cuda-13.2-py312`（Python 3.12、Torch 2.10.0+cu130）是“典型 tag”，不是明天的 tag。
2. `torch==2.13.0+cu130` 在 Linux + Python 3.13.11 上一次安装成功**未核实**；第 3 步的 `pip install torch --index-url https://download.pytorch.org/whl/cu130` 只是官方口径，不是实测命令。
3. ComfyUI v0.30.2 的 tag 在 Vast 版本下拉里有没有、叫什么名字**未核实**；第 3 步的 `git checkout v0.30.2` 要先 `git tag | grep 0.30` 核对，不要直接抄。
4. InsightFace 2.1 与 ComfyUI FaceID / InstantID / PuLID 节点的兼容性**未核实**；D1 的测试必须包括“FaceID 节点真的出图”，不只是 `import insightface` 成功。
5. Linux 下从源码编译 InsightFace 0.7.3 的时间、依赖、CUDA 对齐**未核实**；D2 只在 D1 失败且当天无其他测试可做时才考虑，上限见 §6 第 2 步。
6. `IPAdapterRegional` 在云端 Manager 装到的版本里有没有、是哪个版本**未核实**（问题 2 §6-2 同样未核实），第 1 步核对节点清单时一并记下，没有就走问题 2 的 D2/D3，不要现装现猜。
7. Kohya SDXL 训练（问题 1 阶段 2）在 5070 Ti 16G + Python 3.12 / 3.13 下的显存、时间、依赖**未核实**；本备忘不涉及训练环境，第一天只验证生成环境，训练环境等阶段 1 通过后再定。
8. 5070 Ti 主机的驱动版本（CUDA 13.2 要求驱动 ≥580，见 Vast 模板说明 §CUDA Compatibility）**未核实**；第 0 步 `nvidia-smi` 要记下驱动版本，驱动太旧导致 CUDA 13 跑不起来时，先换一台机器，不要现场升级驱动。
9. 本备忘不涉及验收量化（问题 4）、Animagine vs Pony（问题 5）：第 1 步冒烟一律按 Animagine XL 4.0 Opt、1024×1024，见问题 5 待定。
10. 云端那台机器的系统内存（RAM）到底多大**未核实**——用户新电脑是 64G，云端 Vast 实例是不是 64G 不知道，租卡当天 `free -h` 实测。卸载是把模型搬去系统内存，系统内存不够大，卸载也救不了 OOM。
11. 秋叶 v3.2 Windows 启动器里有没有 lowvram / 卸载开关、叫什么名字**未核实**；本备忘 §5.5 的参数名是 ComfyUI 官方（Linux 云端）的叫法，本地回迁时再对秋叶启动器的选项，不要直接照抄。
12. `--novram` / `--disable-smart-memory` / `--cache-none` / `VAEDecodeTiled` 在 Animagine + IPAdapter + FaceID 这一套上到底省多少显存、慢多少**未核实**，没有实测数字；租卡当天按 §6 的梯子实测，记下每级的真实耗时和显存峰值，网上流传的百分比不要直接套用。

## 8. 给用户的对比（一句话版，团队内部讨论用，正式给用户时只给这张表）

| 路线 | 优点 | 缺点 | 耗时（租卡第一天，相对） | 能达到什么效果 |
|---|---|---|---|---|
| A 现场升级 Python/Torch 到 3.13.11/2.13.0 | 版本号最像秋叶 | 最容易把模板搞坏，回退要重建 | 中等，但风险最高 | 版本对上三个数，不保证出图 |
| B 自建 Docker 镜像原样复刻 v3.2 | 逐字复刻，可复用 | 第一天建镜像烧租卡时间，还要推仓库 | 最长，1–2 小时起步 | 建好后每次租卡都一样，但第一天一张图都没出 |
| C 官方模板原样用，只按清单装节点/模型（主路线） | 最快出图，失败面最小，已是最终方案锁定的做法 | 节点版本可能漂移，本地回迁要二次对账 | 最短，约 1–2 小时到冒烟图 | 第一天就能出 Animagine 冒烟图，证明主链通 |
| D1 测 InsightFace 2.1 | 最便宜，一条命令 15 分钟见分晓 | 与 FaceID 节点兼不兼容未核实 | 最短，30 分钟，上限 60 分钟 | 通了 FaceID 就能用，不通就走 Plus 退路 |
| D2 源码编译 InsightFace 0.7.3 | 编成功就和 FaceID 完全兼容 | 时间黑洞，排错不可控 | 最长，不可控 | 只有 D1 失败且当天无其他测试时才考虑 |
| D3 改 InstantID/PuLID | SDXL 上脸锁更紧 / 风格更干净 | **逃不掉 InsightFace**，三者同一个依赖 | — | 不能当成 FaceID 装不上的退路 |
| D4 不用 InsightFace，只用 Plus Face + LoRA | 完全不用 InsightFace，Plus Face 不用它 | 脸锁比 FaceID 松，天花板要重测 | — | 已定的退路，脸 80% 要重测 |
| E 显存卸载兜底（§5.5，追加） | 不用换卡、不用换模型，报 OOM 时能把图跑通 | 变慢；不能突破系统内存上限；`--cpu-offload` 这个名字在现行版里不存在 | 只在报 OOM 时，梯子 0→3 级，每级一张图 | 默认 Dynamic VRAM 已在卸载；真不够时一级一级加，过一级就停 |

## 9. 来源

- 深度调研报告：`~/workspace/research_notes/comfyui-character-style-unification-20261202-0442/report.md` §3.4、§5
- Gate 1 首审报告：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-gate1-review.md`（反对 3；其中“Vast 模板默认 Python 3.10/3.11”无来源，已在 §2 纠正）
- 最终方案：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-final-plan.md` §1.1（秋叶 v3.2 锁定值）、§1.4（Python 3.13 / ReActor 风险与备用方案、Windows 包上不了 Linux）、§3.1（MUST 组与节点清单）、§7.2（Vast 租卡、Stop/Destroy）
- 问题 1 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue1-lora-vs-ipadapter.md`（B1/B2/B3、FaceID 认不出是正常分支、阶段 1 关口）
- 问题 2 备忘：`~/workspace/goals/ai-work-framework-from-douyin-video/files/comfyui-task-01-issue2-dual-person.md`（男锁死、女可换；IPAdapterRegional 未核实）
- Vast 官方 ComfyUI 模板说明（tag、版本下拉、PROVISIONING_SCRIPT、My Templates、端口 8188/18188、模型目录、CUDA 兼容）：https://github.com/vast-ai/base-image/blob/HEAD/derivatives/pytorch/derivatives/comfyui/README.template.md
- Vast 官方高级设置（PROVISIONING_SCRIPT vs 自建 Docker 镜像，FROM vastai/base-image-py313 示例）：https://docs.vast.ai/guides/templates/advanced-setup
- Vast 典型模板版本（Python 3.12、Torch 2.10.0+cu130、`/venv/main/bin/python`）：https://github.com/hakim3i/comfysprites/blob/HEAD/.cursor/skills/host-vast-comfy/SKILL.md
- ComfyUI 官方系统要求（Python 3.12–3.14 推荐、3.13 very well supported、3.12 为回退版、Torch 2.7 最低、cu130+、便携版 Python 3.13 + PyTorch CUDA 13.0）：https://docs.comfy.org/installation/system_requirements
- ComfyUI v0.36.0 + Python 3.13.14 + PyTorch 2.13.0 CUDA 13.0 实测：https://spareilleux.github.io/learn/comfyui/01-install-first-image/
- ReActor Issue #163（Python 3.13、Gourieff cp313 win_amd64 轮子、ComfyUI 官方不推荐 3.13 的原话）：https://github.com/Gourieff/ComfyUI-ReActor/issues/163
- InsightFace PyPI（0.7.3 只有源码包；2.1 Python 3.10+、普通安装不用 C++ 编译器、不要同时装 onnxruntime 和 onnxruntime-gpu）：https://pypi.org/project/insightface/
- InsightFace Linux 轮子（只有 cp310 linux，未见 cp313 linux）：https://huggingface.co/simwalo/Wan2.1/tree/main
- onnxruntime-gpu（近期版本要求 Python ≥3.11、cp311–cp314 轮子、1.27+ 建在 CUDA 13、1.26 是最后一个 CUDA 12 默认版）：https://cloudgpu.app/en/guides/how-to-install-onnxruntime-gpu-on-a-cloud-gpu
- IPAdapter Plus Face 不用 InsightFace、PuLID / InstantID 需要 InsightFace antelopev2：https://iimagined.ai/blog/comfyui-consistent-character-workflow ；https://iimagined.ai/blog/consistent-character-without-lora ；https://iimagined.ai/blog/face-lora-vs-instantid
- ComfyUI 官方启动参数（Dynamic VRAM + 异步卸载默认开启；VRAM 模式 `--gpu-only` / `--highvram` / `--lowvram` / `--novram` / `--cpu` 互斥；`--lowvram` 在动态显存开着时无效；`--disable-smart-memory` / `--cache-none` / `--reserve-vram` / `--vram-headroom` / `--cpu-vae` / `--async-offload`；参数表里没有 `--cpu-offload`）：https://github.com/Comfy-Org/docs/blob/main/development/comfyui-server/startup-flags.mdx
- 分块 VAE 解码（`VAEDecodeTiled`）与 OOM 梯子（先降分辨率/换 FP8，再 `--lowvram` / `--novram` / `--cache-none`，再 `VAEDecodeTiled`）：https://app.unpkg.com/comfyui-mcp@0.52.78/files/plugin/skills/troubleshooting/SKILL.md ；https://freakyjolly.com/comfyui-command-line-arguments/
