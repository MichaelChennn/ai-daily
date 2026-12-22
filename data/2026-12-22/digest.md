# 2026-12-22 · AI 晨报

## 今日要点

- Anthropic 发布 Claude Opus 5.6 和 Sonnet 5.6，价格与前代相同，部分高风险请求会被转给旧模型。
- OpenAI 推出 Voyager 计划并首发 GPT-Ada，同时发布网络安全模型 GPT-6.2 Cyber。
- Kimi K3.2 Flash 上线，支持 1M 上下文，API 定价每百万输入 token $0.30。

## 🔥 头条

### Anthropic 发布 Claude Opus 5.6 和 Sonnet 5.6

两款新模型价格与前代相同：Opus 5.6 每百万输入/输出 token 为 $4/$20，Sonnet 5.6 为 $2/$10，在 Claude Code 中均为 1M 上下文，并在多数计划中成为默认模型。生物、网络安全、LLM 预训练研究和密码学相关的部分请求会被分类器转给旧模型。对开发者，可同价直接切换到 claude-opus-5-6 和 claude-sonnet-5-6，但做安全或密码学研究时可能被误拦。

来源：[Anthropic](https://www.anthropic.com/news/claude-opus-5-6) · [GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) · [assets.claude.com](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) · [Simon Willison](https://simonwillison.net/2026/Dec/21/claude-5-6/)　`模型` `产品`

### OpenAI 推出 Voyager 计划，首个模型为 GPT-Ada

OpenAI 启动 Voyager 计划，先向一小批企业和研究机构开放前沿能力，首个模型 GPT-Ada 可在 Codex、OpenAI API 和合作平台中使用。OpenAI 称 GPT-Ada 在其 Preparedness Framework 下达到网络安全的 Critical 阈值。对开发者，这是只对选定伙伴开放的模型，多数人暂时用不上。

来源：[OpenAI News](https://openai.com/index/voyager)　`模型` `行业`

### OpenAI 发布网络安全模型 GPT-6.2 Cyber

OpenAI 称 GPT-6.2 Cyber 是其在寻找漏洞利用、修补相关 bug 和红队测试自身补丁上最强的模型，通过 Daybreak Red 向部分客户开放，包括经由 Amazon Bedrock。在 ExploitBench Plus 上，它在 82.7% 的情况下实现任意代码执行，Gemini Titanium 为 63.5%。对安全团队，这是可申请的专用漏洞研究模型，普通开发者暂时用不上。

来源：[OpenAI News](https://openai.com/index/introducing-gpt-6-2-cyber)　`模型` `安全`

### Kimi 发布 K3.2 Flash：1M 上下文的低价模型

Kimi K3.2 Flash 是 Kimi 首个主打速度和成本的较小模型，支持 1M 上下文和图像、视频输入，已在 Kimi.com、Kimi Code 等产品上线。Kimi API 定价为每百万输入 token $0.30、输出 $1.20，API 和模型权重将在未来几周开放。需要大批量、低成本调用的开发者可以关注 API 和权重的放出。

来源：[Kimi Blog](https://www.kimi.com/en/blog/kimi-k3-2-flash) · [kimi.ai](https://www.kimi.ai/blog/kimi-k3-2-flash)　`模型` `多模态`

### Anthropic 公布 14 天“AI 自我改进限速”试点结果

Anthropic 在新前沿模型 Model 8 投入使用的头 14 天里暂停用它做能力研究，安全研究照常进行。初步估计 0.3% 的使用量流向被暂停的能力研究，而前代 Model 7 头 14 天约为 12%。Anthropic 认为这说明立法要求此类等待期可能可行；这是等待期政策落地效果的一手数据。

来源：[Anthropic News](https://www.anthropic.com/news/piloting-a-speed-limit)　`安全` `行业`

## 🧠 模型

### Liquid AI 发布 LFM3 草稿模型，端侧解码最高 4.5x

Liquid AI 为 LFM3-1.7B 和 LFM3-VL-2B 发布 DFlash2 投机解码草稿模型，按芯片的空余算力调整草稿树大小。在 Galaxy S26 Ultra 上，LFM3-1.7B 达到每秒 178 个 token，是不用草稿模型时的 4.5x；在 M5 Max 上为每秒 1,353 个 token（3.4x）。模型已上 Hugging Face，另附 Apple silicon 的极简推理引擎，做端侧部署的开发者可以直接试。

来源：[Liquid AI](https://www.liquid.ai/blog/lfm3-dflash2) · [Hugging Face Blog](https://huggingface.co/blog/LiquidAI/lfm3-dflash2)　`模型` `开源` `推理`

## 📄 论文

### Recursive Task Evolution：按模型短板生成终端 agent 训练任务

该方法根据终端 agent 在已有任务上的尝试，决定新任务该考察哪些技能、从哪个中间状态开始，再由 Environment Builder 构建环境、Verifier Author 编写测试。两轮演化共用 5.8k 条审核过的轨迹做监督微调后，Qwen3.5-27B 在 Terminal-Bench 2.1 上的 pass@1 从 42.70% 升到 62.64%。对训练编码 agent 的团队，这是按模型弱点定向扩充训练环境的思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.10994)　`论文` `Agent` `训练`

### TwinEnv-Bench：环境稍变，软件 agent 通过率从 99.0% 跌到 48.3%

这个基准包含 93 个脚本、系统和数据工程任务，每个任务都在基线沙箱和只改一个变量的 Linux 沙箱中成对测试。9 个前沿模型的 5,022 条成对轨迹中，基线 99.0% 的通过率降到 48.3%；任务无关的预检系统提示最多提升 29.5 个百分点，但带来 +62% 到 +149% 的 token 开销。对部署 agent 的开发者，这说明在统一容器里测得好不代表换到真实主机上也可靠。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.28863)　`论文` `Agent` `代码`

### 研究拆解 Thinking With Images：增益主要来自高分辨率

研究在 Thyme SFT、DeepEyes 和 Chain-of-Focus 三个框架、十三个基准上逐项消融 Thinking With Images 的各个环节。结果显示，在通用基准上训练过的模型不用 TWI 平均也至少同样准确；在高分辨率图像上，大部分增益只靠定位（grounding）就能保留，而且模型不论是否需要都会去定位。做多模态应用的开发者可据此判断何时值得加入裁剪-聚焦步骤。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.12272)　`论文` `多模态` `推理`

### vHarness：用形式化验证的微内核保护 agent harness

论文指出，agent harness 的异步 bug（如工具结果错配、用户取消后工具调用仍在改文件）会悄悄破坏 agent 推理和本地执行，Pi 和 DeepSeek Harness 都反复修过这类 bug。vHarness 把决定异步安全的控制逻辑放进一个小型、用 Verus 验证的每会话内核，I/O 由宿主服务异步完成。对写 agent 框架的开发者，这是把易错的状态逻辑隔离出来的架构参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.20556)　`论文` `Agent` `安全`

## 🛠 开源与工具

### openai-agents-python v0.29.0 可通过 A2A 对外提供 agent

新版加入可选的 A2A Agent 执行器，可以把 Agents SDK 的运行通过 A2A 暴露出去，并为非流式 Runner 任务加入协作式取消，同时修了多处 a2a 和 apply-diff 的问题。需要让其他 agent 调用自己 Agents SDK agent 的开发者可以升级试用。

来源：[GitHub Releases](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)　`工具` `Agent`

### Claude 推出 3D Builds：在对话里设计可打印的 3D 模型

Claude 3D Builds 是一种新的 artifact：描述想做的物体，Claude 生成 3D 模型，可以继续修改，再下载文件到 3D 打印软件或其他 CAD 程序中使用，Claude 还会列出所需零件和组装方式。目前在 Claude Pro、Max 和 Ultra 计划中以 beta 提供。适合想把想法快速做成实物原型的开发者和创客。

来源：[Claude Blog](https://claude.com/resources/articles/claude-3d-builds)　`产品` `工具`

### commontraces：众包、公共领域的编码 agent 会话日志

commontraces 收集用户贡献的真实编码 agent 会话轨迹，以 CC0（公共领域）发布，任何个人或机构都可以免费下载使用。所选会话会先在本机脱敏再上传。网站的出发点是闭源实验室能从自家产品看到大量真实会话，开源模型研究缺这类数据；贡献前仍应自己检查日志内容。

来源：[commontraces.org](https://commontraces.org/)　`工具` `开源` `Agent`

## ⚡ 快讯

- **JFrog：skills.sh 上约 9,100 个恶意技能投放窃密程序** JFrog 发现约 9,100 个恶意 agent 技能占据 skills.sh 榜单前列，安装时运行脚本下载 Windows 窃密程序，窃取浏览器密码、cookie 和钱包数据，skills.sh 自带的安全审计没能拦住。 [research.jfrog.com](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)
- **Anthropic 公开对齐训练与对齐评测两份技术报告** Anthropic 发布两份技术报告，介绍其在预训练、监督微调和强化学习三个阶段都施加的对齐干预，并承认其评测更擅长发现常见、明显的不当行为。 [Anthropic Research](https://www.anthropic.com/research/aligning-claude)
- **Anthropic 发布 Claude 宪法 v2** 新版大幅缩短，新增 Claude 与其他 AI agent（包括自身副本）自主协作的章节，并以“模范专业人士测试”取代原有启发式；Anthropic 称日常行为不会有明显变化。 [Anthropic News](https://www.anthropic.com/news/updating-claudes-constitution)
- **OpenAI：物理学家借助 GPT-Ada 推进两项长期难题** 两篇新预印本中，物理学家借助 GPT-Ada 构建出 M 理论中迄今最简单的稳定加速膨胀模型，并在实时模拟标准模型粒子相互作用上取得进展。 [OpenAI News](https://openai.com/index/gpt-ada-physics)
