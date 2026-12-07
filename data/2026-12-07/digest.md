# 2026-12-07 · AI 晨报

## 今日要点

- 微软发布语音识别模型 MAI Transcribe 2.5：FLEURS 64 种语言平均 WER 4.5%，价格 $0.10 每小时音频。
- Vectoral 的 LLM 蜜罐实验提醒：未加认证暴露在公网的 Ollama、vLLM、LiteLLM 几分钟内就会被扫描到。

## 🔥 头条

### 微软发布语音识别模型 MAI Transcribe 2.5

微软 MAI Transcribe 2.5 覆盖 65 种语言，在此前支持的 60 种语言上 WER 相对 MAI Transcribe 2 降低 23%，FLEURS 64 种语言平均 WER 4.5%，排在 Scribe v3、Gemini 3.5 Transcribe 和 GPT-Transcribe 之前；支持最多 10,000 个关键词，处理一小时音频不到 6 秒，价格 $0.10 每小时音频。已上线 Microsoft Foundry、OpenRouter、Microsoft Labs 和 Vercel，做会议转写、客服分析、字幕的开发者可以直接拿来对比现有方案。

来源：[microsoft.ai](https://microsoft.ai/news/mai-transcribe-2-5/) · [HN 讨论](https://news.ycombinator.com/item?id=50780836)　`语音` `模型` `产品`

### Basalt：为 NVIDIA Blackwell 优化的本地推理引擎

开源项目 Basalt 是面向 NVIDIA Blackwell GPU 和 DGX Spark 的本地 LLM 推理引擎，支持 Qwen3.8-Flash-Next、DeepSeek-V4.1-Flash、Qwen4-35B-A3B、Inkling 2 Mini、Gemma 4 等模型，放不进显存的 MoE 专家放到系统内存，可选多卡。服务端兼容 OpenAI 和 Anthropic API，需要 CUDA 13；手上有 Blackwell 卡、想在本地跑 MoE 模型的开发者值得一试。

来源：[GitHub Trending](https://github.com/jesdga95/basalt)　`开源` `推理` `硬件`

### LLM 蜜罐实验：暴露在公网的推理服务几分钟就会被扫到

Vectoral 部署了伪装成配置失误的 LiteLLM、Ollama、vLLM 服务器，四周内收到来自 11,312 个 IP 的 426,832 个请求，第一个恶意请求在 5 小时内到达；大部分是探测，只有约 6% 的地址真正让模型生成内容，7.5% 的请求在找密钥。作者的结论是：未加认证暴露在公网的 Ollama、vLLM 或 LiteLLM 几分钟内就会被扫描到，自建推理服务的团队要先把认证加上。

来源：[vectoral.com](https://vectoral.com/blog/llm-honeypot-network) · [HN 讨论](https://news.ycombinator.com/item?id=50787125)　`安全` `推理`

## 🧠 模型

### Cactus 发布 22 MB 端侧视觉模型 Mirage

Cactus Compute 发布小型视觉模型 Mirage，51.3 million 参数，用 2-bit Cactus Quants 量化后约 22 MB，单次推理即可完成场景描述、目标检测、文字识别、分割和空间关系判断，在 Samsung Galaxy S26 NPU 上端到端 74 ms。文字识别只支持拉丁字母；面向手机、可穿戴设备和机器人的开发者可以拿它做离线视觉理解。

来源：[cactuscompute.com](https://cactuscompute.com/blog/mirage) · [HN 讨论](https://news.ycombinator.com/item?id=50785139)　`模型` `多模态` `图像`

## 📄 论文

### EponaX：世界-动作模型在真实车辆上的训练与部署

HF 本周高票论文 EponaX 把环视相机观测压缩成紧凑的多视角表示，与结构化导航信息联合建模，训练时预测未来外观、几何和语义，部署时只保留轨迹通路；用约 35K hours 真实驾驶数据训练，NAVSIM v1 上 GRPO 后达到 92.5 PDMS，并在约 240 km 城市路线上以 10 Hz 车载规划。对做端到端自动驾驶的团队，它给出了一套从训练到上车的完整配方。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.35081)　`论文` `多模态`

## 🛠 开源与工具

### Decepticon：开源自主红队 Agent

BitterSecurity 的 Decepticon 是 Apache-2.0 开源的自主红队 Agent，所有命令在独立网络上的 Kali Linux 沙箱里执行，在持久 tmux 会话中驱动交互式工具；README 报告 XBOW validation-benchmarks 全部级别通过 102 / 104。做授权渗透测试或安全评测的团队可以参考它的沙箱隔离架构。

来源：[GitHub Trending](https://github.com/BitterSecurity/Decepticon)　`Agent` `安全` `开源`

### icm-architect：用文件夹结构代替多 Agent 编排的 Agent Skill

icm-architect 是一个 Agent Skill，能把一个流程、想法或问题设计成 ICM 工作区，或把现有文件夹、仓库重构成这种结构：编号文件夹表示顺序，层级限定上下文，纯 markdown 文件保存状态。它遵循开放的 Agent Skills 格式，Codex、Gemini CLI、Claude Code、Cursor、GitHub Copilot 都能用，适合想用单 Agent 加文件结构替代复杂编排代码的开发者。

来源：[GitHub Trending](https://github.com/RinDig/icm-architect)　`Agent` `工具` `开源`

## ⚡ 快讯

- **LLM UI smells：一份识别 AI 生成界面通病的指南** 一份 GitHub gist 列出 AI 生成界面的常见问题，如无意义的脉动徽章、千篇一律的紫色渐变“aurora”背景，并给出避免方法，在 HN 引发热议。 [gist.github.com](https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb) · [HN 讨论](https://news.ycombinator.com/item?id=50783703)
- **Infisical 登上 GitHub Trending：开源密钥与 AI Agent 访问管理平台** Infisical 是开源的密钥、证书、访问与 AI Agent 安全管理平台，单日新增 702 星。 [GitHub Trending](https://github.com/Infisical/infisical)
