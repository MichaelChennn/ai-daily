# 2026-12-12 · AI 晨报

## 今日要点

- OpenAI 发布 GPT-6.3 Astra，API 价格与 GPT-6.2 Astra 相同，新增持久模式和音视频理解；Codex 0.177.3 已把它设为默认模型。
- Anthropic 发文称 Claude 正越来越多地加快 AI 研究，并判断 2028 年底前 AI 在多数认知任务上远超最优秀人类的可能性大于一半。
- Cloudflare 开源编码 agent 安全审计 skill security-audit。

## 🔥 头条

### OpenAI 发布 GPT-6.3 Astra：新增持久模式和音视频理解

GPT-6.3 Astra 即日起在 ChatGPT 和 Codex 中向 Plus、Pro、Business、Edu、Enterprise 用户推出，API 模型名为 gpt-6.3-astra，每百万 token 价格与 GPT-6.2 Astra 相同（输入 $8、输出 $40）；新增的持久模式让模型在单个请求上独立工作数小时，Astra 也首次能直接感知动作和声音。Artificial Analysis 的 Intelligence Index 中它以 64 分排第二，仅次于 Claude Fable 5.2（65），但每个任务成本为 $6.13，对方是 $26.54。对开发者来说，同价升级、成本更低的旗舰模型值得在长任务和 agent 场景里重新对比选型。

来源：[OpenAI News](https://openai.com/index/introducing-gpt-6-3-astra) · [artificialanalysis.ai](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence) · [HN 讨论](https://news.ycombinator.com/item?id=50857431)　`模型` `产品` `Agent`

### Anthropic 研究：AI 能力加速可能延续，Claude 正在加快 AI 研究

Anthropic 发文建模 AI 能力加速的条件，称证据表明 Claude 正越来越多地加快 AI 研究，最新估计 AI 可能已让 Anthropic 的整体能力进展速度翻倍。作者的主观判断是，若不采取进一步放缓措施，到 2028 年底 AI 在多数认知任务上远超最优秀人类的可能性大于一半；Anthropic 也提到已推迟下一代前沿模型的预训练。对开发者而言，这是理解头部实验室节奏和政策取向的一手材料。

来源：[Anthropic Research](https://www.anthropic.com/research/acceleration-in-ai-capabilities)　`行业` `安全`

### Cloudflare 开源 security-audit：让编码 agent 做安全审计

security-audit 是一个编码 agent skill，可审计整个代码库、在 CI 中按审计结果审查每次改动，还提供隔离 agent 的六阶段流程在沙箱里复现发现；支持 OpenCode、Claude Code、Codex 和 Pi / oh-my-pi，MIT 许可。README 提醒默认审计不运行代码，发现只是强线索而非证明，中等规模仓库全量审计约 1-2.5 小时、$17-51。想在自家仓库和 CI 里加一道 AI 安全审查的团队可以直接试。

来源：[GitHub Trending](https://github.com/cloudflare/security-audit-skill)　`开源` `安全` `Agent`

## 🧠 模型

### ACE Music 发布本地推理版音乐生成模型 ACE Music v1 Flash

ACE Music v1 Flash 是专为本地推理训练的 ACE Music v1 版本，可根据描述和可选歌词生成最长 10 分钟、48 kHz 立体声的歌曲，支持 30 种语言演唱或纯音乐，也能先写 ABC 记谱的旋律与和弦再按修改生成。RTX 5090 上首段音频 4.4 s 出声，最低 8 GB 显存即可运行。想在本地做歌曲生成的开发者多了一个开放权重选择，注意权重采用社区许可。

来源：[Hugging Face Trending Models](https://huggingface.co/ACE-Music/ACE-Music-V1-Flash)　`模型` `语音`

### Ideogram 4.6 dev 推出 ComfyUI 版模型文件

Ideogram 在 Hugging Face 发布了为 ComfyUI 重新打包的 Ideogram 4.6 dev 模型文件，附带 qwen3vl_8b 文本编码器的 Magic Prompt LoRA。许可为 Ideogram 4.6 Non-Commercial：允许非商业使用，年收入低于 US$1M 的商业使用也允许，作为 API 或托管服务提供需另签协议。用 ComfyUI 做图像生成和编辑的开发者可以直接接入工作流，商用前先核对许可。

来源：[Hugging Face Trending Models](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)　`模型` `图像`

### Meta 发布 Grog3D：从无位姿图片生成完整场景网格

Grog3D 把一张或多张无位姿图片变成完整、可选带纹理的场景网格，用前馈重建器 VGGT-Ω 预测的点来约束 3D 生成器 TRELLIS.2。权重采用 FAIR Noncommercial Research License，本地运行命令行工具需要至少 48 GB 显存的 NVIDIA GPU。适合做 3D 重建和场景生成研究的开发者参考，商用受限。

来源：[Hugging Face Trending Models](https://huggingface.co/facebook/grog3d)　`模型` `多模态`

## 📄 论文

### Search-Engine Bench：编码 agent 能自己搭搜索引擎吗

论文提出 Search-Engine Bench，包含 47 个真实任务，覆盖搭建和优化搜索管线、训练骨干模型、开发 RAG 系统，并把公开验证数据上的开发与私有查询上的评测分开。结果显示编码 agent 多数情况下能交出可运行方案，但在任务适配、质量与延迟权衡、利用验证反馈和泛化到新查询上仍有明显短板。做检索系统的团队可以借此判断哪些环节适合交给 agent。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.16984)　`论文` `Agent` `代码`

### KTransformers-FineTune：用 10 GB 显存微调 671B MoE

KT-FT 把主机 CPU 当成协同计算单元而非被动内存池来做 MoE 微调，相比已有 offloading 系统获得 4.0x–16.1x 的微调吞吐，可在 10 GB 显存加主机 CPU 上以 BF16 微调 671B 参数的 DeepSeek 模型（2K 上下文）。代码已并入 KTransformers。想在本地私有数据上微调超大 MoE 的团队值得关注。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.13730)　`论文` `训练` `开源`

### SearchEvo：不改权重，自动进化搜索 agent 的 harness

SearchEvo 在练习任务上逐层诊断检索工具、证据记忆、循环控制和研究规划的失败，逐步改进搜索 agent 的 harness，底层模型保持冻结。在 25 个 DRACO 练习任务上进化出的 harness 把 Qwen3.5-9B 在 ResearchRubrics 测试集上的分数从 39.0 提到 54.9，Qwen3.8-27B 配 SearchEvo 也超过了用 DeepSeek-V4.1-Flash-1017 跑的六个基线 harness。说明在 agent 上投入 harness 工程，回报可能不亚于换更大的模型。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.15230)　`论文` `Agent`

### Qwen-SVG：用代码统一生成图像、文字和音频

Qwen-SVG 论文提出用完全由代码写成的共享表示来生成视觉、语言和音频：图像和视频用 SVG 的 path、渐变和 animateTransform 绘制与驱动。用代码做统一表示更明确、可解释，对做矢量图形、动画和多模态生成的开发者是值得收藏的思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.15631)　`论文` `多模态` `代码`

## 🛠 开源与工具

### Claude Code v2.1.346：macOS 沙箱可新建仓库，OTel 追踪更全

新版加入 sandbox.allowNewRepositories，开启后 macOS 沙箱里的命令可以在项目内克隆或创建 git 仓库；OpenTelemetry span 新增 error.type、请求设置和工具名，失败的轮次状态改为 error，需检查按状态计数的看板和告警。另修复了在 /compact 上按 Esc 后常忽略下一条消息等问题。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.346)　`工具` `代码` `Agent`

### hf-s3ream：把 S3 数据大规模拷进 Hugging Face Buckets

hf-s3ream 在 HF Jobs 上把 AWS S3 bucket 的数据拷进 Hugging Face Storage Bucket，最大测试中不到 6 小时拷完 11.7 million 个文件、超过 1,000 TiB，每 TiB 的 Jobs 费用不到 $1，代码以 Apache-2.0 开源。需要把大规模训练数据从 S3 迁到 Hugging Face 的团队可以直接用。

来源：[Hugging Face Blog](https://huggingface.co/blog/hf-s3ream)　`工具` `开源` `训练`

### Codex 0.177.3：GPT-6.3 Astra 成为默认模型

Codex 0.177.3 把 GPT-6.3 Astra 设为内置目录的默认模型，并可在 Amazon Bedrock 和 Google Vertex AI 上使用；同时在 Bedrock 和 Vertex AI 上隐藏不支持的选项。

来源：[GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.177.3)　`工具` `代码`

## ⚡ 快讯

- **Google DeepMind 用 CANOS-PST 和 CANOS-Switch 缓解电网拥堵** 在合成电网上，CANOS-PST 把线路过载减少 31%，与传统优化器相当但快 2–3 个数量级；上控制室前仍需领域专家评估。 [Google DeepMind Blog](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/)
- **Hugging Face：多 agent 交流何时有用** 实验发现，转发自己掌握的事实让 agent 团队在 HiddenBench 上达到 95.9%；但在所有 agent 信息相同时，辩论、共享黑板和协调者 agent 都不优于等 token 投票。 [Hugging Face Blog](https://huggingface.co/blog/training-swarms-part-2)
