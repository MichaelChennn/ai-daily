# 2026-12-03 · AI 晨报

## 今日要点

- Google 发布实时语音模型 Gemini 4 Live 和 Gemini 4 Live Translate，Gemini Live API 和 Google AI Studio 同步推出。
- Z.ai 的 GLM-5.4 在 Mistral Cloud 上线；Ai2 开源 MolmoWeb 2 网页 Agent，公开权重和训练数据。

## 🔥 头条

### Google 发布 Gemini 4 Live 和 Gemini 4 Live Translate

Gemini 4 Live 是实时语音模型，首个音频的等待时间比 Gemini 3.8 Live 缩短 3x 以上，初始延迟 0.39 秒，可调思考等级，Tau Voice v2 得分 79.6%；Gemini 4 Live Translate 支持 70 多种语言的实时语音翻译。两个模型正在 Google AI Studio 和 Gemini Live API 推出，开发者还能用 2,000 多个预设音色，做语音客服、实时翻译类应用可以直接评估。

来源：[blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) · [HN 讨论](https://news.ycombinator.com/item?id=50732125)　`模型` `语音` `产品`

### Z.ai 的 GLM-5.4 上线 Mistral Cloud：Loop Transformer 架构，1M 上下文

Mistral Cloud 首日上架 Z.ai 的旗舰编码和 Agent 模型 GLM-5.4，它是 Z.ai 第一个基于 Loop Transformer 架构的模型，把 GLM-5 基座的 28 层重复使用两轮，在同样规模下加深推理；支持图片输入、最长 1M token 输入和 128K 输出。模型 ID 为 zai-glm-5-4，走 EU 区域端点，价格与 GLM-5.3 相同（输入 $1.4、输出 $4.4 每百万 token），已在用 GLM-5.3 的团队可以直接切换。

来源：[Mistral AI News](https://mistral.ai/news/glm-5-4/)　`模型` `代码` `Agent`

### Ai2 开源 MolmoWeb 2：用强化学习训练的视觉网页 Agent

Ai2 发布 MolmoWeb 2，基于 Qwen3.5，从 4B 到 27B 共三个尺寸，公开模型权重和训练数据。27B 版本在 Online-Mind2Web 上的任务成功率从监督微调后的 64.8% 提升到 RL 后的 75.3%，在 Odysseys 上完美完成 46.0% 的任务，高于 Claude Opus 4.6 报告的 44.5%。想自建浏览器 Agent 的开发者可以拿它做起点，按自己的网站和流程继续训练。

来源：[Ai2](https://allenai.org/blog/molmoweb2) · [Hugging Face Blog](https://huggingface.co/blog/allenai/molmoweb2)　`开源` `Agent` `多模态`

## 🧠 模型

### Lumine Research 开源游戏 Agent Lumine2

Lumine2 基于 Qwen3.5-9B，看屏幕、用键盘鼠标操作玩游戏，自主通关了 Cyberpunk 2077 主线（23.7 h），在 35 个评测游戏上都取得了数小时的进展，其中 14 个训练时没见过。它能和游戏一起在单张 RTX 5090 上实时运行，权重采用 Apache License 2.0，适合做游戏测试和长时程电脑操作 Agent 的研究。

来源：[Hugging Face Trending Models](https://huggingface.co/LumineResearch/Lumine2)　`模型` `开源` `Agent`

### Subquadratic 的 SubQ Savant：4M 上下文 API

SubQ Savant 是 Subquadratic 的长上下文模型，上下文窗口 4M，使用自研的 Subquadratic Sparse Attention（SSA），API 定价为输入 $0.10、输出 $0.50 每百万 token。需要一次性读入整个代码库或大批文档的场景可以拿它和现有长上下文模型对比，基准成绩为厂商自报。

来源：[subq.ai](https://subq.ai/) · [HN 讨论](https://news.ycombinator.com/item?id=50731233)　`模型` `产品`

## 📄 论文

### Freehand：少替模型做决定的 Agent harness 反而更强

Microsoft Research 提出 Freehand，只给模型一个 shell、它自己的记忆和一个计量器，其余全由模型决定。在全部 11 个设置中，它都超过 Codex、Claude Code 和 Gemini CLI 这些模型自家的 harness，平均高 5.1 分、成本低 49%；但换成较弱的模型时，自家 harness 又重新胜出。给前沿模型写 Agent 框架时，这是减少预设流程、超时和压缩策略的一个参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.02442)　`论文` `Agent`

### LegoReview：用 PR 历史生成可验证的代码审查训练数据

LegoReview 从 556k 个已合并 PR 中重建审查任务，用后续讨论和改动判断哪些审查意见被采纳，得到 168k 个审查任务和 60k 条验证过的轨迹。用 60k 条轨迹微调 Qwen3.5-35B-A3B-Base，LegoReview-Bench 的 F1 从 5.7 升到 56.1；和审查数据联合训练后，SWE-bench Pro V2 Hard 从 62.8% 升到 70.6%。作者称代码、数据和模型都已开源。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.00862)　`论文` `代码` `训练`

### EvalOpt：用人类反馈迭代优化开放式任务的评估器

EvalOpt 在不改动基础模型权重的前提下，从人类偏好反馈中不断改写评估器。在 19 个领域上，它的留出集成对判断准确率为 69.6%，比最强基线 GEPA 高 5.5 个百分点。需要给开放式生成任务搭 LLM 评审的团队，可以参考它挖掘分歧样本的做法。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.02431)　`论文` `训练`

## 🛠 开源与工具

### Claude Code v2.1.335：终端里添加远程 MCP connector，新增 Interrupt hook

新版加入 claude mcp add --web，可在终端里把远程 MCP 服务器添加为 claude.ai connector（付费计划）；新增 /claude-api harness-audit，查找为旧模型写的 Agent harness 代码并以 diff 形式给出修改建议；还加了在 turn 被中断时触发的 Interrupt hook 事件，云端会话也能加载仓库 .claude/skills 里的插件。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.335)　`工具` `代码` `Agent`

### Bret Taylor 发布 Truss：面向 Agent 编写代码的编程语言原型

Truss 假设代码由 AI Agent 而不是人来写，以 contract 为基本单元，声明数据结构、函数和需要形式化验证的行为，实现附带可快速检查的证明文件。作者明确说它只是原型，采用 Apache-2.0 许可，可以当作“为 Agent 设计语言”的一个具体样本来看。

来源：[GitHub](https://github.com/finiteloop/truss) · [HN 讨论](https://news.ycombinator.com/item?id=50733838)　`工具` `代码` `Agent`

### Voice Code Bench 加入 Open ASR Leaderboard：考语音识别能否转对关键值

Besimple 的 Voice Code Bench 包含 300 段人工录制的英文工作场景音频和 1,482 个标注值（命令行参数、文件路径、电话号码等），排行榜在 WER 之外报告 Entity Match。Whisper large-v3 和 Parakeet TDT 0.6B v3 的 WER 都在 10% 左右，Entity Match 却分别是 87.31% 和 78.81%；语音输入要触发操作的应用，选型时应该看这项指标。

来源：[Hugging Face Blog](https://huggingface.co/blog/voice-code-bench)　`语音` `工具`

## ⚡ 快讯

- **OpenAI 把 dots 开放给全球 ChatGPT Plus 用户** OpenAI 的主动式助手 dots 现已面向全球 ChatGPT Plus 开放，并扩展到 EEA、英国和瑞士的各个计划。 [OpenAI News](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt)
- **Anthropic 调研约 2,000 名 Claude 用户：用法比用量更关乎幸福感** Anthropic 发现，有意识地使用 AI 与各项幸福感指标正相关（自我认知 r = 0.36 最强），而 Claude.ai 使用量几乎无关，结论为相关而非因果。 [Anthropic Research](https://www.anthropic.com/research/wellbeing-ai-use)
- **Amazon、Anthropic、OpenAI 等联合声明支持迁移到后量子密码** Amazon、Anthropic、Apple、Cloudflare、Google、Microsoft、OpenAI 和 Oracle 联合声明，支持美国政府关于尽快迁移到 NIST 后量子密码（PQC）标准算法的指引。 [Anthropic News](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- **Mistral 公布 LLM 文本水印 Keyrings 和检测器 TextOrca** Keyrings 在采样时用 Gumbel-max 技巧加水印、不扭曲模型分布，Mistral 称最大并发下吞吐保持在原生 vLLM 的 0.82×，相关保证在 Lean 4 中机器验证。 [Mistral AI News](https://mistral.ai/news/keyrings-textorca-watermark/)
- **综述：视频模型正在变成“生成式渲染器”** 这篇综述梳理了 340 多项工作、对比 72 个代表系统，认为视频生成正从开放式创作转向按提示、参考图和空间代理忠实渲染。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.02428)
