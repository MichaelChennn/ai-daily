# 2026-12-04 · AI 晨报

## 今日要点

- Qwen 团队发布 Qwen4-35B-A3B 开放权重：多模态 MoE、1M 上下文、Apache-2.0，transformers、llama.cpp、vLLM、SGLang 首日支持。
- MiniMax 公布 2.74T 总参数的 MiniMax-M4 技术报告，权重即将发布；Google 发布医疗开放模型 MedGemma 2。
- Gemini API 支持在对话中途更新系统指令和工具而不破坏提示缓存。

## 🔥 头条

### Qwen 发布 Qwen4-35B-A3B 开放权重，主打本地部署

Qwen4-35B-A3B 是原生多模态 MoE 模型，约 35B 主参数、每 token 激活约 3.8B，另有约 20.5B 的 PLE 参数，支持文本、图像、视频输入和 1M token 上下文，采用 Apache-2.0 许可。Hugging Face 与 Qwen 团队合作，transformers、llama.cpp、vLLM、SGLang、MLX 首日可用，并提供 BF16、FP8、GGUF 等版本；在 Apple Silicon M5 上用 Q4 量化配合 MTP 投机解码，生成速度提升 22%。想在本地跑中等规模多模态模型的开发者可以直接上手。

来源：[Hugging Face Blog](https://huggingface.co/blog/qwen4) · [Hugging Face Trending Models](https://huggingface.co/Qwen/Qwen4-35B-A3B)　`模型` `开源` `多模态`

### MiniMax 公布 MiniMax-M4：2.74T 总参数的多模态 MoE

MiniMax 在 GitHub 发布 MiniMax-M4 技术报告：原生多模态 MoE，2.74T 总参数、每 token 激活 66B，上下文 1M token，定位为开放权重模型。仓库写明权重“即将发布”，目前还不能下载，本地部署门槛也会很高，先关注技术报告即可。

来源：[MiniMax-M4 GitHub](https://github.com/MiniMax-AI/MiniMax-M4) · [HN 讨论](https://news.ycombinator.com/item?id=50747624)　`模型` `开源` `多模态`

### Google 发布医疗开放模型 MedGemma 2，加入工具调用和引用溯源

MedGemma 2 基于 Gemma 4，提供 26B MoE（每 token 激活 4B）和 E4B 两个尺寸，新增原生医疗工具调用和 grounding 能力，可以依据给定的参考资料回答并引用原文段落。Google 报告在 MedAgentBench、AgentEHR、MedCalc-Bench 上相对 Gemma 4 均有提升，例如 E4B 在 AgentEHR 上 F1 超过 Gemma 4 的 2.5x。做医疗 Agent 的开发者多了一个开放模型底座。

来源：[Google Research](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/) · [google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it) · [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)　`模型` `开源` `Agent`

### Gemini API 支持对话中途更新系统指令和工具，不破坏提示缓存

Interactions API 现在可以在任意一轮发送 system_input 步骤来追加系统指令或增删函数工具，此前的轮次仍然命中缓存；以往改写系统指令或工具列表会让提示缓存失效。该功能在 Gemini API 中对所有 Gemini 4 模型公开预览。长会话 Agent 可以按阶段切换规则和工具，而不用为整段历史重新付费。

来源：[Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)　`工具` `Agent` `产品`

## 🧠 模型

### OpenBMB 开源端侧 MoE 模型 MiniCPM5-15B-A2.5B

MiniCPM5-15B-A2.5B 总参数 15B、激活 2.5B，上下文 524,288 token，Apache-2.0 许可，面向端侧 Agent。模型卡称它在与 MoE 基线的对比中 36 项基准里 22 项第一，在 iPhone 18 Pro Max 上约 3 GB 内存可达 30 tokens/s。适合需要在手机或 PC 本地跑 Agent 的场景。

来源：[Hugging Face Trending Models](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)　`模型` `开源`

### Tether 发布端侧视觉语言模型 VisionPsy2-850M 与 490M

Tether AI Research 发布 VisionPsy2 两个小型 VLM，850M 版本在其 26 项基准上平均 69.30，略高于 Qwen3.5-2B 的 69.25。在 Galaxy S26+ 上 VisionPsy2-850M 用 1.2 GB 内存、4 秒内给出回答；权重以 Apache 2.0 发布，提供 safetensors 和 GGUF，面向研究和教育用途。手机端多模态应用可以参考。

来源：[Hugging Face Blog](https://huggingface.co/blog/qvac/visionpsy2-blog)　`模型` `开源` `多模态`

### Mistral 发布汽车碰撞物理模型 Crash Dynamics

Mistral Crash Dynamics（Crashtral）是 Mistral 的物理基础模型，几秒内预测车身结构在正面碰撞中的变形，在八款车型的 40,000 次整车碰撞仿真上预训练，最大版本 1.5B 参数。目前是早期预览，开放权重计划于 January 2027 在 Hugging Face 发布。它展示了用预训练模型替代部分 FEA 仿真的思路。

来源：[Mistral AI News](https://mistral.ai/news/mistral-crash-dynamics/)　`模型` `行业`

## 📄 论文

### PaddleOCR-VL-1.8：文档解析精度和速度再提升

PaddleOCR-VL-1.8 沿用两阶段设计和 0.9B 识别模型，新增 PP-DocLayoutV4 版面模型，并针对生僻字、少数民族文字、复杂表格和公式重建训练数据。论文报告 OmniDocBench v1.6 得分 97.44，单张 A100 每秒解析 4.34 pages。做文档解析和 RAG 预处理的团队值得评估。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04209)　`论文` `多模态` `开源`

### GameSWE：在真实游戏运行时里评测编码 Agent

GameSWE 包含 150 个基于 12 款游戏开源 mod 的修复与构建任务，提交会被编译并加载进真实游戏或服务器运行测试，不用 mock 或 LLM 评审。最好的 Agent 解决 69.0% 的任务，三个模型不超过 25.0%。对编码 Agent 来说，只看仓库自带测试可能高估它们在真实宿主程序里的表现。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.39516)　`论文` `Agent` `代码`

### KEEP：按请求动态裁剪 MoE 专家

KEEP 先用完整模型做 prefill，再根据路由信息为每个请求挑选要保留的专家，以解决静态专家裁剪超过 50% 稀疏度后精度明显下降的问题。作者称在 75% 稀疏度下仍保留 90–97% 的稠密模型精度，解码吞吐最高提升 3×。显存有限却想跑大 MoE 的场景值得关注。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.36547)　`论文` `推理`

### Neso：用强化学习让 LLM 直接操控机器人

Neso 是 4B 和 27B 两个开放权重的机器人操作 Agent，直接根据指令、视觉观测和机器人状态输出末端执行器命令，不依赖专家演示。Neso-27B 在 LIBERO-Spatial 上经后训练成功率从 0.2% 升到 70.6%，再蒸馏出可本地部署的 4B 版本。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.02557)　`论文` `Agent` `训练`

## 🛠 开源与工具

### Claude Managed Agents for Amazon Bedrock 开放公开预览

Bedrock 用户现在可以用 Claude Managed Agents 构建自主 Agent，由 AWS 运营服务，Agent 工具在用户自己 AWS 账户内的 AgentCore Runtime 沙箱中运行，每个会话一个容器。Managed Agents 本身不额外收费，按现有 Bedrock 价格计费。已经在 AWS 上做治理的团队可以直接沿用 IAM 和审计配置。

来源：[Claude Managed Agents for Amazon Bedrock is now available in public preview](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock) · [New ways to build with Claude on AWS](https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws)　`Agent` `产品`

### Transformers v5.26.0 加入 Qwen4、Qwen4 MoE 和 Molmo3

新版本加入 Qwen4（Gated DeltaNet 与 Qwen Sparse Attention 结合）及 Qwen4 MoE 的文本和图像/视频模型类，并加入 Ai2 的 Molmo3。升级后即可用 transformers 加载这两个新模型家族。

来源：[GitHub Releases](https://github.com/huggingface/transformers/releases/tag/v5.26.0)　`工具` `开源`

### Codex CLI 0.174.0：终端里直接开 Cloud 对话

新版支持用 codex --cloud 开启 Cloud 对话、用 codex resume --cloud 恢复，并能在 Agent Command Center 一起浏览本地和 Cloud 任务；/status 改为带实时用量和速率限制的分页报告，终端登录还提供 Google Cloud Vertex AI 和自定义网关的引导设置。

来源：[GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.174.0)　`工具` `代码` `Agent`

### Claude Code v2.1.336：企业管理后台支持下发 hooks 和状态栏

由 Enterprise Admin Console 管理的组织现在可以统一下发 hooks 和状态栏设置，并为 Amazon Bedrock、Google Cloud 的 Agent Platform 和 Microsoft Foundry 连接配置 base URL；另外可以从 Remote Control 回应 Agent 队友的权限请求，/help 的命令列表也加了搜索。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.336)　`工具` `代码`

## ⚡ 快讯

- **Axel Labs 用单张 RTX 4090 跑原版 748B DeepSeek-V4.1-Flash** Axel Labs 以官方 FP8 + MXFP4 权重、不重新量化，在一张 RTX 4090 加 468.1 GiB 主机内存上跑出 78.76 tokens/s 的解码速度。 [Axel Labs](https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090) · [HN 讨论](https://news.ycombinator.com/item?id=50751970)
- **langchain-core 1.9.0：每条消息默认带 id** langchain-core 1.9.0 默认给每个 BaseMessage 分配 id，并在 model profiles 中暴露 prompt-cache 策略。 [GitHub Releases](https://github.com/langchain-ai/langchain/releases/tag/langchain-core%3D%3D1.9.0)
