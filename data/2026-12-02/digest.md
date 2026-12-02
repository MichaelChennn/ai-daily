# 2026-12-02 · AI 晨报

## 今日要点

- Amazon 开放 Ergo 权重：1.1T 总参数、每 token 55B 激活，面向编码和 Agent 工作流，可免费商用。
- OpenAI 与 AWS 扩大合作，Codex 可在 Amazon Bedrock 上使用，Amazon Bedrock Managed Agents for OpenAI 进入公开预览。
- Hetzner 推出兼容 OpenAI 和 Anthropic 格式的推理 API，模型全部跑在自有数据中心。

## 🔥 头条

### Amazon 开放 Ergo 权重：1.1T 总参数、55B 激活

Amazon Frontier Model Research 发布开放权重模型 Ergo，面向软件工程和 Agent 工作流：1.1T 总参数、每 token 55B 激活、1M tokens 上下文，DeepSWE 上 74.2%、Terminal-Bench 4.0 上 46.2%。权重许可免费，允许微调、再分发和商用；Amazon Bedrock 上的价格是每百万输入 tokens $1、输出 $3。需要可自托管、可商用的大型编码模型的团队多了一个选择。

来源：[Hugging Face Trending Models](https://huggingface.co/Amazon-FMR/Ergo)　`模型` `开源` `代码`

### OpenAI 与 AWS 扩大合作：Codex 上 Bedrock，Managed Agents 公测

OpenAI 在 re:Invent 期间宣布扩大与 AWS 的合作：开发者可以在 Amazon Bedrock 上使用 Astra 等前沿模型和 Codex，Amazon Bedrock Managed Agents for OpenAI 进入公开预览；OpenAI 还为关键服务行业的合格客户提供最多 $25 million 的 AWS 额度，用于 Daybreak 安全模型。已经在 AWS 上的团队可以在现有云环境里直接接入 OpenAI 模型和编码 agent。

来源：[OpenAI News](https://openai.com/index/openai-aws-reinvent-2026)　`产品` `行业` `Agent`

### Hetzner 推出推理 API：自有机房，兼容 OpenAI 和 Anthropic 格式

Hetzner 上线 Inference API，提供 GLM 5.3、GLM 5.3 Flash、Kolibri 1 和嵌入模型 BGE M3，按百万 tokens 计费，接口兼容 OpenAI 和 Anthropic API 格式。模型全部跑在 Hetzner 自己的数据中心，提示词和回答不存储、也不用于训练。需要把数据留在欧洲的团队，可以把现有 OpenAI 或 Anthropic 格式的代码迁过来调用开放模型。

来源：[hetzner.com](https://www.hetzner.com/ai/inference-api/) · [HN 讨论](https://news.ycombinator.com/item?id=50712416)　`产品` `推理`

### Mistral 公开 Voxtral Transcribe 3 技术细节：支持 53 种语言

Mistral 发布 Voxtral Transcribe 3 的技术解读：Small 版基于 Mistral Small 4，Mini 版基于 Ministral 3B，支持的语言扩展到 53 种；在 FLEURS 上 Small 平均 WER 为 4.0%，Mini 为 4.5%。流式版本的延迟可以通过 target_streaming_delay_ms 调整，官方推荐 480ms。做多语种转写或语音 agent 的开发者可以拿它和现有 ASR 方案对比。

来源：[Mistral AI News](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/)　`语音` `模型`

## 🧠 模型

### Ai2 开源 4B 深度研究 Agent DR Tulu 2

Ai2 从 Qwen3.5-4B 出发，直接用强化学习训练出 DR-Tulu2-4B，训练用的搜索环境由新框架 DR-Anything 在本地模拟生成。它在十个基准上平均 49.3，在 10 个基准中的 9 个上取得开源深度研究 agent 的最好成绩；模拟环境的搜索 API 成本为 $17.52，真实网络上则是 $4,548。想训练自己的研究型 agent 的团队，可以借鉴这套不依赖付费搜索 API 的训练方式。

来源：[Ai2](https://allenai.org/blog/dr-tulu2) · [Hugging Face Blog](https://huggingface.co/blog/allenai/dr-tulu2)　`Agent` `开源` `训练`

### Google DeepMind 开源 CellGemma：预测细胞对治疗的反应

CellGemma 基于 Gemma 4 E4B 架构，预测细胞对小分子药物、细胞因子、CRISPR 基因扰动等干预的反应，按 Apache 2.0 许可开放。它是研究中唯一在全部 32 项基准评测上都超过群体平均值的模型，体积小到可以在单块工作站 GPU 上跑虚拟筛选。做生物计算的开发者可以直接下载权重在本地实验。

来源：[Google DeepMind Blog](https://deepmind.google/blog/cellgemma-predicting-cell-responses-to-help-accelerate-cancer-research/) · [Google Blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)　`模型` `开源`

## 📄 论文

### NL2Repo-Pro：从零写出生产级代码库，最好成绩功能接受率 61.7%

NL2Repo-Pro 包含 150 个基于真实库的任务，agent 根据规格从零写出整个库，再按功能逐个用原仓库测试验收。Claude Opus 5.5 最强，测试通过率 87.2%，但功能接受率（FAR）只有 61.7%，150 个库里只有 7 个所有功能都被接受。它说明测试通过率会高估编码 agent 的实际交付程度。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.38050)　`论文` `代码` `Agent`

### LoopTitan：循环 MoE 的收益主要来自网络形状，不是参数复用

论文用预算匹配的对照实验拆解循环 MoE，发现参数复用本身几乎没有带来收益，增益主要来自网络形状、残差缩放和优化器；在 Muon 下，同参数同算力的更深标准 MoE 能拿到多一次复用收益的 90.2%。作者开源 LoopTitan，发布 17 个预训练模型，482 次实验以 GitHub issue 形式公开。比较 MoE 架构改进时，先对齐参数、FLOPs 和 KV cache 预算才有意义。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.34821)　`论文` `训练`

### AAAWorld：让玩家试玩来评测 AI 生成的游戏

AAAWorld 收录 1,001 款参考游戏，用玩家试玩后的人工评分衡量生成游戏达到参考作品质量的程度，共收集 11,794 条有效评价。GPT-6 Astra 在三个 OpenCode 难度档上得分最高，在 Easy 和 Medium 上超过 Opus 5.5，尽管它的自动检查分更低；多轮修改时玩家反馈也比自动报告更有效。用 agent 生成游戏或交互应用时，自动化检查不能代替真人体验。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.38800)　`论文` `代码`

## 🛠 开源与工具

### Google Antigravity 推出科学文献插件：数据提取和引文核查

Google DeepMind 为 Antigravity 发布 Scientific Literature 插件，包含 Dataset Curator、Citation Checker 和 Paper Finder skill。Dataset Curator 从 PDF、图表和补充材料中抽取数据，并把每个数据点链接回论文出处；Citation Checker 核对参考文献是否存在、被引文献是否支持正文中的说法。做文献综述、整理数据集的研究者可以把这些手工活交给 agent，同时保留可追溯的出处。

来源：[Google DeepMind Blog](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)　`工具` `Agent`

### Requesty 统计：Claude 缓存过期重建占编码账单 23.1%

AI 网关 Requesty 分析自家 30 天编码 agent 流量：开发者暂停后缓存过期、重新写入，在 Claude 上占总账单的 23.1%，在 GPT 上为 9.3%；差别来自默认缓存时长，Claude 为 5 分钟，GPT 至少 30 分钟。他们测得最有效的办法是空闲时发送 max_tokens: 0 的保活请求，净省约 8% 到 9%。用 Claude 跑编码 agent 的团队值得查一下自己暂停之后的缓存写入开销。

来源：[requesty.ai](https://www.requesty.ai/blog/claude-5-minute-prompt-cache) · [HN 讨论](https://news.ycombinator.com/item?id=50717029)　`工具` `推理`

## ⚡ 快讯

- **Codex 0.173.0：hook 失败时可以阻止工具运行** Codex 0.173.0 的命令和 MCP 工具 hook 可设置 onFailure 为 block，PreToolUse 检查失败就不运行工具，并默认共享 MCP 连接。 [GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.173.0)
- **Claude Code v2.1.334：/code-review 支持文件夹级 REVIEW.md** Claude Code v2.1.334 让 /code-review 遵循改动所在目录上层的 REVIEW.md，并在模型超过 25 个时给 /model 加上搜索框。 [GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.334)
- **openai-agents-python v0.26.2 修复工具审批默认值变更的风险** v0.26.2 修复了修改工具审批默认值后，可能运行此前已被拒绝的工具调用的问题，改为保留逐次调用的审批决定。 [GitHub Releases](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2)
- **GoModel：用 Go 写的开源 AI 网关，对标 LiteLLM** GoModel 是 MIT 许可的 AI 网关，兼容 OpenAI 和 Anthropic API，支持限流、护栏和 MCP 代理，作者称 Docker 镜像 23 MB，LiteLLM 为 396 MB。 [GitHub](https://github.com/ENTERPILOT/GoModel/) · [gomodel.enterpilot.io](https://gomodel.enterpilot.io/) · [HN 讨论](https://news.ycombinator.com/item?id=50715415)
