# 2026-12-20 · AI 晨报

## 今日要点

- OpenAI 用自家模型在 Etched 芯片上从零写出 Kimi-K3 Gated MLA 内核，28 小时做到 97% roofline。
- NVIDIA 开放 Nemotron-Labs Cascade-3：30B MoE、3B 激活，主打 agentic coding。
- Google Cloud 开源 SpannerCG，称可让编码 agent 少用最多 50% 的 token。

## 🔥 头条

### OpenAI 模型 28 小时为 Etched 芯片写出近 roofline 内核

OpenAI 介绍与 Etched 的合作：模型只拿到 Etched 编程模型和架构的文档，就写出数值正确的 Kimi-K3 Gated MLA 内核，并在 28 小时内优化到 97% roofline；在 DeepSeek-V3.1 671B 上，decode 性能在 C=1、C=16、C=256 下分别提升 27%、49%、116%。对开发者来说，这说明模型已能把内核优化做到训练数据之外的新硬件上，新芯片的软件栈门槛可能因此降低。

来源：[OpenAI News](https://openai.com/index/faster-inference-with-etched)　`推理` `硬件`

### NVIDIA 开放 Nemotron-Labs Cascade-3：3B 激活的编码 agent 模型

NVIDIA 发布 Nemotron-Labs Cascade-3-30B-A3B，一个 30B MoE、3B 激活参数的开放模型，主打 agentic coding；训练用了近 1M 个覆盖软件工程、终端、前端、网络安全和 3D 创作的环境与任务，方法是 Cascade RL 加多领域 on-policy 蒸馏（MOPD）。模型基于 NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 后训练，采用 OpenMDW License Agreement, version 1.1；激活参数小，适合在本地或低成本部署编码 agent。

来源：[Hugging Face Trending Models](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B)　`模型` `开源` `代码`

### Google Cloud 开源 SpannerCG，给编码 agent 省 token

Google Cloud 推出开源的代码图索引器和 MCP 工具 SpannerCG：把仓库建成存放在 Spanner 上的代码图，agent 用确定性查询拿到代码片段、调用链和影响路径，不再反复 grep 和整文件读取。官方内部 A/B 测试称最多少用 50% 的 token、少调用 65% 的工具，可通过 MCP 接入 Claude Code、Google Antigravity 和 OpenAI Codex；大仓库里跑编码 agent 的团队可以拿来压成本。

来源：[cloud.google.com](https://cloud.google.com/blog/products/databases/cut-ai-coding-agent-token-costs-with-code-graphs-on-spanner) · [HN 讨论](https://news.ycombinator.com/item?id=50967147)　`工具` `Agent` `代码`

### OpenAI 公开 BSD 秩猜想证明预印本

OpenAI 在 GitHub 的 openai/math 仓库放出一篇预印本，称证明了椭圆曲线在 ℚ 上的 Birch and Swinnerton-Dyer 秩猜想：秩等于 L(E,s) 在 s=1 处的零点阶数；页面附有说明形式化范围的 Lean guide，并注明一般情况下首项系数仍未确定。页面没有说明证明如何产出，也没有同行评审信息，结论还需要数学界核查。

来源：[GitHub](https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026) · [HN 讨论](https://news.ycombinator.com/item?id=50972351)　`推理` `行业`

## 🧠 模型

### Caramel-2：在 Mac 上离线运行的 1.1B 语音合成模型

naklecha 发布 1.1B 参数的文本转语音模型 Caramel-2，有一男一女两个英文声音，在 Apple Silicon Mac 上完全离线运行，可以笑、停顿和结巴；自测词错误率 3.60%，Apache 2.0 许可允许商用。想在本地给应用、游戏或播客加自然人声的开发者可以直接试。

来源：[Hugging Face Trending Models](https://huggingface.co/naklecha/caramel-2)　`语音` `开源` `模型`

### General Reasoning 开源 Relic-Y2K-20B-Chat：知识停在 1999 年

General Reasoning 发布 Relic-Y2K-20B-Chat，一个从零训练的 20B 模型，预训练只用 1 January 2000 之前写成的文本，是其 Relic 系列「时间点模型」的首个开放模型，采用 Apache 2.0。因为模型没见过 21 世纪，它做的预测和科学估计可以直接对照真实历史检验，适合研究预测能力和数据泄漏问题。

来源：[Hugging Face Trending Models](https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat)　`模型` `开源`

## 📄 论文

### OpenPhysics-Bench：AI agent 在 30 个物理开放问题上取得进展

OpenPhysics-Bench 收录 50 个物理研究任务，其中 41 个是开放问题，每个任务用程序化验证器衡量是否超越文献已有结果；在 1,200 次自主研究运行中，agent 在 41 个开放问题里的 30 个上超越了已有参考。它给「AI 做科研」提供了可验证的度量方式，代码已开源。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.18501)　`论文` `Agent`

### HiDream Video 技术报告：VBench 第一，并推出交互式世界模型

HiDream 团队发布 HiDream-O1-Video 和 HiDream-A1：前者支持 5–20 秒 1080p 生成，在 VBench 排行榜以 89.74 总分排名第一；后者让编码 agent 构建可执行环境、修改物理参数，再驱动视频生成。报告还提出含 1,064 个 episode、38 个任务族的 API World Bench，用来评估物理一致性和因果响应。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.22396)　`论文` `视频`

## 🛠 开源与工具

### DwarfStar（ds4）：在消费级硬件上跑 DeepSeek V4 等大模型

antirez 的 DwarfStar（ds4）是一个刻意收窄的本地推理引擎，优先针对 DeepSeek V4 Flash，也支持 GLM 5.2 和 5.3、Qwen4-35B-A3B 等少数模型，后端覆盖 Metal、CUDA 和 ROCm，内存不够时可从 SSD 流式加载。它还自带原生编码 agent ds4-agent，适合想在 Mac、DGX Spark 或 Strix Halo 上本地跑大模型的开发者。

来源：[GitHub Trending](https://github.com/antirez/ds4)　`开源` `推理` `工具`

### Manifold 开源 Chicane：用诱饵页面拖住 AI 攻击 agent

Manifold 发布免费开源工具 Chicane，部署在网站和 API 前面，按 YAML 规则把可疑请求交给诱饵处理，让攻击 agent 去探索假数据，团队则能看到它想读或改什么，请求不会到达真实应用。它可作为独立反向代理或配合 Envoy 运行，采用 Apache 2.0 许可，适合想在现有防护之外加一层 agent 攻击观测的团队。

来源：[manifold.security](https://www.manifold.security/blog/chicane-open-source-web-decoy) · [HN 讨论](https://news.ycombinator.com/item?id=50967788)　`安全` `开源` `Agent`

### Cinetic：让编码 agent 用代码做产品发布短片

Cinetic 是一个给编码 agent 用的动效设计 skill，agent 按 brief 写脚本、做动画、配乐剪辑并检查导出，产出影片和对应源码；提供 Codex 和 Claude Code 插件，MIT 许可。今天在 GitHub Trending 排第二，适合想用 agent 批量做发布视频、功能演示的团队。

来源：[GitHub Trending](https://github.com/Leonxlnx/cinetic)　`工具` `Agent` `视频`

### anarlog 2.0：开源本地会议笔记改用 Rust GPUI 重写

fastrepl 的 anarlog（前身 Hyprnote）是开源的 Granola 替代品，不派机器人进会议，而是录本机音频、可在本地转写，笔记存在本地 SQLite；2.0 用基于 GPUI 的原生 Rust 界面替换了 Tauri 外壳。摘要和对话可接 Ollama 等本地服务器或自带 API key，MIT 许可，适合对会议隐私敏感的团队。

来源：[GitHub Trending](https://github.com/fastrepl/anarlog)　`工具` `开源` `语音`

### Ollama v0.40.25：MLX 后端加入 Mistral 5 量化导入

Ollama v0.40.25 的 mlxrunner 加入 NemoChonk（Mistral 5）的量化 trunk 导入，新增 muse-glimmer-1.5，并在无头 Linux 上登录时不再尝试打开浏览器。用 Mac 本地跑 Mistral 5 的开发者可以升级。

来源：[GitHub Releases](https://github.com/ollama/ollama/releases/tag/v0.40.25)　`工具` `推理`

## ⚡ 快讯

- **MITNC-1.0 许可证：MIT 条款但排除 Anthropic** 针对 Anthropic 限制公开 AI 研发的新政策，有人发布 MITNC-1.0：对所有人给 MIT 式授权，唯独排除 Anthropic, PBC，因此是 source-available 而非 OSI 开源许可。 [GitHub](https://github.com/the-shop/mitnc) · [HN 讨论](https://news.ycombinator.com/item?id=50966598)
- **Interconnects 批评 Anthropic 限制 AI 研究的新安全措施** Interconnects 撰文认为，Anthropic 扩大对 AI 研究的防护是把安全收窄成「只有我们能被信任来构建和理解 AI」，这类限制会加剧而非降低 AI 风险。 [Interconnects](https://www.interconnects.ai/p/anthropics-guardrails-against-open)
- **Anthropic 网络安全负责人列出防守方现在该启动的七个项目** Anthropic Cybersecurity Lead Michael Moore 提出七个安全团队应尽早开始的长期项目，用来持续加固系统、应对 AI 驱动的攻击。 [Claude Blog](https://claude.com/resources/articles/seven-security-projects-defenders-start-now)
- **Apple 研究纯语音语言模型的缩放规律** Apple 用 IsoFLOP 方法，在 7M-hour 语音语料上从零训练 50 多个模型配置，研究不靠文本监督的纯语音语言模型如何随算力缩放、与文本 LM 相比如何。 [Apple Machine Learning Research](https://machinelearning.apple.com/research/scaling-laws-speech-models)
