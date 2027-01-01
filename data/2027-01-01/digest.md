# 2027-01-01 · AI 晨报

## 今日要点

- SpaceX Super Intelligence 发布 Grok 5 测试版，API 定价为输入 $2/M、输出 $6/M。
- River 开放 2.66T 参数的基座模型 River-1 Base。
- Gemini 3.8 Flash 和 3.6 Flash 的 API 价格从 1 月 1 日起翻倍。

## 🔥 头条

### SpaceX Super Intelligence 发布 Grok 5 测试版

Grok 5 是 1.8 trillion 参数的 looped transformer，在 100 trillion tokens 上训练，定位编码、工程和知识工作，目前以 beta 形式开放申请。API 定价为输入 $2/M、输出 $6/M、缓存 $0.2/M，beta 期间 API 五折；想比较前沿模型的开发者可以申请试用，官方称它在 SpaceX 和 Tesla 的工程基准上超过所有公开模型。

来源：[xAI](https://spacexsi.com/news/grok-5) · [HN 讨论](https://news.ycombinator.com/item?id=51138528)　`模型` `代码` `产品`

### River 开放 2.66T 参数基座模型 River-1 Base

新实验室 River（CEO 为 xAI 联合创始人 Igor Babuschkin）在 Hugging Face 发布 River-1 Base：2.66T 总参数、每 token 激活 52.8B 的 MoE 基座模型，原生 1M 上下文，训练了 15.42T tokens，按 River Open Model License Agreement 发布。它是未经指令微调的基座检查点，许可要求下游模型名称带上 River，适合有算力做后训练或研究的团队。

来源：[Hugging Face Trending Models](https://huggingface.co/riverai-org/River-1-Base) · [Simon Willison](https://simonwillison.net/2026/Dec/31/grok-5-river-1/)　`模型` `开源` `训练`

### Gemini 3.8 Flash 与 3.6 Flash 的 API 价格今起翻倍

从 1 月 1 日起，Gemini 3.8 Flash 和 3.6 Flash 的付费 API 输入价从 $0.75 涨到 $1.50、输出从 $3.75 涨到 $7.50（每 1M tokens），Caching、Batch 和 Priority 也同步翻倍。用这两个模型跑量的开发者要重新核算成本，或评估 Flash-Lite 等替代。

来源：[Gemini API pricing](https://aistudio.google.com/docs/pricing) · [HN 讨论](https://news.ycombinator.com/item?id=51130664)　`产品` `行业`

## 🧠 模型

### Agnes AI 发布 Agnes 3.1 Flash 与 Pro 多模态 MoE 模型

Agnes AI 在 Hugging Face 发布两个视觉语言 MoE 模型：Agnes 3.1 Flash 约 42B 参数、每 token 激活约 4.4B，权重和代码以 Apache License 2.0 发布；Agnes 3.1 Pro 约 147B 参数、激活约 8.3B，使用自定义许可。Flash 的宽松许可适合想本地部署多模态模型的团队，模型卡里的评测是自家给出的。

来源：[Agnes-AI/Agnes-3.1-Flash](https://huggingface.co/Agnes-AI/Agnes-3.1-Flash) · [Agnes-AI/Agnes-3.1-Pro](https://huggingface.co/Agnes-AI/Agnes-3.1-Pro)　`模型` `开源` `多模态`

### 字节发布端侧生图与编辑模型 DreamLite2

ByteDance 的 DreamLite2 是 0.39B 的紧凑 Diffusion Transformer，在移动端统一文生图和单图、多图指令编辑；蒸馏版 DreamLite2 Mobile 只需 4 步去噪、不用 CFG。权重为 CC BY-NC 4.0，不能商用，适合研究端侧图像生成。

来源：[Hugging Face Trending Models](https://huggingface.co/ByteDance/DreamLite2)　`模型` `图像`

## 📄 论文

### OmniALE：专业音视频任务上，最强 agent 平均仅 62.34 分

OmniALE 基准包含 8 个领域的 88 个长程专业音视频任务，agent 在带专业媒体软件和 24 个本地专家模型的 GPU 环境中交付成品。17 个模型-harness 配置中排名第一的 Claude Opus 5.6 平均只有 62.34/100，70.5% 的零分来自缺少交付物或未过校验，做多模态 agent 的团队可以用它找短板。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.48994)　`论文` `Agent` `多模态`

### WoRV-0：在仿真中训练的 9B 机器人控制 VLM

WoRV-0 是在仿真中训练的 9B VLM，能记住已不可见的证据、从动作结果推断规则，并通过文本化的 Adaptive Keypose 控制机器人。只用 401 H200 GPU-hours、26K 条仿真示范，单个检查点在 RoboMME 上成功率 93.1%、LIBERO-PRO 上 71.5%；权重、代码和数据已公开。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.47164)　`论文` `多模态` `开源`

### SkyCUA：快慢双速的实时电脑操作 agent

SkyCUA 在共享的冻结骨干上学会直接预测点击，把慢速教师推理前的隐状态蒸馏给快速策略，难的步骤再交给冻结模型并留下短计划。它在桌面、网页和移动网页任务上降低推理时间，多数多步基准上超过原生推理，对需要低延迟的 computer-use agent 有参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.48821)　`论文` `Agent`

### Youtu-VL-GUI：只靠屏幕、鼠标和键盘的小型桌面 agent

Youtu-VL-GUI 用紧凑模型仅通过截图、鼠标和键盘操作 macOS、Windows 和 Ubuntu，训练结合已验证示范的 SFT 和在真实桌面上的强化学习，用前缀树给单个回合分配奖励。在纯 GUI 评测中，它以最强开源 agent 一小部分的激活参数取得有竞争力的表现，说明不依赖 shell 或应用 API 的路线可行。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.48633)　`论文` `Agent`

## 🛠 开源与工具

### llama.cpp v1.3.0：新增 GLM-5.4 等模型支持与磁盘级 MoE 缓存

llama.cpp v1.3.0 新增 GLM-5.4、MiniCPM-o 5.5、Granite Docling V2 等模型支持，MoE 缓存加入磁盘支撑的 host 层，并新增 BF16 激活、sparse-KV offload 和持久化的服务端 prompt 缓存，ggml 升到 v1.4.0。本地跑大 MoE 模型、或用 llama serve 做服务的开发者值得升级。

来源：[GitHub Releases](https://github.com/ggml-org/llama.cpp/releases/tag/v1.3.0)　`工具` `开源` `推理`

### Hugging Face 发布 ARD 1.0 与数据发现服务 Banyan

Agentic Resource Discovery（ARD）1.0 让 agent 在运行时按标准方式查找 MCP 服务器、Agent Skills、Spaces 和数据；基于它的 Banyan 收录 SEC、World Bank 等发布方的 125,000 多个公开变量，只描述数据源，agent 再去发布方取实时数据。把 MCP 客户端指向 Banyan 的端点即可使用，无需 API key。

来源：[Hugging Face Blog](https://huggingface.co/blog/agentic-resource-discovery)　`Agent` `工具`

## ⚡ 快讯

- **Raschka 年度回顾《The State of LLMs 2026》** Sebastian Raschka 回顾 2026 年 LLM 进展，统计全年 98 个主要开放权重 LLM 发布，并讨论架构变化、训练和文本分类器回归等话题。 [Sebastian Raschka](https://magazine.sebastianraschka.com/p/the-state-of-llms-2026)
- **Claude Desktop 隐私集体诉讼在加州北区联邦法院提起** Hall Attorneys 公布 Boswell v. Anthropic, PBC 的起诉状，针对 Claude Desktop 隐私问题，目前仅为指控，尚未认证集体。 [hallattorneys.com](https://www.hallattorneys.com/dockets/anthropic) · [GitHub](https://github.com/DavidBellamy/claude-sift-beacon-evidence)
