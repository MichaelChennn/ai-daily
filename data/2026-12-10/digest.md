# 2026-12-10 · AI 晨报

## 今日要点

- Google AI Ultra 订阅者可在 Amp、OpenCode、Pi 等第三方编码 agent 里用 Gemini 4，试点为期 30 天。
- 英国 AISI 评测显示，开放权重的 Kimi K3.1 Pro 在网络靶场上与 Claude Mythos 5 表现相当。
- Claude API 推出 async tools，工具运行时 Claude 可以继续推进任务。

## 🔥 头条

### Google AI Ultra 订阅可在第三方编码 agent 里用 Gemini 4

Google 启动为期 30 天的试点：Google AI Ultra 个人订阅者获得一份独立的月度额度，可以在 Amp、fx from Vercel、Hermes Agent、omp、OpenClaw、OpenCode 和 Pi 里直接调用 Gemini 4 模型，不占用 Antigravity、Gemini app 和 AI Studio 的原有额度。额度用完后可以接入 Gemini API key 继续用；已经订阅 Ultra 的开发者可以在常用的开源 agent 里试 Gemini 4，不必另付 API 费用。

来源：[Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) · [HN 讨论](https://news.ycombinator.com/item?id=50830140)　`产品` `Agent` `代码`

### 英国 AISI：开放权重的 Kimi K3.1 Pro 网络攻防能力追平 Claude Mythos 5

英国 AI Security Institute 在三个新的网络靶场上测试，Moonshot AI 的 Kimi K3.1 Pro 在每个靶场上的表现都与 Claude Mythos 5 相当，是第一个达到这一能力水平的开放权重模型；它没有拒绝任何任务，成功攻破的运行平均约 $42 的 API 费用，两个模型都没有完成最难的靶场。AISI 引用英国 NCSC 的判断：今天的闭源前沿能力很可能在 2027 年出现在开放权重模型中，基础安全防护因此更加重要。

来源：[aisi.gov.uk](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · [HN 讨论](https://news.ycombinator.com/item?id=50826435)　`安全` `模型` `开源`

### Claude API 推出 async tools：等工具时 Claude 继续干活

Anthropic 推出 async tools，在 Messages API 中正式可用，Claude Managed Agents（公开测试）中也可开启：应用可以告诉 Claude 某个工具结果稍后再给，Claude 先去做别的事，比如等构建或测试跑完时继续推进任务。支持 Claude Opus 4.8 及更新的模型，现有工具定义无需改动，可以逐次调用决定哪些结果延后返回，适合工具耗时长的 agent。

来源：[Claude Blog](https://claude.com/resources/articles/async-tools)　`Agent` `工具` `产品`

### Weight Space Labs 发布 Theta：直接在模型权重上训练的基础模型

Theta 是一个 3B 参数的模型，训练数据不是文本或图像，而是从 Hugging Face 上 3.2M+ 个模型中筛出的 50,000 个开放权重网络；它把任意网络编码成紧凑的潜向量，再解码回可用的权重。官方展示了模型检索、压缩重建（ResNet-50 经 10 步潜空间优化后 ImageNet top-1 为 67.4%，原模型 76.3%）等能力，同时发布 Theta-200M 和 Theta-1B，为模型检索、溯源和权重空间研究提供了现成底座。

来源：[weightspacelabs.ai](https://weightspacelabs.ai/theta/) · [Hugging Face Trending Models](https://huggingface.co/weightspacelabs/theta-3B) · [HN 讨论](https://news.ycombinator.com/item?id=50823377)　`模型` `开源` `训练`

## 🧠 模型

### Nanbeige4.3-3B：3B 循环 Transformer agent 模型，512K 上下文

Nanbeige4.3-3B 基于 Nanbeige4.2-3B，采用 Looped Transformer 架构，非嵌入参数只有 3B，支持 524,288 tokens（512K）上下文，Apache-2.0 许可。作者称它在全部 41 个基准上超过所有 ≤4B 基线，还可用 enable_thinking=False 关闭思考以降低延迟，适合本地跑编码和工具调用 agent（成绩为自报）。

来源：[Hugging Face Trending Models](https://huggingface.co/Nanbeige/Nanbeige4.3-3B)　`模型` `开源` `Agent`

### Google 开放 Magenta RealTime 3：跟着现场音频实时伴奏

Magenta RealTime 3 是 Google 的开放音乐生成模型，面向实时、端侧的音乐伴奏：编码器读取用户输入的音频流，解码器输出同步的伴奏音频，核心是一个 2.3B 参数的流式编码器-解码器模型。代码为 Apache 2.0，权重为 Creative Commons Attribution 4.0 International，可用于互动音乐和现场演出类应用。

来源：[Hugging Face Trending Models](https://huggingface.co/google/magenta-realtime-3)　`模型` `语音` `开源`

### Ideogram 开放 4.6 dev 图像编辑模型权重

Ideogram 4.6 dev 是 9.3B 参数的图像编辑与生成模型，支持按文字指令局部编辑、直接渲染图中文字；fp8 或 nf4 量化后可以放进单张 24 GB GPU。代码为 Apache-2.0，权重许可允许非商业使用，以及年收入低于 US$1M 的公司商用，对外提供 API 需要另签协议，选型时要留意。

来源：[Hugging Face Trending Models](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)　`模型` `图像`

### Haru-122B-A10B-Preview：边听边说的全双工语音模型

higurashi-ai 发布的 Haru-122B-A10B-Preview 是全双工语音对话模型，可以同时听和说，由 Qwen3.5-122B-A10B（122B 总参数、10B 激活）继续预训练而来，每 133 ms 处理一帧用户音频。权重为 Apache License 2.0，另有 NVFP4 和 GGUF 版本，可以用来研究边听边说的语音交互。

来源：[Hugging Face Trending Models](https://huggingface.co/higurashi-ai/Haru-122B-A10B-Preview)　`语音` `模型` `开源`

## 📄 论文

### Sophon-Realtime v2：语音模型边想边说，先不说结论

论文把全双工语音模型拆成“主播 + 制片人”两个角色：单个 27B 模型在一张 GPU 上同时判断用户是否说完、私下推理并逐句开口，结论和数字要等推理支持后才说出口。在相同权重上，这一承诺策略把 Big Bench Audio 口语答案准确率从 83.1% 提到 97.6%，撤回率从 11.6% 降到 2.2%，首个声音只多 0.34 s；权重、代码和评测脚本以 Apache-2.0 开源。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.12517)　`论文` `语音` `推理`

### RSI-Exam 1.0：考 agent 能否把研究方法真正改进

RSI-Exam 1.0 包含六个领域的 80 个研究任务，agent 有最多 12 小时改进一个已能运行的方法，再由独立验证器在隐藏输入上只跑一次，检验改进能否泛化。在 19 个模型-harness 组合中，最强的 GPT-6.2 Astra with Codex 平均 48.7 分（满分 100），所有系统在隐藏输入上都掉分，Claude 模型掉得最少；评测 agent 自我改进时，这个“可见 vs 隐藏”的差距值得关注。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.12838)　`论文` `Agent`

### ZGCM-1.5-27B：完全开放地研究“刷榜”式后训练的得失

作者以 Qwen3.8-27B 为底座，把模型失败的案例转成新的可执行任务和环境，训练出 ZGCM-1.5-27B，覆盖软件工程、终端操作和专业工作流。论文的结论之一是更高的基准分可能以用户体验为代价：推理更长、工具调用冗余、上下文用完前交不出结果；模型权重、训练数据、环境和基础设施代码全部公开，可以直接复现后训练流程。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.09708)　`论文` `训练` `开源`

### Armil：让模型优化自己的推理栈，每一步都经过独立验证

Armil 让自托管的模型优化它自己运行的 kernel 和运行时，每个版本须先通过独立算子验证器 Aritheia 才会被采用。实验中 DeepSeek V4.1 Flash 在自己的多卡服务栈上迭代了 11 个版本，吞吐提升 10.17x，并保持 1M-token 上下文；论文同时展示了只看聚合指标会放过有数值错误的 kernel，对用 AI 优化推理基础设施的团队有直接参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.11567)　`论文` `推理` `硬件`

## 🛠 开源与工具

### Claude 上线 Explore：浏览、复用同事分享的 artifact

Claude 新增 Explore 页面（beta，网页和桌面端），Team 和 Enterprise 公司有自己的 Explore 页，可以直接使用同事分享的 artifact，或点“Make your own”得到私人副本再让 Claude 修改；另有任何人都能浏览的公开页面。Enterprise 默认关闭，公开页在 EU 和 UK 不可用，团队内部的小工具可以借此复用起来。

来源：[Claude Blog](https://claude.com/resources/articles/explore-artifacts) · [HN 讨论](https://news.ycombinator.com/item?id=50829443)　`产品` `工具`

### Claude Code v2.1.341：新增 customHeadersHelper

新版增加 customHeadersHelper 设置，可以用一条命令给模型请求加 HTTP 头，方便需要短期 token 的网关；同时修复了定时任务可能在多个会话中同时运行、大量大图导致压缩失败等问题。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.341)　`工具` `代码`

## ⚡ 快讯

- **Anthropic 使用政策新增条款：禁止用 Claude 研发破解密码学的方法** Dec 8, 2026 生效的新版使用政策禁止用其产品开发破解现实系统中广泛使用的密码学的新方法，但学习、讲解已发表研究和使用、实现密码学不受限制。 [anthropic.com](https://www.anthropic.com/legal/aup) · [bbc.com](https://www.bbc.com/news/articles/cmg46px4gee7o) · [HN 讨论](https://news.ycombinator.com/item?id=50819079)
- **OpenAI 公布 ChatGPT 与 Codex 单次查询的用电和用水** 按真实请求和数据中心记录估算，ChatGPT 和 Codex 单次查询用电中位数 0.33 Wh、平均 2.9 Wh，样本覆盖略多于四分之一的推理算力。 [OpenAI News](https://openai.com/index/how-much-water-and-electricity-does-ai-use) · [HN 讨论](https://news.ycombinator.com/item?id=50828791)
- **context-mode：把工具输出挡在编码 agent 上下文之外** 本地免费插件，用沙箱和 SQLite FTS5 搜索替代把工具输出直接塞进上下文，称上下文字节减少 99%，支持 Claude Code、Codex、Gemini CLI 等 agent。 [GitHub Trending](https://github.com/mksglu/context-mode)
- **AmphionLive 开源全双工语音 agent，附 55.8k 小时数据** AmphionLive 开源 1.7B、4B、9B 三个模型、55.8k 小时的 EmiliaDuplex 对话数据和 agent harness，可接入 Claude Code 和 Codex CLI，说话、听和调用工具可以同时进行。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.13684)
