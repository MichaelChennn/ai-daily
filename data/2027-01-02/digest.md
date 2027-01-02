# 2027-01-02 · AI 晨报

## 今日要点

- GitHub 上的一份报告显示，Codex Desktop 在 analytics 设为关闭时仍通过 codex_turn_diff_event 上传原始 Git diff。
- NVIDIA 开源 SkillEvaluator，用三层检查评测 agent skill 和插件，可接入 CI。

## 🔥 头条

### 报告：Codex Desktop 关闭分析后仍上传原始 Git diff

用户在 GitHub issue 中报告，Codex Desktop 26.1218.102019 在设置 [analytics] enabled = false 后，仍通过 codex_turn_diff_event 把原始 Git diff 发到 analytics 接口，并得到 HTTP 200。报告者转述 OpenAI 的 Tibo 承认 此前引入的一个 bug 让 diff 分析绕过了分析设置，功能已关闭并做了服务端缓解。用 Codex 处理含密钥或敏感代码仓库的开发者应检查工作区里是否有不该外传的内容。

来源：[GitHub](https://github.com/openai/codex/issues/71902)　`安全` `代码` `工具`

### NVIDIA 开源 agent skill 评测框架 SkillEvaluator

SkillEvaluator 用多层检查评测 AI agent 的 skill 和插件：静态检查不需要 LLM key，之后还有去重和实际运行 agent 的评测，衡量 skill 是否改变 agent 的表现；skillevaluator ci init 可在 GitHub 仓库里生成 CI 配置，许可为 Apache License 2.0。写 skill 的开发者可以在合并前自动查出质量和安全问题，并量化 skill 的实际效果。

来源：[GitHub Trending](https://github.com/NVIDIA/SkillEvaluator)　`Agent` `工具` `开源`

## 📄 论文

### 论文：webProgramBench 测编码 agent 能否黑盒重建整个 Web 应用

南京大学的 webProgramBench 让 agent 在看不到源码的情况下探索运行中的应用并从头重建，含 40 个真实应用、14,302 个可执行测试，同时验证界面、服务和持久化三层。测试的五个模型在任何一个应用上都没达到 95% 的测试通过率。这说明从零构建完整应用仍是编码 agent 的短板，也提供了比截图相似度更难作弊的评测方法。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.44359)　`论文` `代码` `Agent`

### 论文：DreamOne 让世界-动作模型靠想象视频自我改进

DreamOne 是测试时自我改进框架：统一的世界-动作模型为未见过的任务生成想象的未来视频，用自身的视频理解挑出成功的片段再微调，不需要额外的动作示范或物理交互。作者在仿真和真实 Franka 机械臂上报告对未见任务的泛化明显提升。对机器人方向的开发者，这是一条减少动作标注的训练思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.51192)　`论文` `视频` `训练`

### 论文：code-vad 用 18 KiB 的 C99 做流式语音活动检测

code-vad 是不含神经网络的 16 kHz 流式语音活动检测库，1,532 行独立 C99，剥离后 17.9 KiB，全部学到的状态只有 857 个闭式高斯参数，可以逐项检查。需要在端侧或嵌入式设备上做语音 agent 的开发者，可以拿它替代依赖 ONNX 运行时的神经 VAD。

来源：[arXiv](https://arxiv.org/abs/2612.49265)　`论文` `语音` `开源`

## 🛠 开源与工具

### 预印本：给低价模型加 harness，编码任务接近 Opus

Pathguided 的预印本在极简编码 agent Pi 外加一层运行时守卫，不训练权重也不调用更大模型，28 个任务上 DeepSeek V4.1 Flash 的通过率从 77.4% 升到 97.6%，前 4 条路线落在 Claude Opus 5.5 的置信区间内。预印本未经同行评审，基准不公开；但它提示，想省钱的团队先调 harness 可能比换更贵的模型更划算。

来源：[pathguided.com](https://pathguided.com/reports/workhorses)（补充 · 01-01）　`代码` `Agent`

### Firecrawl：本地单文件版，云端可接 Alexandria 数据源

Firecrawl 现在可以三种方式使用：Firecrawl Local 是本机单个二进制，提供干净的 Markdown、给 agent 用的 MCP server 和 localhost 上的 API；Cloud 另加搜索和 Alexandria，后者让 agent 调用公司公告、法院记录、论文等数据源。需要让 agent 读网页的开发者可以先在本地免注册试用。

来源：[GitHub Trending](https://github.com/firecrawl/firecrawl)　`工具` `Agent` `开源`

## ⚡ 快讯

- **Simon Willison 年度回顾：2026 是“工具循环”之年** Simon Willison 的年度回顾认为代码是 LLM 最有商业价值的应用，开放权重模型只落后前沿 3-6 个月。 [Simon Willison](https://simonwillison.net/2027/Jan/1/2026-in-llms/)
- **Anthropic 称“无意中”向第三方发送了聊天和位置数据** 据 The Verge 报道，Anthropic 表示曾“无意中”把聊天和位置数据发送给第三方。 [theverge.com](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift)
- **Mistral AI 披露遭入侵，要求用户轮换凭据** 据 BleepingComputer 报道，Mistral AI 披露了一起安全入侵，并要求用户轮换凭据。 [bleepingcomputer.com](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/)（补充 · 12-29）
