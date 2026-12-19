# 2026-12-19 · AI 晨报

## 今日要点

- Google 发布 Gemini Helium，定价每百万输入 token $1.50、输出 $7.50，已在 Gemini API 上线；OpenAI 推出支持全双工视频的语音模型 GPT-Live-1.2，同步开放 API。
- Anthropic 开源研究预览语言 Rattle，主打从源码到可执行字节的端到端验证；同时宣布从下一代 Opus 模型起屏蔽预训练研究。
- 开放权重方面，Meta Superintelligence Labs 发布面向本地部署的 Muse Glimmer 1.5，Perplexity 发布 321B MoE 研究 agent 模型 Hydra 1 Flash。

## 🔥 头条

### Google 发布 Gemini Helium：更省 token 的高吞吐模型

Google 推出 Gemini Helium，默认思考档位下达到 Gemini Hydrogen 的最高智能分，输出 token 少 40% 以上；在 Artificial Analysis Intelligence Index v5.1 上 xhigh 档得 55 分。定价每百万输入 token $1.50、输出 $7.50，上下文 1 million token，已在 Gemini API、Google AI Studio 和 Google Antigravity 上线。对开发者来说，这是高并发场景下替换 Hydrogen、压低成本的直接选项。

来源：[blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [docs.cloud.google.com](https://docs.cloud.google.com/gemini/platform/models/gemini/helium) · [HN 讨论](https://news.ycombinator.com/item?id=50953587)　`模型` `产品`

### OpenAI 发布 GPT-Live-1.2，语音模型支持全双工视频

GPT-Live-1.2 能同时听、说、看，成为 ChatGPT 付费用户的默认语音模型，免费和 Go 用户默认使用 GPT-Live-1.2 Quip。开发者可在 OpenAI API 中使用它的全双工视频能力，新增 speech_eagerness 参数控制回应速度，API 语音总数增至 40 种。适合做能看屏幕、看摄像头的实时语音 agent。

来源：[OpenAI News](https://openai.com/index/introducing-gpt-live-1-2) · [HN 讨论](https://news.ycombinator.com/item?id=50953208)　`模型` `语音` `多模态`

### Anthropic 开源 Rattle：可端到端验证的类 Rust 语言

Rattle 是 Anthropic 以 Apache License 2.0 发布的研究预览语言，类 Rust、依赖类型，目标是把程序验证一直做到目标处理器上运行的可执行字节；它的目标是 debug 构建比 Rust 快 10x，并带有经过验证、可与 LLVM O3 竞争的 O3 后端。README 明确说它未经安全审计、不再维护、不接受贡献；另有开发者在其已验证的解析器中找到三个拒绝合法程序的 bug，原因在规格本身。适合关注形式化验证与 AI 写代码可靠性的开发者研究，不宜用于生产。

来源：[GitHub](https://github.com/anthropics/rattle) · [modulovalue.com](https://modulovalue.com/blog/bugs-in-a-verified-parser/) · [HN 讨论](https://news.ycombinator.com/item?id=50953345)　`开源` `代码` `工具`

### Anthropic 将从下一代 Opus 起屏蔽预训练研究

Anthropic 宣布，从下一代 Opus 模型起屏蔽用 Claude 做 LLM 预训练研究，屏蔽对用户可见，被屏蔽的工作可改用更早的 Claude 模型，API 开发者可选择开启这一回退。非 LLM 的机器学习工作（如金融模型、推荐系统、反欺诈）不在目标内，但官方承认可能误伤。Anthropic 还表示下一次大规模预训练推迟至少六周，并在测试新前沿模型用于能力研究前的 14 天等待期；做 LLM 训练相关工作的团队需要预期这类限制。

来源：[Anthropic News](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [HN 讨论](https://news.ycombinator.com/item?id=50960304)　`安全` `行业`

## 🧠 模型

### Meta 发布 Muse Glimmer 1.5 开放权重，面向本地 agent 与编码

Meta Superintelligence Labs 发布 Muse Glimmer 1.5，一个带感知编码器的 30-billion-parameter 模型，面向 agentic workflows 和编码，强调高效本地部署。所有产物以 Apache 2.0 发布，除 BF16 全精度权重外还有 INT4 和 NVFP4 两种 4-bit 量化权重。宽松许可加本地部署定位，适合想在自有硬件上跑多模态编码 agent 的团队。

来源：[Hugging Face Trending Models](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)　`模型` `开源` `Agent`

### Perplexity 开放 Hydra 1 Flash：多 agent 网络研究模型

Hydra 1 Flash 是 321B 参数的 MoE 模型（288 个专家中每 token 激活 8 个），从 GLM-5.3-Flash 用强化学习后训练，用于单 agent 和多 agent 网络研究，许可证为 MIT。在 Legal Research Bench v2 上得 55.77%（每任务 $0.09），基座为 47.60%（$0.23）。权重为 FP8-GPTQ 格式，目前没有推理服务商部署，需要自行用 vLLM 或 SGLang 等引擎托管。

来源：[Hugging Face Trending Models](https://huggingface.co/perplexity-ai/hydra-1-flash)　`模型` `开源` `Agent`

### Hugging Face 发布 SmolSwarm-9B：为多 agent 协作训练的小模型

SmolSwarm-9B 是一个开放的 9B 模型，训练目标是在多 agent swarm 中当队友，基于 Qwen3.5-9B 微调。在 AoPS-400 上，四个 SmolSwarm-9B agent 的团队得分 76.0%，四个基座 agent 为 67.7%。想用小模型搭建协作式 agent 的开发者可以直接拿来试。

来源：[Hugging Face Trending Models](https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B)　`模型` `开源` `Agent`

### Hugging Face 为 Qwen4-35B-A3B 训练 Pi 编码 agent 适配器

Hugging Face 发布 Qwen4-35B-A3B-pi-adapted，一个 LoRA 适配器覆盖 Pi 编码 agent 的三档推理强度，并公开了基于 TRL AsyncGRPOTrainer 的训练配方。在 SWE-bench Pro Hard 上，适配器在 high 档每次成功尝试的输出 token 比基座在 low 档少 21%，high 档两者解决率均为 69.3%。本地跑编码 agent 的用户可以用它在不降准确率的前提下省 token。

来源：[Hugging Face Blog](https://huggingface.co/blog/qwen4-harness-adapters)　`模型` `代码` `训练`

## 📄 论文

### AASIST4：泛化更强的语音深度伪造检测器

AASIST4 用 W2V-BERT 2.0 前端加加深的 AASIST 图后端，在 40 多种语言、26,000 小时数据上训练；在 15 个公开测试集上合并 EER 为 4.05%，比最好的已发布检测器（16.3%）低四倍。作者同时发布模型、代码和 Speech Anti-Spoofing Arena 排行榜。做语音产品反欺诈的开发者有了可直接评估的开源基线。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.23279)　`论文` `语音` `安全`

### ARC-AGI-3D：物理 3D 环境里的抽象目标执行基准

ARC-AGI-3D 包含 12 个场景、五个领域、48 个任务，每个任务配标准和抽象两种指令。在 High-Level 评测中，最好的 agent 解出 45.8% 的变体，人类为 88.1%；紧急情况几乎无解（4/240）。说明当前 agent 在具身规划和意外处理上仍有明显差距。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.28817)　`论文` `Agent` `多模态`

## 🛠 开源与工具

### Claude Code v2.1.353：MCP 服务器提供的 Skills 正式可用

这一版让 MCP 服务器提供的 Skills 进入正式可用，claude -p --output-format json 会带上后台工作触发的更早轮次结果，并新增 ctrl+x d 拒绝被拦截的站点或命令。还加入了 Claude Opus 4.1 的退役提醒：它将于 January 8, 2027 在 Bedrock 退役。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.353)　`工具` `代码` `Agent`

### openai-agents-python v0.28.0 加入 A2A 客户端

OpenAI Agents SDK 的 Python 版 v0.28.0 新增可选的类型化 A2A 客户端、VoicePipeline 的语音合成限制，以及本地 MCP 工具调用的按 agent 审批和 Streamable HTTP 会话过期后的可选续期。用这个 SDK 做多 agent 互通的开发者可以升级试用。

来源：[GitHub Releases](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0)　`工具` `Agent`

### Ollama v0.40.24 支持 Ai2 浏览器 agent 模型 MolmoWeb2

Ollama 现在可本地运行 Ai2 的 MolmoWeb2，这是一组通过读取截图在网站上完成任务的开放浏览器 agent，有 2B、4B、9B 和 27B 四种尺寸，需配合 Ai2 的 Chrome 扩展使用。这一版还改进了 OpenAI 兼容 API 的工具调用可靠性，并修复了 Apple silicon 上带草稿模型加载 Qwen4 时的崩溃。

来源：[GitHub Releases](https://github.com/ollama/ollama/releases/tag/v0.40.24)　`工具` `Agent` `开源`

## ⚡ 快讯

- **OpenAI 研究：研究员常说不清 Codex 替自己做了哪些实验设计决策** OpenAI 统计发现，研究员回答关于自己 Codex 会话决策的问题时 43% 的时候不确定，作答题目仅 45% 答对，Codex 在最终回答里披露了不到一半的决策。 [OpenAI News](https://openai.com/index/human-oversight-of-ai-research)
- **Google 用多 agent 系统 Cogentic 推进多个数学难题** Google Research 介绍基于 Gemini 的多 agent 系统 Cogentic 在数论、博弈论、组合学等方向的新证明，结果经人类专家核验或在 Lean 4 中机器验证。 [Google Research](https://research.google/blog/mathematical-proof-discovery-with-gemini/)
- **Hamel Husain：别直接相信公开 AI 基准，先读 trace** 文章列举多个公开基准的评分和题目缺陷，建议在信任一个基准前至少花一小时读几条 agent trace，再建立自己的任务评测。 [hamel.dev](https://hamel.dev/blog/posts/benchmarks/)
