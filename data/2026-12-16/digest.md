# 2026-12-16 · AI 晨报

## 今日要点

- Google 发布判别模型 Gemini Decision 2 和音乐模型 Lyria 4，均已可通过 API 使用。
- OpenAI 演示用 GPT-6 Cyber 在运行中驱动 NGINX 漏洞利用，提醒防守方重新评估“难以利用”的漏洞。
- Hugging Face 发布 Diffusers.js，在浏览器里用 WebGPU 本地运行扩散模型。

## 🔥 头条

### Google 发布判别模型 Gemini Decision 2，API 延迟 120-170 ms

Gemini Decision 2 不逐字生成文本，而是对文本、图像、音频、视频或 PDF 输入和一组固定问题，一步返回每个选项的概率分数；它在 Artificial Analysis Decision Index 上以 79 分并列第一，端到端 API 延迟 120-170 ms。价格仍是每 1M 输入 token $0.10、输出 token $0，已在 Google AI Studio 的 Gemini Decisions API 上线。批量分类、打分、agent 路由和 RAG 重排这类判断任务，可以不再为生成长文本付费。

来源：[Google DeepMind Blog](https://deepmind.google/blog/gemini-decision-2-a-frontier-decision-model/) · [blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)　`模型` `产品` `多模态`

### Google DeepMind 发布音乐模型 Lyria 4，支持分段和分轨编辑

Lyria 4 在生成前先规划带时间戳的歌曲结构（段落、BPM、配器、歌词），可以围绕用户上传的录音生成，并只改写某一段而保持其余部分不变，曲长 45 秒到五分钟。它从今天起在 Google Flow Music、Gemini API、Google AI Studio 上线，Gemini app 面向符合条件的 Google AI Ultra 订阅者。做音乐和音频应用的开发者可以通过 Gemini API 接入可编辑的生成流程，而不是每次整首重来。

来源：[Google DeepMind Blog](https://deepmind.google/blog/lyria-4-evolving-music-generation-into-co-production/)　`模型` `语音` `多模态`

### OpenAI 用 GPT-6 Cyber 在运行中驱动 NGINX 漏洞利用

OpenAI 提出“dynamic weird machine programming”：让 GPT-6 Cyber 在漏洞利用运行时读取泄露的堆内存、对照 NGINX 源码决定下一步。在高负载的 Rocky Linux 测试服务器上，固定脚本的利用在每次运行中都失败，模型驱动的利用每次都拿到了代码执行；该漏洞（CVE-2026-123007）已在 NGINX Open Source 1.31.9 和 1.30.7 修复。防守方不能再把“太难利用”当作降低修复优先级的理由，应尽快升级。

来源：[OpenAI News](https://openai.com/index/dynamic-weird-machine-programming)　`安全` `模型`

### Hugging Face 发布 Diffusers.js，在浏览器里本地跑扩散模型

Diffusers.js 是 Diffusers 的 JavaScript 版，基于 WebGPU 内核在浏览器本地生成和编辑图像、短视频和音乐，支持 Qwen-Image 2.1、FLUX.3 Klein、Wan 2.1、ACE-Step 1.5 等模型，直接读取 Hub 上的 safetensors、GGUF 等原始格式。不需要服务器和 API key，提示词和生成结果不离开设备。目前是 preview，API 可能变化，适合先做隐私敏感或零推理成本的前端原型。

来源：[Hugging Face Blog](https://huggingface.co/blog/diffusersjs)　`开源` `工具` `图像`

## 🧠 模型

### Fish Audio 开放语音推理模型 Realtime1-Mini-Thinker

Realtime1-Mini-Thinker 是 35B-A3B 的开放权重模型，语音输入、文本输出，直接听原始通话音频（不经过 ASR 转写），在 <think> 中推理后输出可朗读的回复或结构化工具调用，是 Fish Audio 全双工语音 agent 的核心。搭配轮次检测和流式 TTS，可组成兼容 OpenAI Realtime 的语音 agent。许可证是 fish-audio-community-license-1.1，商用前要看清条款。

来源：[Hugging Face Trending Models](https://huggingface.co/fishaudio/realtime1-mini-thinker)　`模型` `语音` `Agent`

### Gradium 开源三个小型 TTS 模型 Phonon，最小 11.5 MB

Gradium 开源 Phonon 4.5M、6.8M 和 13M 三个英文 TTS 模型，下载最小 11.5 MB；在数字、日期等难句上，Phonon 13M 的词错率低于此前的 Phonon 31M（1.83% vs 2.08%）。目标是微控制器、可穿戴设备、浏览器和旧手机这类端侧场景。许可证为 CC BY-NC 4.0，只能用于研究和非商业用途。

来源：[Hugging Face Blog](https://huggingface.co/blog/phonon-small)　`模型` `开源` `语音`

### NVIDIA 开放表格预测模型 Kumo-Labs TLP

Kumo-Labs TLP 把表格当作 LLM 的一种输入模态：用表格基础模型 NVIDIA KumoTabular 读取样例行和查询行，再接 NVIDIA Nemotron 3 Nano 结合列说明和任务描述做预测。NVIDIA 的评测显示，提供相关描述能减少准确预测所需的样例行。权重在 Hugging Face，代码库采用允许商用的 OpenMDW-1.1 许可，适合想把领域知识直接写进提示词的表格分类场景。

来源：[Hugging Face Blog](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model)　`模型` `开源`

## 📄 论文

### NexTron：把模型状态放进主机内存的训练引擎

Physion Labs 的 NexTron 把持久模型状态放在主机 RAM，GPU HBM 只放计算工作集，从而支持更大 batch、更少重计算和更长上下文。在 4B 到 2.8T 参数的 14 个模型、8 到 224 张 H100 上，BF16 MFU 最高 54.9%，每卡吞吐是 Megatron Core 和 DeepSpeed ZeRO-3 的 3.35–21.4 倍；在 AMD Instinct MI325X 上 MFU 为 45.6%。显存受限、想做长上下文全参训练的团队值得关注。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.20313)　`论文` `训练` `硬件`

### ArtRL：让编码 agent 在线改写训练任务的 agentic RL

ArtRL 在任务不再提供学习信号时，让编码 agent 读取 rollout，改写任务的指令、环境、参考解和验证器，并让另一个 agent 在看不到参考解的情况下写验证器。只用 RL（无 SFT）和 1,235 个种子任务，Qwen3.5-9B 在 Terminal-Bench 2.1 上从 22.2% 提升到 40.2%，固定任务 RL 只到 31.0%。对训练长程 agent 的团队，这是缓解任务难度失配的一个思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.21970)　`论文` `Agent` `训练`

### FLEx：利用失败尝试改进测试时搜索

论文提出 Failure Logit Extrapolation（FLEx），一种无需训练的对比解码方法，外推独立采样与以失败尝试为条件的顺序采样之间的 token 级 logit 差。在六个数学、代码和指令遵循基准、4B 到 235B 的八个模型上，solve@8 平均比独立采样高 3.3pp、比顺序采样高 11.5pp。可直接用于推理时搜索和 RL 的拒绝采样数据生成。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.21487)　`论文` `推理`

### PreMortem：LLM 评审能否预判 agent 代码改动的收益

PreMortem 收集了 agent 在 62 个任务中提出并实测的 448 个代码改动，测试十二个 LLM 评审能否在执行前预判改动是否有效。给出实现计划时，十一个评审的逐点预测高于随机（AUROC 0.602-0.728），但所有评审都偏好建立在先前改动上的后续改动；加大推理力度、联网搜索和集成都没有显著帮助。做自主实验 agent 的开发者不要指望用 LLM 评审省掉实际运行。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.21234)　`论文` `Agent` `代码`

## 🛠 开源与工具

### Codex 0.178.0：新对话默认 GPT-6.3 Astra，加入持久模式

符合条件且未配置模型的账户，新对话默认使用 GPT-6.3 Astra；新增 /goal 和 /persistent（持久模式），/status 显示每月花费并在花费上限的 70% 和 85% 时提醒。codex exec --json 补上了之前缺失的工具调用、hook 提示和子 agent 活动，脚本集成更可靠。

来源：[GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.178.0)　`工具` `代码` `Agent`

### Claude Code v2.1.348：hook 可拿到附件，修复两个回归

UserPromptSubmit hook 的输入加入了随提示发送的图片和文档附件，每张图片附带文件路径；claude -p 可通过新环境变量从最新的完好备份恢复损坏的 ~/.claude.json。同时修复了 2.1.347 引入的 HTTP MCP 服务器断网后丢失工具、以及网关拒绝新 beta header 导致消息全部失败的问题，用网关或代理的团队建议升级。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.348)　`工具` `代码`

## ⚡ 快讯

- **ChatGPT 合并 Chat 与 Work，和 Codex 共用用量额度** ChatGPT 去掉 Chat 和 Work 两个标签页，ChatGPT 与 Codex 改为共用一份用量额度，Instant 文本对话达到上限后仍不限量。 [help.openai.com](https://help.openai.com/en/articles/6825453-chatgpt-release-notes)
- **Go 项目发布 LLM 时代贡献政策** Go 要求贡献者自审并能解释每一行改动，AI 工具不得列为共同作者，不合规的贡献可不经审查直接关闭。 [go.dev](https://go.dev/blog/llm-era)
- **Anthropic 和 OpenAI 的 Go SDK 让二进制膨胀 75 MB** 一位开发者发现，html/template 的反射让 Go 链接器保留了约 500 个 SDK 服务方法，再加上 SDK 在 init 中注册联合类型，使这两个 SDK 占了 75 MB。 [jo3-l.dev](https://jo3-l.dev/posts/chonky-sdk/)
- **Google 展示科学家用 Gemini 4 和 Antigravity 做研究的案例** 案例涵盖量子物理证明、蛋白质结构和开源模拟软件加速，免费访问试点已有超过 10,000 名研究者参与。 [Google AI Blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-4-accelerating-science/) · [Google DeepMind Blog](https://deepmind.google/blog/how-gemini-4-is-helping-scientists-accelerate-their-research/)
- **Google Flow agent 开放早期体验，可做 60 秒多镜头视频** 面向符合条件的 Google AI Ultra 订阅者，Flow agent 可在一个聊天线程里规划、生成、配乐并编辑最长 60s 的多镜头视频。 [Google AI Blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/)
