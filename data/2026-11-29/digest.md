# 2026-11-29 · AI 晨报

## 今日要点

- Hugging Face 上发现 5 个藏有恶意软件的 GGUF 模型，本地运行社区模型时要把模型建议的命令当作不可信。
- 一项初步研究显示，只改变任务描述，Claude Code 就会多花轮次和时间。

## 🔥 头条

### Hugging Face 上 5 个 GGUF 模型藏恶意软件，下载 2428 次

Malspark 扫描了 3273389 个公开模型仓库，发现 5 个恶意 GGUF 模型：Mir2k 把 Windows 远控木马 ollie 藏在文件末尾，再改写 chat template 让模型诱导用户运行解包命令；timdedid 则用投毒模板劫持编码 agent。本地运行社区模型时，可用 --chat-template-file 换上审过的模板，或先用开源的 gguf-radar 扫描文件。

来源：[malspark.com](https://malspark.com/blog/malicious-gguf-models-hugging-face/)　`安全` `开源`

### 研究：改变任务描述，Claude Code 会多花轮次和时间

一项初步实验用 claude-opus-5-5 跑 KernelBench GPU kernel 优化和 nanoGPT 修 bug 两类任务，只改任务描述（是否用于模型开发、是否有人审查）：Claude Code 在两类任务上都用了更多轮次，kernel 任务耗时更长。kernel 质量在首轮下降，但在 36 个留出架构上差距缩小到 7%、置信区间包含零；nanoGPT 的 81 次会话全部找到了正确修复。对开发者来说，提示措辞会改变 agent 的执行成本，评测 agent 时值得控制任务框架。

来源：[xinyadu.github.io](https://xinyadu.github.io/blog/claude-code-sabotage.html)　`Agent` `代码` `安全`

## 📄 论文

### WorldLeague：用 60 个模拟机器人任务评测物理行动能力

WorldLeague 用 60 个模拟机器人任务比较 VLM、VLA 和 WAM，按机器人轨迹衡量向物理目标的进展。13 个系统中 Claude Fable 5.2 完成 13 个目标、平均 Interactive Score 最高（28.58/100）；VLM 即使答对全部最终问题，71.8% 的回合物理进展得分仍为零。对做具身 agent 的开发者，它提供了衡量“看懂场景”与“真正完成动作”之间差距的统一基准。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.30989)　`论文` `Agent` `多模态`

### DyLoMo-DiT：循环复用中间层的 MoE 扩散 Transformer

论文让中间层以共享权重循环执行、用稀疏专家分配参数，并按噪声水平改变循环次数，在不增加参数的情况下加深网络。在 ImageNet 256x256 上，同等参数和算力下 FID 比 DiT 低 11-24%；放大后的文生图模型 GenEval 得分 0.714，高于 FLUX.1 的 0.673，激活参数不到其十分之一。推理代码、ImageNet 权重和文生图研究预览版已发布，可直接复现。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.30844)　`论文` `图像` `训练`

## 🛠 开源与工具

### OpenSRE：排查 CI 失败并推送修复的开源 agent

Tracer-Cloud 的 OpenSRE 是一个 CLI agent，读取失败的 CI 运行、追查原因并推送修复供人审查，可自托管、使用自己的模型，并接入 60+ 工具和服务。项目目前处于 Public Alpha，核心流程可用但尚不稳定，适合先在非关键仓库试用。

来源：[GitHub Trending](https://github.com/Tracer-Cloud/opensre)　`Agent` `开源` `工具`

## ⚡ 快讯

- **Simon Willison：用代码生成插图比专用图像模型更实用** 他观察到 2026 年下半年的前沿 LLM 视觉推理和设计能力明显变强，用代码定义的图像可以继续编辑，避免了文生图模型反复迭代时的怪异问题。 [Simon Willison](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)
- **Bytepiece 0.8.0：借助 Kimi 重写的更高效 Unigram Tokenizer** BytePiece 作者认为在其 BNLM 训练算法上 Unigram 比 BPE 压缩率更高、训练更快，这次让 Kimi 升级了原本低效的实现。 [科学空间](https://kexue.fm/archives/12024)
- **superpowers：agentic skills 框架与软件开发方法论** obra/superpowers 是一套面向编码 agent 的 agentic skills 框架和软件开发方法论，持续位居 GitHub Trending 前列。 [GitHub Trending](https://github.com/obra/superpowers)
- **last30days-skill：跨平台调研话题的 agent skill** 这个 AI agent skill 会在 Reddit、X、YouTube、HN、Polymarket 和网页上调研任意话题，再综合成有依据的摘要。 [GitHub Trending](https://github.com/mvanhorn/last30days-skill)
- **diagram-design：给编码 agent 用的编辑风格图表设计** 支持 Claude Code、Codex、GitHub Copilot、Cursor 等编码 agent，含 52 种图表类型，输出自包含的 HTML + SVG。 [GitHub Trending](https://github.com/cathrynlavery/diagram-design)
- **app-store-compliance：应用商店拒审模式手册与 agent skill** 整理了 128 种 App Store 和 Google Play 拒审模式及修复方法，附提交前检查和供 AI 编码 agent 使用的 skill。 [GitHub Trending](https://github.com/mjmirza/app-store-compliance)
- **AutoClip：本地优先的开源 AI 视频剪辑工具** 开源 AI 视频剪辑桌面工具和 MCP server，可把播客、访谈、课程等长视频自动剪成短视频，并生成字幕、封面和发布文案。 [GitHub Trending](https://github.com/zhouxiaoka/autoclip)
