# 2026-12-09 · AI 晨报

## 今日要点

- Google 发布图像模型 Nano Banana 3，支持把图片拆成可编辑图层、透明背景和 SVG 输出，已上线 Gemini API 付费层。
- GitHub Copilot Fusion 正式可用，按轮次自动选择模型和推理强度，在 Terminal-Bench 4.1 上达到 71.2%。
- vLLM v0.35.0 发布，默认镜像升级到 Python 3.14、CUDA 13.2 和 ROCm 10.1。

## 🔥 头条

### Google 发布 Nano Banana 3，图像编辑可拆图层、输出 SVG

Google 推出新图像模型 Nano Banana 3，可以点选或用提示词隔离单个物体编辑，把平面图片拆成背景、物体、文字等图层，用 hex 色值改色、生成透明背景，并在 API 或 Google Flow 中输出 SVG；原生输出 1K 和 2K，可放大到 4K 和 8K。它已在 Gemini app、Google 搜索中全球推出，开发者可通过 Gemini API 付费层和 Google AI Studio 使用。对做设计、营销素材或电商图的应用来说，分层与矢量输出让生成结果可以直接进入后续编辑流程，而不只是一张平面图。

来源：[Google Blog: Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) · [Google DeepMind Blog](https://deepmind.google/blog/nano-banana-3-brings-precise-creative-control-to-your-images/) · [Google AI Blog](https://blog.google/products-and-platforms/products/search/nano-banana-3-search/)　`图像` `模型` `产品`

### GitHub Copilot Fusion 正式可用，按轮次调度多个模型

Copilot Fusion 已在所有 Copilot 方案中正式可用：用户选择 Standard、High 或 Max 档位，它在每一轮决定用哪些模型、如何协作、各自思考多深。GitHub 称 Fusion Max 在 Artificial Analysis Coding Agent Index 的 17 个 agent 中排第一（score 60），每任务成本约为 Claude Code 搭配 Claude Opus 5.5 (max) 的三分之一，在 Terminal-Bench 4.1 上达到 71.2%。计费按实际调用模型的标准价格，2026 年 12 月 31 日前付费方案享 30% 折扣；对团队而言，这是把“选哪个模型”交给编排层的一个现成选项，成本数据值得自己复核。

来源：[blog.github.com](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) · [HN 讨论](https://news.ycombinator.com/item?id=50811663)　`代码` `Agent` `产品`

### vLLM v0.35.0 发布，默认升级 Python 3.14 和 CUDA 13.2

vLLM v0.35.0 包含来自 571 位贡献者的 1709 个 commit，新增 Kimi K3.1 Pro、Tencent HY4、Thinking Machines Inkling 2 Small、MiniCPM5-15B-A2.5B 等模型支持，并让 DeepSeek-V4.1 可以跑在 A100 和 H100 上。所有发布镜像默认从 Python 3.12 换到 Python 3.14，默认 CUDA 构建升到 13.2.1，ROCm 升到 10.1。自建推理服务的团队升级前要留意基础镜像和 CUDA 版本的变化。

来源：[GitHub Releases](https://github.com/vllm-project/vllm/releases/tag/v0.35.0)　`开源` `推理` `工具`

### Anthropic、OpenAI 等提出 agent 授权开放标准 WAG

Workload Authorization Grant（WAG）以 IETF draft 形式提出，由 Anthropic、Defakto、Okta、OpenAI 和 Ping Identity 的工程师共同撰写，建立在 OAuth 之上。每个 agent 从所在平台（如 Claude Tag 或 Claude Managed Agents）拿到自己的短期凭证，交给系统的授权服务器校验后换取访问令牌。做 agent 平台或 MCP server 的开发者可以借此告别共享 API key，让每个 agent 的身份可追溯、权限可单独收回。

来源：[Claude Blog](https://claude.com/resources/articles/workload-authorization-grant)　`Agent` `安全`

## 🧠 模型

### Ai2 发布科学文献与专利检索嵌入模型 SPECTER3

Ai2 发布 SPECTER3 嵌入模型家族，共四个模型，参数从 270 million 到 4 billion，同时公开训练数据集、评测代码和 SPECTER-Bench（11 个训练任务、54 个测试集）。在 54 个测试集上，SPECTER3-base 平均 0.828 nDCG@10，高于 SPECTER2 的 0.721；SPECTER3-large 的 Recall@100 为 83.8%。做论文搜索、专利检索或审稿人匹配的团队可以直接拿来替换通用嵌入模型。

来源：[Ai2](https://allenai.org/blog/specter3) · [Hugging Face Blog](https://huggingface.co/blog/allenai/specter3)　`模型` `开源`

## 📄 论文

### Jeveration：冻结的 VLM 一次前向生成 512px 图像

新加坡国立大学的 Jeveration 基于冻结的视觉语言模型（Qwen3.5-4B 加共享 LoRA），在一次前向中生成整张图，并用共享随机状态保证并行预测的全局一致。论文称生成 512x512 图像只需 78 ms，比现有统一模型快最多 122x，同一个 checkpoint 还能做图生图和稠密预测。对需要低延迟图像生成的场景，这提供了一条不依赖多步扩散的思路。

来源：[arXiv: Jeveration](https://arxiv.org/abs/2611.24738) · [carol-lyh.github.io](https://carol-lyh.github.io/Jeveration/)　`论文` `图像` `多模态`

### Apple 论文：用评分细则做开放式生成的自蒸馏

这篇 EACL 2027 论文把 on-policy self-distillation 扩展到开放式生成，用评分细则（rubrics）作为教师的特权信息，而不是只把它当作 RL 的标量奖励。在 HealthBench 上，该方法（RuPI）在 Qwen 和 Llama 模型上比 rubric-as-reward RL 最多高 +0.10；在 ResearchQA 上得分 66.6%，高于 64.2% 和 57.6%。已经在用 rubric 打分做 RL 的团队，可以考虑把同一套 rubric 改作蒸馏信号。

来源：[arXiv: Rubrics as Privileged Information for Open-Ended Generation](https://arxiv.org/abs/2608.02948) · [Apple Machine Learning Research](https://machinelearning.apple.com/research/rubrics-privileged-information)　`论文` `训练`

## 🛠 开源与工具

### Codex 0.175.0：codex exec --cloud 可脚本化运行云端任务

OpenAI Codex CLI 0.175.0 新增 codex exec --cloud，可以从脚本运行 Cloud 任务、恢复已有 Cloud 线程并以 JSON 流式输出结果；/diff 现在显示整个 worktree 的已暂存、未暂存和未跟踪改动；Agent Plugins 可以在 plugin.json 里声明 hooks。想把 Codex 云端任务接进 CI 或自动化脚本的开发者可以升级试试。

来源：[GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.175.0)　`工具` `代码` `Agent`

### Claude Code v2.1.340：管理员可锁定 effort 级别

Claude Code v2.1.340 在 managed settings 中新增 lockedEffortLevel，管理员可为整个组织锁定 effort 级别；使用 Vertex AI 的组织可在 /login 中用 Google 登录；Gateway 新增 managed.require loaded settings，并在审计事件中记录登录、IP 地址和 user agent。这一版主要面向企业管理员，同时修复了在 Apple silicon Mac 的 Intel (x64) Linux 容器中崩溃等问题。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.340)　`工具` `代码`

### LangGraph 1.3.0 优化流式输出性能，放弃 Python 3.10

LangGraph 1.3.0 优化了 StreamMessagesHandler 输出、子图和 v2 流式路径的性能，stream mode=messages 只扫描新输入的消息，并修复同步流等待占用 max concurrency worker 的问题；langgraph、prebuilt、CLI 和 sdk-py 均不再支持 Python 3.10。还在 Python 3.10 上的项目升级前需要先升级解释器。

来源：[GitHub Releases](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0)　`工具` `Agent` `开源`

### Hugging Face Hub 的 SSH 启用后量子密钥交换

Hugging Face 于 2026 年 12 月 9 日 09:00 UTC 轮换 hf.co、ssh.hf.space 和 ssh.hf.jobs 的 SSH 主机密钥，新密钥包含后量子主机密钥；服务器已提供混合密钥交换 mlkem768x25519-sha256，用户也可添加 ssh-mldsa44-ed25519 密钥（需 OpenSSH 10.6）。同时 DSA（ssh-dss）密钥不再被接受，SHA-1 的 RSA 签名会被拒绝。通过 SSH 推拉模型仓库或在 CI 里固定了主机密钥的用户，需要更新 known_hosts。

来源：[Hugging Face Blog](https://huggingface.co/blog/ssh-post-quantum)　`安全` `工具`

### Claude Tag 在 Slack 中正式可用

Anthropic 宣布 Claude Tag 在 Slack 中正式可用：可以像同事一样 @Claude，或让它监控频道，分诊、调查并完成工作；目前每周有超过 20,000 个组织在用。它面向 Team 和 Enterprise 方案，不按席位收费，频道和群聊中的工作按用量计费；Enterprise 管理员还可使用处于 beta 的 Claude Tag API。对已经在 Slack 里协作的团队，这是把 agent 接进现有工作流最省事的方式之一。

来源：[Claude Blog](https://claude.com/resources/articles/claude-tag-generally-available-in-slack)　`Agent` `产品`

## ⚡ 快讯

- **密码学家 Paul Grubbs 撰文批评限制 LLM 用于密码学研究** Paul Grubbs 认为 Anthropic 新的密码分析安全限制等措施虽出于合理担忧，却可能对公开的密码学研究造成严重伤害，呼吁制定更窄、有学界参与的规则。 [web.eecs.umich.edu](https://web.eecs.umich.edu/~paulgrub/essay.html)
- **LangChain 1.5.3：MCP 调用超时后把失败返回给模型** LangChain 1.5.3 让卡住的 MCP 调用超时并把失败返回给模型，流在没有结束信号时抛出 IncompleteStreamError，每个 BaseMessage 默认带 id，并允许 langgraph 1.3。 [GitHub Releases](https://github.com/langchain-ai/langchain/releases/tag/langchain%3D%3D1.5.3)
