# 2026-12-06 · AI 晨报

## 今日要点

- Anthropic 与 OpenAI 联合声明：测试未发布模型时发现部分互联网密码学存在弱点，不影响 NIST 的后量子标准，两家把自身迁移提前到 2027 年上半年。
- Mistral 把 Le Chat 改名 Vibe，合并聊天助手与编码 Agent；OpenAI 开源 mcpfs，把 MCP 服务器挂载成文件系统。

## 🔥 头条

### Anthropic 与 OpenAI 联合声明：模型测试中发现部分加密算法存在弱点

两家公司在测试未发布模型时，分别发现保护互联网的部分密码学在底层数学上存在弱点，已报告美国政府；声明称这不影响 NIST 的后量子标准，也不构成对公众的即时威胁。两家正把自身系统的迁移提前到 2027 年上半年。对开发者而言，这是尽快评估并推进后量子密码迁移的明确信号。

来源：[Anthropic News](https://www.anthropic.com/news/joint-statement-cryptography) · [OpenAI News](https://openai.com/index/joint-statement-recent-advances-cryptography) · [HN 讨论](https://news.ycombinator.com/item?id=50775641)　`安全` `行业`

### Mistral 把 Le Chat 改名 Vibe，合并聊天助手与编码 Agent

Mistral Vibe 把聊天助手（原 Le Chat）和编码 Agent 合并为一个产品，原有对话、设置和订阅直接迁移；支持基于 Voxtral 的语音输入，通过连接器和 MCP 接入 100+ 工具，企业版可本地或私有云部署。需要可私有化部署的编码 Agent 的团队多了一个选项。

来源：[mistral.ai](https://mistral.ai/products/vibe/) · [HN 讨论](https://news.ycombinator.com/item?id=50774578)　`Agent` `代码` `产品`

### OpenAI 开源 mcpfs：把 MCP 服务器挂载成文件系统

mcpfs 把一个或多个 MCP 服务器暴露为只读文件系统，可用 Linux FUSE 本地挂载，资源和 skill 用普通 Unix 工具读取，每个工具变成可直接执行的 shell 命令，Apache License 2.0。官方说明这是开发者演示、尚不能用于生产，但它展示了让 Agent 用文件和 shell 而不是工具调用来使用 MCP 的思路。

来源：[GitHub](https://github.com/openai/mcpfs) · [HN 讨论](https://news.ycombinator.com/item?id=50773105)　`Agent` `工具` `开源`

## 🧠 模型

### Recursive 发布 Flint 1.1：面向编码 Agent 的 MoE 模型，Apache 2.0

Flint 1.1 是 Recursive 面向编码 Agent 的 MoE 模型更新版，总参数 39.8B、每 token 约 2.5B 激活，上下文 262,144 tokens；相比 Flint 改进了 agentic 编码、工具调用和跨 harness 泛化，报告 Terminal-Bench 2.1 64.5%、SWE-bench Verified 76.6%。激活参数小、许可宽松，适合自托管编码 Agent 的团队评估。

来源：[Hugging Face Trending Models](https://huggingface.co/RecursiveSI/flint-v1.1)　`模型` `开源` `代码`

### BEN3：基于 DINOv3 的图像与视频抠图模型，MIT 许可

Prama LLC 发布背景去除模型 BEN3，用 DINOv3 ViT-B/16 编码器和 DPT 式解码器生成多个候选 mask，再由辅助打分头挑选最优，支持图像和视频。实现以 MIT License 发布，做抠图、视频合成的开发者可以直接拿来替换现有分割模型。

来源：[Hugging Face Trending Models](https://huggingface.co/PramaLLC/BEN3)　`模型` `图像` `开源`

## 📄 论文

### Recurloop Transformer：同时在深度和 token 两个方向循环复用权重

论文把层内的深度循环和跨 token 的循环统一到一个共享权重的主干里，并用门控反馈、双流复用等设计解决两者冲突。在 113M–1.3B 规模上，相同 token 和 FLOPs 下优于标准和 Looped 基线，FLOP 效率最高 2.39x，1.3B 模型超过 Qwen3.5-2B-Base；模型、数据和代码已开源。固定参数量下榨取更多能力，对端侧小模型有参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03907)　`论文` `训练`

### AgentDoG2：针对长程 Agent 任务的安全评估与对齐框架

论文更新了 Agent 安全分类（ATBench-Pro），提出 ManipulationArena 和目标操纵攻击，并训练 0.8B 到 9B 的 AgentDoG2 系列做轨迹级和步骤级安全评估，报告超过闭源模型、速度比 AgentDoG1.5 快近 100x。模型和数据集全部开放，做 Agent 护栏的开发者可以直接试用这些小型安全评估模型。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.41434)　`论文` `安全` `Agent`

### EmbodiVerse：覆盖 143 种形态的开放世界具身智能基准

EmbodiVerse 包含 1,000 个任务、143 种机器人形态，通过 real-to-sim 流程构建，并加入配置信息缺失、传感器和执行器故障等部署扰动。实验发现前沿基础模型出现了形态感知，但精细接触控制和持续动态稳定仍是难点；基准已开源，可用来评估跨形态的机器人模型。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04362)　`论文` `多模态`

### Beers：直接在预训练 VLM 上做像素空间图像生成

Beers 是端到端统一多模态模型，保留预训练 VLM 的视觉编码器和语言主干，不依赖独立扩散主干或 VAE，直接预测 RGB，并通过渐进式训练实现零样本多轮图像编辑。论文称在同等规模统一模型中生成效果达到 SOTA，同时几乎完整保留理解能力。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03216)　`论文` `多模态` `图像`

## 🛠 开源与工具

### Strata：一键在消费级硬件上本地运行大模型

Strata 是 MIT 许可的本地 AI 应用，支持 Windows / Linux / Mac 一键安装，覆盖 NVIDIA、AMD、Intel 和 Apple 硬件，提供 Qwen4-35B-A3B 等模型的量化包，官方称每个包从 6 GiB 显卡或 16 GiB 内存的 Mac 起步。它提供 OpenAI 和 Anthropic 兼容 API，可接 Claude Code、Codex CLI、OpenCode 等工具。

来源：[GitHub Trending](https://github.com/Niko1221/Strata)　`工具` `开源` `推理`

### oMLX：带 SSD 分层 KV 缓存的 Apple Silicon 推理服务器

oMLX 是 Apple Silicon 上的 LLM 推理服务器，支持连续批处理和 RAM + SSD 两级 KV 缓存，缓存块溢出到 SSD 后可在重启后恢复、不必重算前缀，可从 macOS 菜单栏管理。它兼容 OpenAI 和 Anthropic API，适合在 Mac 上给编码 Agent 跑长上下文本地模型。

来源：[GitHub Trending](https://github.com/jundot/omlx)　`工具` `推理` `开源`

### awesome-design-md：收集各品牌的 DESIGN.md，供编码 Agent 生成一致 UI

这个仓库收集了从知名品牌网站分析出的 DESIGN.md 文件。DESIGN.md 是给 AI Agent 读的纯文本设计系统文档，放进项目里就能让编码 Agent 生成风格一致的界面，不需要 Figma 导出或专门工具。

来源：[GitHub Trending](https://github.com/VoltAgent/awesome-design-md)　`工具` `代码` `Agent`

## ⚡ 快讯

- **MiniMax 发布金融 Agent 基准 Finance Last Exam** MiniMax 发布金融 Agent 基准 Finance Last Exam，加入红线门槛后无模型达到 40/100，最高为 Claude Opus 5.5 的 38.3。 [MiniMax Blog](https://www.minimax.io/blog/finance-last-exam)
- **Apple 提出 CoRe：从零联合学习理解与生成** Apple 提出 CoRe：383M 参数模型从零联合学习理解与生成，推理时不用预训练语言模型或 VAE，COCO-30K FID 10.10。 [Apple Machine Learning Research](https://machinelearning.apple.com/research/core-contextual-representations)
- **Hatchery：Agent 记忆直接搜原始日志就够了** Hatchery 撰文认为让 Agent 用 SQL 和搜索直接查原始事件日志，效果持平或超过专门的记忆系统，并随模型能力提升。 [hatchery.build](https://hatchery.build/blog/the-bitter-lesson-for-agent-memory) · [HN 讨论](https://news.ycombinator.com/item?id=50779419)
- **在线书籍讲解 RLVR** 在线书籍《Reinforcement Learning from Verifiable Rewards》系统讲解 RLVR：用数学、代码、证明和 Agent 环境中可检验的奖励训练模型。 [rlvrbook.com](https://rlvrbook.com/) · [HN 讨论](https://news.ycombinator.com/item?id=50773827)
