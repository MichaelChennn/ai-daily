# 2026-12-25 · AI 晨报

## 今日要点

- 黄仁勋在 No Priors 播客中表示，英伟达将成为一家前沿 AI 模型公司。
- 腾讯发布总参数 220B、每 token 激活 12B 的 Hy4.1 flash；WebsiteBench 显示 8 个前沿模型复刻网站的总体通过率只有 7.3% 到 26.1%。

## 🔥 头条

### 黄仁勋：英伟达将成为前沿 AI 模型公司

据 Vector Wire 报道，黄仁勋在 No Priors 播客中说英伟达将成为前沿 AI 模型公司，称其在物理 AI、机器人、生物等领域已处前沿，语言领域仍在追赶。他还表示，对存在最终用途疑问的芯片将改为出租而非出售。英伟达把自研模型摆到台前，开发者可以留意它各条开放模型线的后续发布。

来源：[vectorwire.ai](https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda)　`行业` `模型`

### 腾讯发布 Hy4.1 flash：220B 总参、12B 激活的多模态 MoE

腾讯在 Hugging Face 发布 Hy4.1 flash，模型卡称其总参数 220B（含 64B Engram 参数），每 token 激活 12B，支持文本和图像输入、最长 1M tokens 上下文，在 OSWorld 2.1 上任务成功率 74.9%。模型卡称它适合网页导航、填表、整理文件等日常电脑操作任务；许可为 Tencent Hy License，商用前需核对条款。

来源：[Hugging Face Trending Models](https://huggingface.co/tencent/Hy4.1-flash)　`模型` `多模态` `Agent`

### WebsiteBench：最强模型只通过 26.1% 的网站复刻测试

WebsiteBench 让 agent 用 16 小时通过浏览器探索 70 个全栈网站并做出离线复刻，用 46,916 个隐藏测试评分；8 个前沿模型总体通过率在 7.3% 到 26.1% 之间。表现最好的 Claude Opus 5.5 单页响应测试通过 71.2%，交互流程只有 21.8%。这说明 agent 写代码的短板在有状态的多步交互，评估网页类 agent 时值得用它补上这一块。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.39766)　`论文` `Agent` `代码`

## 🧠 模型

### Telegram 开源端侧语音识别 TinyASR，覆盖 75 种语言

TinyASR 是一套 Rust 语音识别库和 INT4 量化模型，每个模型约 ~30–38 MiB，覆盖 75 种语言及书写变体，可在手机、桌面和浏览器（WebAssembly）运行，在 M5 Pro 上约 120× 实时。想在本地或网页里做离线转写可以直接试；许可是 GPL v3.0 or later，集成进闭源应用前要想清楚。

来源：[Hugging Face Trending Models](https://huggingface.co/TelegramMessenger/TinyASR)　`语音` `开源` `模型`

## 📄 论文

### Agent-Venus：兼顾能力与安全的开放权重 MoE agent

论文推出 Agent-Venus-125BA6B（6B 激活）和 Agent-Venus-35BA3B（3B 激活）两款开放权重 MoE agent 模型，支持 256K 多模态上下文。作者称 125BA6B 在 20 项能力基准中的 18 项上超过所有对比基线，两款模型在 10 项 agent 行为安全综合指标上都领先。想用小激活参数部署、又在意越权和误操作的 agent 团队可以参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.39625)　`论文` `Agent` `安全`

### Memor：一份 6B 场景记忆服务多种 3D 任务

Memor 只用位姿和几何预训练得到一份场景记忆，各任务用自己的查询读取；6B 参数时是离线和在线下最准确的前馈重建模型，不做 bundle adjustment 也能在最多 2,048 个视角上匹配或超过 SfM。冻结骨干、只训练任务解码器即可做 4D 跟踪、3D 语言定位和导航，作者表示将发布模型、基准和训练配方。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.38632)　`论文` `多模态`

### MemoraX W1：基于 Qwen3.5-9B 的专用记忆写入模型

论文推出 MemoraX-Text-Writer-1.0 (MemoraX W1)，在 Qwen3.5-9B 上先 SFT 再两阶段 RL，专门从交互历史中提取结构化记忆。其中 Efficient Writer 相比 Quality Writer 记忆 token 减少 52.1%，离线 QA 平均下降 3.13 分。做长期记忆 agent 时，用小模型专职写记忆、在质量和成本之间取舍，是一个可参考的做法。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.37536)　`论文` `Agent` `训练`

### OneFlow：一次前向生成流式机器人策略的动作

OneFlow 不靠削减计算提速，而是在单次前向中并行对多个时间步去噪，把顺序去噪分摊到连续的重规划步骤里，可用于任何预训练的流式机器人策略。对受去噪延迟拖累闭环响应的机器人团队，这是另一条提速路线。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.37079)　`论文` `推理`

## 🛠 开源与工具

### Ollama v0.40.26：改进 Muse Glimmer 工具调用和 Claude Code 缓存

新版让 Muse Glimmer 1.0 和 1.5 的工具调用更可靠；MLX 运行时在客户端编辑回复后仍保留 prompt cache，Claude Code 响应更快；OpenAI 兼容的 Responses API 流式输出长回复也更快。本地跑 agent 的用户值得升级。

来源：[GitHub Releases](https://github.com/ollama/ollama/releases/tag/v0.40.26)　`工具` `推理`

## ⚡ 快讯

- **OpenAI 展示用 Voyager 模型制作可编辑动画** OpenAI 通过 Voyager 计划向部分公司和研究机构提前开放其最先进的模型，首批模型之一能写代码并操作专业 3D 工具生成角色、场景和镜头，每个元素都可单独编辑。 [OpenAI News](https://openai.com/index/animating-worlds)
