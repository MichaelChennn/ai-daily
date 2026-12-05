# 2026-12-05 · AI 晨报

## 今日要点

- MiniMax 发布 2.74 trillion 总参数的旗舰模型 MiniMax M4，API 已上线，权重计划在安全评估后开放。
- SGLang v1.0.0 发布，开启 1.x 线并收紧配置校验，升级前需检查启动命令。
- Ai2 开放 Molmo 3 4B 和 8B 的权重、训练数据与代码，补上 3D 理解与定位能力。

## 🔥 头条

### MiniMax 发布旗舰模型 MiniMax M4

MiniMax M4 原生多模态，2.74 trillion 总参数、每 token 激活 66 billion，上下文 1-million-token；API 定价为每百万输入 token $0.80、输出 $3.10，权重将在安全评估完成后开源，官方也承认与海外最强模型仍有明显差距。同日发布的 Forge V2.0 文章披露了背后的 agentic RL 框架，在 10,000-accelerator 集群上训练，预测式 rollout 调度使吞吐比固定 P/D 切分提升 51%。对开发者来说，这是一个价格较低、计划开放权重的超大模型选项，RL 基础设施的工程细节也值得参考。

来源：[MiniMax M4: The Intelligence Frontier Under Compute Constraints](https://www.minimax.io/blog/m4) · [Forge V2.0: Cluster-Scale Agentic RL Systems and Algorithms Behind MiniMax M4](https://www.minimax.io/blog/forge-v2)　`模型` `多模态` `训练`

### SGLang v1.0.0 发布，开启 1.x 版本线

SGLang 1.0 整合了 0.5 系列的能力，部分在 0.5 中只发警告的不支持配置现在会在启动时失败或返回 4xx，0.5 中废弃的选项被移除；sgl-router 0.1.0 取代 sgl-model-gateway，并新增 12 个模型，其中包括 Kimi-K3.1-Pro 和 ERNIE-5.5-Flash。官方称 DeepSeek-V4.1-Flash PD 在 GB300 上每 GPU 吞吐最多提升 59%，借助 Paged Experts 可在一张 16 GB 消费级 GPU（配合 62 GB 内存）上运行 DeepSeek-V4-Flash。自部署推理服务的团队升级前要先核对启动命令。

来源：[GitHub Releases](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)　`工具` `开源` `推理`

### Anthropic 的 Jared Kaplan 撰文：预训练 loss 不足以作为前沿 AI 的限速指标

Jared Kaplan 公开了 Anthropic 的预训练 loss 曲线，并分析用 loss 给前沿 AI 设定节奏的利弊：大规模 RL 带来的能力提升在 loss 上几乎看不出来，loss 只对应能力的下界。他认为只限制预训练 loss 会促使实验室把更多投入转向 RL，主张结合多种能力度量。这篇文章有助于理解行业正在讨论的前沿模型治理指标。

来源：[Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)　`行业` `安全` `训练`

## 🧠 模型

### Ai2 开放 Molmo 3：带 3D 理解与定位的视觉语言模型

Molmo 3 在通用图像和视频理解之外加入 3D 感知、视觉定位和空间推理，Ai2 同时开放 4B 和 8B 权重、训练数据和训练代码。Molmo 3 8B 在 SACo/Gold 上以 84.0 mIoU 领先其他开放权重视觉语言模型。需要空间理解或机器人感知的开发者可以直接在此基础上微调。

来源：[Ai2](https://allenai.org/blog/molmo3)　`模型` `开源` `多模态`

### Multiverse Computing 发布边缘机器人模型 Ash

Ash 是用 CompactifAI 技术压缩 π0.5 得到的紧凑 VLA 模型，Ash-Droid 只有 1.51B 参数（原版 3.62B），在 MolmoSpaces 上得分 30.8%，高于原版的 20.5%。它能装进现成的边缘计算设备，而原版会内存不足。想把机器人策略模型部署到本地设备的团队可以试试。

来源：[Hugging Face Blog](https://huggingface.co/blog/MultiverseComputingCAI/ash-a-compact-robot-model)　`模型` `硬件` `多模态`

### Black Forest Labs 发布语言流模型 FLUNG 8B

FLUNG 8B 把 FLUX 背后的流模型用到文本上：一次起草 128 tokens 的噪声并行精修，而不是逐 token 生成，模型为 7.9B 参数，用约 1T tokens 开源数据训练。它以 CC BY-NC 4.0 发布，不面向商用或生产部署。适合关注非自回归文本生成的研究者对照实验。

来源：[Hugging Face Trending Models](https://huggingface.co/black-forest-labs/flung-8b)　`模型` `训练`

## 📄 论文

### DR Tulu 2：在模拟环境中用长程 RL 训练深度研究 Agent

Ai2 等提出 DR-Anything，把文档集合自动转成研究任务和模拟搜索环境，用来训练完全开放的 4B 深度研究 Agent DR Tulu 2。作者称相比实时网页 API，训练便宜 260×、搜索快 233×，且在模拟中训练的 Agent 在真实网页上表现不输。做搜索类 Agent 的团队可以借鉴这种离线环境构建方式降低 RL 成本。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.02821)　`论文` `Agent` `训练`

### ScreenSpot-Efficiency：GUI 定位要和人比速度

新基准 SS-E 含 9,160 个来自真实屏幕录像的任务，并提出同时衡量正确率和延迟的 H-GATE 指标，参照人类专家完成时间评分。在 38 个模型的测试中，最好的 Qwen3.5-397B-A17B 在 H200 上得到 43.0 H-GATE，人类专家为 66.2；zoom-in 提高了准确率，却降低了效率。做电脑操作 Agent 的开发者在选型时不应只看准确率。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.41659)　`论文` `Agent` `多模态`

### Dream-Folding-Bench：编码 Agent 能自己预测蛋白质结构吗

这个基准让编码 Agent 在固定时间内、不借助辅助神经网络预测 CASP16 目标的全原子结构，测试了 12 个前沿编码 Agent。表现最好的 Fable 5.2 在开卷设置下平均 GDT_TS 为 56.9，闭卷为 24.1；在找不到模板的目标上，Agent 的得分不到 AlphaFold 3 的一半。这给“通用 Agent 做科学任务”的说法提供了一个可量化的参照。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.05675)　`论文` `Agent` `代码`

### PuzzleMixEscape：多模态模型在 3D 密室逃脱中“知道却做不到”

PuzzleMixEscape 是一个含 94 个关卡的交互式 3D 密室逃脱基准，评测了六个前沿多模态大模型。线索集中时模型逃脱率最高达 81.8%，但复杂谜题叠加大范围探索时跌到 9.1%，而人类玩家每关都能逃出。对做具身或交互 Agent 的开发者来说，这说明瓶颈在多阶段执行而不是单题推理。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.00725)　`论文` `Agent` `多模态`

## 🛠 开源与工具

### llama.cpp v1.1.1：加入 Amazon-FMR/Ergo 等模型，shell 工具支持后台任务

llama.cpp v1.1.1 新增 Qwen4-35B-A3B、Amazon-FMR/Ergo（1.1T MoE）、clef-omni、MiniCPM5 MoE 等模型支持，llama-server 内置 shell 工具新增后台任务，ggml 更新到 v1.2.0。用 llama-ext.h 的开发者要注意批处理 API 有重命名。

来源：[GitHub Releases](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)　`工具` `开源` `推理`

### Claude Code v2.1.337：终端里可直接 /plugin install 安装插件

新版本支持在终端输入 /plugin install 加 git@ 或 owner/repo 地址直接安装插件，在 Desktop、云端和 Remote Control 会话中可把运行中的 skill 转到后台，并修复了压缩上下文后丢失 git 分支状态等问题。常用插件和 skill 的用户可以升级。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.337)　`工具` `代码` `Agent`

## ⚡ 快讯

- **Google 提出 commitment tuning：无需标注推理过程训练推理模型** Google 提出一族用单个 commitment 参数在强化学习与最大似然之间插值的后训练损失，可只用输入输出对训练推理模型。 [Google Research](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/)
- **Apple FastFrames：交互级延迟的自回归视频生成** Apple 发现 VAE 解码和 KV cache 更新占了一半以上推理延迟，替换后 1.3B 版本在单张 B200 上每帧 36 ms。 [Apple Machine Learning Research](https://machinelearning.apple.com/research/fastframes-video-generation)
- **OpenAI 发布数学预印本，称反驳了光滑四维庞加莱猜想** OpenAI 在 openai/math 仓库发布预印本，称构造出光滑同伦四球，反驳光滑四维庞加莱猜想，结论尚待数学界检验。 [OpenAI math papers: exotic four-spheres, smooth Poincaré conjecture false](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026) · [OpenAI: Smooth four-dimensional Poincaré conjecture disproved [pdf]](https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf)
- **mattpocock/skills 登上 GitHub Trending 第一** Matt Pocock 公开自己 .agents 目录里的一套工程向 Agent skills，当日登上 GitHub Trending 第一。 [GitHub Trending](https://github.com/mattpocock/skills)
