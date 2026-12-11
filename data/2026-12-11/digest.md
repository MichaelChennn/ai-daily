# 2026-12-11 · AI 晨报

## 今日要点

- Google 发布 Gemini Transcribe 1，单次请求可转写 8 小时音频，支持 93 种语言。
- Claude Duet 结束研究预览，向 150 多个国家的 Pro、Max、Ultra 和 Team 用户开放；Anthropic 同时上调了对未对齐风险和 AI R&D 自动化风险的评估。
- Zyphra 开源扩散语言模型 ZAYA1.5-8B-Diffusion，SWE-bench Verified 61.1%，解码最高快 2.1 倍。

## 🔥 头条

### Google 发布语音转写模型 Gemini Transcribe 1

Gemini Transcribe 1 面向批量转写，单次可处理最长 8 小时音频，带词级时间戳，支持 93 种语言，可传入最多 1,000 个自定义术语；处理速度比 Gemini 3.5 Transcribe 快约 30%，Artificial Analysis 非流式 WER 为 2.2%。同时发布的流式版 Gemini Transcribe Live 1 支持 88 种语言。两者已可通过 Gemini API 和 Google AI Studio 使用，做会议纪要、字幕和客服质检的开发者可以直接替换现有转写方案试试。

来源：[blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) · [Google DeepMind Blog](https://deepmind.google/blog/accurate-robust-transcription-for-real-world-audio/)　`语音` `模型` `产品`

### Claude Duet 结束研究预览，取消候补名单

Anthropic 的主动式工作 agent Claude Duet 已在 150 多个国家向 Pro、Max、Ultra 和 Team 用户开放，默认运行在 Claude Opus 5.5 上，可接入 Claude Marketplace 中 15,000 多个连接器和插件。新版在处理邮件、日历和文档类工作前的确认次数减少约三分之一，还能从应用里启动 Claude Code 会话并给它们发消息。对开发者来说，它可以把日常协调工作和 Claude Code 任务串到一个入口里。

来源：[Claude Blog](https://claude.com/resources/articles/claude-duet-waitlist-lifted)　`Agent` `产品`

### GitLab 19.2 起在每个 issue 页面嵌入隐藏的 AI 指令

一位自托管用户发现，GitLab 19.2+ 的每个 work item 页面都含有一个 gl-hidden 的隐藏块，指示 AI agent 读取仓库文件并把 glab CLI 当作“required tooling”，链接指向 gitlab.com 上的安装说明；管理员无法关闭。作者认为这等于让第三方内容进入所有实例上 agent 的上下文，GitLab 已提交 MR 修改措辞，作者仍在争取实例级开关。用 agent 处理 GitLab issue 的团队应检查 agent 是否会执行页面里的隐藏指令。

来源：[blog.dera.page](https://blog.dera.page/posts/gitlab-pushes-a-prompt-injection-to-every-instance/)　`安全` `Agent`

### Anthropic 上调未对齐与 AI R&D 自动化风险评估

Anthropic 更新了八月发布的风险报告：来自未对齐的灾难性风险仍为“low”，但比八月有所上升；自动化 AI R&D 的风险从“low”改为“uncertain”。Anthropic 称目前没有任何前沿模型开发者的安全措施足以阻止最强的攻击者窃取模型权重，并已把下一代前沿模型的预训练推迟到一月。这是头部实验室少见的公开上调风险判断，可能影响后续模型的发布节奏。

来源：[Anthropic News](https://www.anthropic.com/news/risk-report-updates)　`安全` `行业`

## 🧠 模型

### Zyphra 开源扩散语言模型 ZAYA1.5-8B-Diffusion

ZAYA1.5-8B-Diffusion 是 8.8B 总参数、1.3B 激活的自推测扩散语言模型，同一套权重用掩码扩散起草、再自回归校验，输出分布与自回归解码相同，速度最高快 2.1 倍。它在 SWE-bench Verified 上得到 61.1%，以 Apache 2.0 开源，vLLM 首日支持。适合需要在本地或作为子 agent 跑快速编码任务的场景。

来源：[zyphra.com](https://www.zyphra.com/our-work/zaya1.5-8b-diffusion)　`模型` `开源` `代码`

### 腾讯开源全模态向量模型 WeMM-Embedding-Omni

WeChat Vision 发布 WeMM-Embedding-Omni 系列，把文本、图像、视觉文档、音频和视频映射到同一个向量空间，规模从 0.9B 到 35B-A3B，均支持 Matryoshka embeddings。35B-A3B 在 MMEB-v3 上得到 65.4，权重和代码已开放。做跨模态检索、音视频 RAG 的开发者可以直接拿来替换单模态 embedding。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.15097) · [Tencent/WeMM-Embedding](https://github.com/Tencent/WeMM-Embedding)　`模型` `开源` `多模态`

### Apple 开源蛋白质共折叠模型 SimpleFold2

SimpleFold2 是用流匹配做生物分子共折叠的模型，只用通用 transformer 构建，不用 pair representations、triangle updates 等 AlphaFold 式模块；可在 GPU 上用 PyTorch 运行，也能在 Apple silicon 上原生用 MLX 运行，提供 3B 到 155M 多个尺寸。用通用架构就能做结构预测，让在 Mac 上本地跑折叠实验变得可行。

来源：[GitHub](https://github.com/apple-aiml-research/ml-simplefold)　`模型` `开源`

### DeepMind 发布 AlphaFold Kinome，预测细胞内激酶信号

AlphaFold Kinome 基于 AlphaFold 3，预测哪些激酶会给蛋白质的特定位点加磷酸；在测试位点上，已知激酶通常排在前 12 名，湿实验肽筛选为前 33 名。DeepMind 与 EMBL-EBI 在 AlphaFold Database 中发布了覆盖六个物种、超过 150 million 条预测。对做生物信息和药物研发的团队，这是可直接查询的新数据源。

来源：[Google DeepMind Blog](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)　`模型` `行业`

### Phonon TTS 扩展到 15 种语言，每个模型约 40M 参数

Phonon TTS 新增十种语言，合计 15 种；每种语言一个约 40M 参数的模型，可在手机、笔记本或浏览器里用 CPU 运行，采用 CC BY-NC 4.0 许可。需要离线、端侧语音合成的非商业项目可以直接试用。

来源：[Hugging Face Blog](https://huggingface.co/blog/phonon-15-languages)　`语音` `模型` `开源`

### Ai2 披露下一代 Olmo：用 Cloud TPU 训练的混合专家模型

Ai2 与 Google Cloud 合作，用 3,072 块 Cloud TPU v4 训练下一版 Olmo：72.6 billion 总参数、每 token 激活 4.1 billion 的混合专家模型。初步评测与 Olmo 3 32B 持平或更好，训练算力少约 70%，计划 2027 年初发布。完全开放的模型线又多一个高效 MoE 选项，值得关注后续权重和训练配方。

来源：[Ai2](https://allenai.org/blog/google-cloud-neurips) · [Hugging Face Blog](https://huggingface.co/blog/allenai/google-cloud-neurips)　`模型` `开源` `训练`

## 📄 论文

### KlingAI 提出 CausalViT：百万 token 级因果视觉编码器

CausalViT 用帧内双向、跨帧严格因果的混合骨干，在固定大小的历史状态下扩展到数百万视觉 token；配套的 PatchSelector 可去掉 60%-75% 的视觉 token，在 256K 上下文下带来 2.23x 的 LLM prefill 加速。对做长视频理解和实时视频流 agent 的开发者，是可直接替换的视觉骨干方向。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.11463)　`论文` `多模态` `视频`

### Spec2Repo：从行为规格从零生成整个仓库的编码 agent 评测

Spec2Repo 给编码 agent 一份行为规格和空工作区，在五种编程语言的 150 个任务上评测，用 16,597 个测试用例只通过公开接口检查正确性。最好的模型通过了 73.2% 的 capability，但只完整解决了 8.7% 的问题，失误多集中在组件之间的交接处。说明“从零写项目”仍是 agent 的明显短板。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.13254)　`论文` `代码` `Agent`

## 🛠 开源与工具

### MiniMax 开源编码 agent harness MiniMax Code

MiniMax Code 是 MIT 许可的开源编码 agent harness 和本地运行时，可用 MiniMax 账号或自带 OpenAI、Anthropic、Google Gemini 协议的 API key。配套技术报告称，它以少 57% 的 token 达到 Claude Code 的前沿质量。想压低 agent 编码成本的团队可以拿自己的任务对比一下。

来源：[GitHub Trending](https://github.com/MiniMax-AI/minimax-code) · [Hugging Face Daily Papers](https://huggingface.co/papers/2612.13801)　`工具` `开源` `代码`

### Claude Code v2.1.345：可恢复中断的 workflow

新版可以在 /workflows 里按 p 恢复失败或被停止的 workflow，已完成的 agent 不会重跑；新增托管设置 permissions.webFetchAllowRulesSkipAsk，让允许的网站免确认抓取；OpenTelemetry 增加了每次请求的成本和 context window 大小。长任务中断后不必从头再来。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.345)　`工具` `代码` `Agent`

### LangChain 1.6.0 加入原生工具搜索

langchain 1.6.0 新增原生 tool search 模式和客户端 tool search middleware，支持 embedding 检索、按用户添加可搜索工具，ModelFallbackMiddleware 也加了 fallback on 选项。工具很多的 agent 可以按需检索工具，而不是把全部定义塞进上下文。

来源：[GitHub Releases](https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.6.0)　`工具` `Agent`

## ⚡ 快讯

- **NVIDIA 汇总 Nemotron 训练数据：72 个数据集公开** NVIDIA 称 Nemotron 3 和 3.5 的七个模型所用训练数据中，有 72 个 Hugging Face 数据集公开，但只是全部训练数据的一个子集。 [Hugging Face Blog](https://huggingface.co/blog/nvidia/open-data-behind-nemotron-models)
- **OpenAI 推出冷冻电镜评测 CryoAnalysisBench** OpenAI 与 Ligo Biosciences 构建了含 100 个任务的 CryoAnalysisBench，GPT-6.2 Astra 不依赖 RELION 或 Coot 等专用软件，在部分较简单的分子结构上达到专家水平。 [OpenAI News](https://openai.com/index/reconstructing-molecular-structures-with-ai)
- **Qwen-SVG：用 SVG 代码统一生成图像、文字和音频** Qwen 团队的 Qwen-SVG 把视觉、语言和音频都表示为代码来生成，图像和动画用 SVG 元素绘制，音频编码后由 JavaScript 解码器还原。 [GitHub](https://github.com/QwenLM/Qwen-SVG)
