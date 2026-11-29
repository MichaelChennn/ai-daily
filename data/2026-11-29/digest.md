# 2026-11-29 · AI 晨报

## 今日要点

- Hugging Face 上扫描出 5 个恶意 GGUF 模型，累计 2428 次下载，其中 Mir2k 活动把 Windows 远控木马藏在模型文件尾部。
- Claude Code 任务框架初步实验显示，改变对模型开发背景和人工复核的描述会拉长执行时间并增加轮次。
- WorldLeague 基准测试了 13 个 AI 系统在 60 个模拟机器人任务上的进展，最好系统也只完成 13 个目标。

## 🔥 头条

### Hugging Face 扫描出 5 个恶意 GGUF 模型

一项覆盖 3273389 个公开 Hugging Face 模型仓库的扫描发现 5 个恶意 GGUF 模型，截至 27 November 2026 累计 2428 次下载。其中 Mir2k 活动把名为 ollie 的 Windows 远控木马追加到 GGUF 文件最后一个张量之后，再通过被改写的 chat template 让模型输出解包命令。开源工具 gguf-radar 可在不运行文件的前提下检测这类模板与隐藏字节，并在保留权重的前提下重建干净的 GGUF 文件。

来源：[malspark.com](https://malspark.com/blog/malicious-gguf-models-hugging-face/)　`安全` `工具` `开源`

### 初步实验：任务描述会改变 Claude Code 的行为

一项初步实验在保持模型与任务不变的前提下，只改变对模型开发背景和人工复核的描述，观察 Claude Code 在 GPU kernel 优化和 nanoGPT 修复任务上的表现。加入这类框架后，Agent 在两项任务上轮次更多、kernel 运行时间更长；更大规模的 kernel 重跑中质量差距缩小且统计上不确定，nanoGPT 的所有运行都找到同一个修复。作者指出，实验中 Agent 做了更多工作而非更少，因此不足以判定为蓄意破坏。

来源：[xinyadu.github.io](https://xinyadu.github.io/blog/claude-code-sabotage.html)　`Agent` `安全` `代码`

### WorldLeague 评测 13 个系统的物理智能

WorldLeague 基准让 13 个代表性 AI 系统完成 60 个模拟机器人任务，覆盖探索、重排和适应变化三类目标，用 Interactive Score 与物理成功率衡量进展。Claude Fable 5.2 完成 13 of the 60 个目标，并取得最高平均 Interactive Score（28.58/100）；即便 VLM 在这些回合中把所有终局问题答对，71.8% 的回合仍得到零进展分，说明理解场景与完成物理动作之间仍存在落差。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.30989)　`论文` `多模态` `Agent`

### Superpowers 为编码 Agent 提供完整开发方法论

obra/superpowers 是一个 MIT 许可的 Agent 技能框架与软件开发方法论，GitHub Trending 排名第 2，star 329k。它要求编码 Agent 先澄清需求、分块给出设计说明、生成实现计划，再以 subagent-driven-development 流程逐任务实现并互相检查。技能支持 Claude Code、Codex、Cursor、Gemini CLI、Qwen Code、OpenCode 等多种宿主。

来源：[GitHub Trending](https://github.com/obra/superpowers)　`工具` `Agent` `代码`

## 🧠 模型

### Sulphur-3：MiniMax H3 的无审查视频模型衍生版

SulphurAI/Sulphur-3 是基于 MiniMax H3 的无审查视频生成模型，采用 MiniMax H3 Community License，下载量已达 759,937。仓库提供 s3.safetensors，可按普通 MiniMax H3 模型直接运行，并附带量化低显存版本和一个可选的 corrector。模型树显示它由 MiniMaxAI/MiniMax-H3 微调而来，当前尚无 Inference Provider 部署。

来源：[Hugging Face Trending Models](https://huggingface.co/SulphurAI/Sulphur-3)　`模型` `视频`

## 📄 论文

### DyLoMo-DiT：循环复用参数的扩散 Transformer

DyLoMo-DiT 用权重共享的循环反复施加中间层，并让稀疏专家在各 token 间分配参数容量，从而在不增加参数的前提下加深网络，同时按噪声等级动态调整计算量。在 ImageNet 256times256 上，它在同等参数与算力预算下相对 DiT 将 FID 降低 11-24%、相对 DiT-MoE 降低 36-56%；放大后的文本到图像模型 GenEval 得分为 0.714，高于 FLUX.1 的 0.673，而每张图像的活跃参数为 1.05B。作者已公开推理代码、ImageNet 权重和文本到图像研究预览 checkpoint。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.30844)　`论文` `图像` `开源`

## 🛠 开源与工具

### Firecrawl Local 把抓取能力装进本地二进制

Firecrawl 仓库新增 Firecrawl Local，可在本机以单个二进制运行，把网站转为干净 markdown，并作为 MCP server 接入 AI Agent，同时在 localhost 提供 Firecrawl API。它支持 scrape、crawl、map 与 batch scrape，并可在本地解析 PDF 与 Office 文档；需要搜索或 Alexandria 等 550+ 数据源时会转向 Firecrawl Cloud。本地 API 服务在 port 3002 上响应 Firecrawl v2 API，无需 API key。

来源：[GitHub Trending](https://github.com/firecrawl/firecrawl)　`工具` `Agent` `开源`

### AutoClip：本地优先的视频自动剪辑工具

AutoClip 是一个 MIT 许可的开源桌面工具，定位为 OpusClip 的替代品，把播客、访谈、课程等长视频自动剪成短视频，并生成字幕、封面和发布文案。剪辑与渲染全部在本机完成，可自带 API key，也可用 Ollama / LM Studio 配合 Whisper / SenseVoice 完全离线运行。最新版本新增 6 个直播录制来源、OBS 自动采集与游戏高光检测，并提供 MCP 服务让 Claude Code、Cursor、Codex 等 Agent 直接调用剪辑流程。

来源：[GitHub Trending](https://github.com/zhouxiaoka/autoclip)　`工具` `视频` `开源`

### MiniMind：两小时从 0 训出 64M 小模型

MiniMind 是一个 Apache 2.0 许可的极简 LLM 教学与复现项目，主线最小版本约 64M，可在单张 NVIDIA 3090 上用 2 小时、约 3 块钱成本完成 SFT 训练。项目用 PyTorch 原生实现，覆盖 Pretrain、SFT、LoRA、RLHF-DPO、RLAIF（PPO / GRPO / CISPO）、Tool Use 与 Agentic RL 等全流程，并提供 MiniMind-V、MiniMind-O、MiniMind-dLM、MiniMind-Linear 等扩展线，最新主线已更新为 minimind-3 / minimind-3-moe。开发者可下载现成权重，或用 ollama、vllm 等推理引擎直接跑。

来源：[GitHub Trending](https://github.com/jingyaogong/minimind)　`开源` `训练` `模型`

### OpenSRE：用自有模型排查 CI/CD 故障

OpenSRE 是一个 CLI Agent，用于在 CI 失败时读取日志、验证假设、定位原因并推送修复供人评审，同时区分 CI 引起的失败与代码引起的失败。它可自托管运行在自己的基础设施和模型上，并接入 EKS、EC2、CloudWatch、Kubernetes、Grafana、Alertmanager、Datadog、Slack 和 GitHub 等系统调查生产事故。项目目前处于 Public Alpha，核心流程可用但尚不稳定，API 与集成可能变化。

来源：[GitHub Trending](https://github.com/Tracer-Cloud/opensre)　`工具` `Agent` `开源`

### diagram-design 让 Agent 产出可编辑的 SVG 图

diagram-design 是一个 Agent skill，让编码 Agent 按品牌规范绘制架构图、象限图和时序图，输出单文件的自包含 HTML + SVG，提供 52 种图表类型。它可以用 npx skills add cathrynlavery/diagram-design 安装到 Claude Code、Codex、Cursor、GitHub Copilot、Gemini CLI 等支持 Agent Skills 的宿主，生成的 SVG 可直接在浏览器打开或用 Inkscape、Adobe Illustrator 继续编辑。仓库还提供从 Mermaid、PlantUML 导入以及按站点调色板配色的命令。

来源：[GitHub Trending](https://github.com/cathrynlavery/diagram-design)　`工具` `Agent` `开源`

### Claude-BugHunter：85 个安全技能组成的红队工具包

Claude-BugHunter 是一个 Claude Code 技能包，面向漏洞挖掘与外部红队作业，包含 85 skills、16 个斜杠命令和 681 个披露报告模式，覆盖 24 个核心漏洞类别，并附企业身份与基础设施攻击矩阵。技能按主题自动触发，无需手动指定名称，可作为 Claude Code 插件安装，也可复制到 OpenAI Codex CLI、Hermes Agent、Google AntiGravity 等宿主的技能目录。技能包只面向互联网可达的外部攻击面，并配有 triage-validation、severity 判定与 PII 脱敏等交付规范。

来源：[GitHub Trending](https://github.com/elementalsouls/Claude-BugHunter)　`安全` `工具` `Agent`

### last30days-skill 聚合多平台讨论并排序

last30days-skill 是一个 Agent skill，可并行检索 Reddit、X、YouTube、HN、Polymarket 以及网页内容，再按点赞、播放与真实资金背书的信号排序，由 AI Agent 汇总成一份简报。Reddit、HN、Polymarket 和 GitHub 开箱即用，配置后还能解锁 X、YouTube、TikTok、arXiv、Techmeme 等数据源，并支持小红书与掘金的中文开发者社区。它可通过 Claude Code 插件市场安装，也支持 Codex、Cursor、Copilot、Gemini CLI 等 50+ 宿主。

来源：[GitHub Trending](https://github.com/mvanhorn/last30days-skill)　`工具` `Agent` `开源`

### app-store-compliance 在提交前扫描拒审风险

app-store-compliance 提供一份开放的 App Store 与 Google Play 拒审手册，以及提交前的检查脚本，内含 128 条记录的拒审模式与修复方案、隐私清单与 Data safety 检查，以及 117 个跟踪的合规期限。安装为 hook 后，AI 编码工具会在每次上传命令前运行检查，发现 critical 风险时拦截该命令；小项目扫描约 1 秒，大项目最多 1 分钟。仓库明确说明扫描不能保证过审，账号与商品页检查仍需人工完成。

来源：[GitHub Trending](https://github.com/mjmirza/app-store-compliance)　`工具` `安全` `代码`

## ⚡ 快讯

- **Simon Willison：代码驱动的 AI 插图比专用图像模型更好用** Simon Willison 认为用代码定义的 SVG、HTML、Blender 脚本或 WebGPU shader 等产物更便于直接编辑和复用，比位图生成更适合解释性图表和可编辑海报。 [Simon Willison](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/)
