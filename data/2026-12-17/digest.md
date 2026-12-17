# 2026-12-17 · AI 晨报

## 今日要点

- Google 发布网络安全模型 Gemini Titanium（只向审核过的合作方开放），以及能边听边说的全双工语音模型 Gemini Live Duplex 1。
- Hugging Face tokenizers 发布 1.0.0，比 0.23 最多快 50×，并新增 WebAssembly 绑定。
- Meta 的 Muse Video 2 可生成最长 30 秒、音画同步的片段，开发者可通过 Meta Model API 调用。

## 🔥 头条

### Google 发布网络安全模型 Gemini Titanium，只向审核合作方开放

Gemini Titanium 是 Google 面向网络防御的前沿安全模型，在 SEC-bench Pro 上 pass@1 为 92.2%；早期测试中，五位研究者和团队在 48 小时内用它发现并报告了 100 多个零日漏洞。模型只通过新设的 Fairwind Beacon 层级提供给经过审核的合作方，API 价格为每百万输入 token $6、输出 token $30。多数开发者暂时用不上，但它展示了高能力安全模型按审核分级开放的做法。

来源：[Google AI Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/) · [Google DeepMind Blog](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/) · [HN 讨论](https://news.ycombinator.com/item?id=50921547)　`模型` `安全`

### Google 发布 Gemini Live 1 和全双工模型 Gemini Live Duplex 1

Gemini Live Duplex 1 是 Google 第一个全双工模型，能边听边说、插话，并实时回应你展示的画面；Gemini Live 1 是面向生产语音 agent 的对话模型，支持 70+ 种语言和 2000+ 种声音。两者今天起可在 Google AI Studio 试用，并通过 Live Interactions API 构建（gemini-live-duplex-1），Gemini Live 1 也已进入 Gemini API（gemini-live-1）；Duplex 在 Full-Duplex-Bench v1.5 上平均 88.4%。做语音 agent 的开发者可以直接换上新模型测试打断处理和多语言任务。

来源：[blog.google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) · [Google DeepMind Blog](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/) · [HN 讨论](https://news.ycombinator.com/item?id=50925298)　`模型` `语音` `多模态`

### Meta 发布 Muse Video 2 和 Muse Image 2，开发者可通过 API 调用

Muse Video 2 可生成最长 30 秒、音画同步的单个片段，也能把一个请求拆成多个场景再拼成长视频；Muse Image 2 负责图像生成和编辑。两个模型已用于 Muse、Meta AI、Instagram 等应用，开发者可通过 Meta Model API 和 Muse Code 调用。做视频和图像生成产品的开发者多了一个可接入的模型。

来源：[Meta Newsroom · AI](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/)　`模型` `视频` `图像`

### Hugging Face 发布 tokenizers 1.0.0，比 0.23 最多快 50×

tokenizers 1.0.0 比 0.23 最多快 50×，99.99% 的编码结果 token id 与 0.23 相同；新增 WebAssembly 绑定 tokenizers-wasm，解压后不到 2 MB，可在浏览器和边缘运行时使用。1.0.0 暂不提供训练 API，部分 0.23 功能尚未移植，依赖这些功能的项目升级前要先确认。

来源：[Hugging Face Blog](https://huggingface.co/blog/tokenizers-v1-release)　`开源` `工具`

## 🧠 模型

### MiniMax 公开 M4 的 RL 与多教师在线蒸馏 MOPD 细节

MiniMax 介绍了 M4 的两阶段后训练：先分领域训练专家，再用多教师在线蒸馏（MOPD）合并进一个学生模型，超过 97% 的学生生成 token 能变成有效的梯度更新。文章还列出数值上的坑，例如把 5,000 个低频 token 的 lm_head 行重置后，重复循环率从 33.0% 降到 1.2%。做大规模 RL 后训练的团队可以直接参考这些排错经验。

来源：[MiniMax Blog](https://www.minimax.io/blog/m4-rl-mopd)　`训练` `模型`

### Cohere 发布文档解析模型 Parse 5.1，支持语言扩到 80 种

Parse 5.1 支持的语言从 9 种扩到 80 种，在单张 NVIDIA H100 上每秒处理 8.7 页，接近 Parse 5.0（2.3）的四倍。Cohere API 价格为每 1,000 页 $1.00，把模型名改成 parse-v5.1 即可切换，输入输出格式不变。做 RAG 和文档处理的开发者可以低成本换上试试。

来源：[Cohere](https://cohere.com/blog/parse-5-1)　`模型` `工具`

## 📄 论文

### 360°-JEPA：只靠隐空间预测让视觉编码器适配全景图

论文让未经修改的预训练视觉编码器在无标注全景图上，沿对齐的物理光线预测动量教师的表示；85k 张全景图跑一遍只需 1.5 GPU-hours，部署时推理成本不变。在 DINOv3-L 上深度精度提升超过 10 个点，16 个骨干中有 15 个的旋转分割得到改善。需要处理全景相机输入的开发者可以低成本复用现有编码器。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.22573)　`论文` `图像`

### JiT-World：用 2D 框连接编码 agent 和视频模型，按需生成世界

JiT-World 让编码 agent 按需搭出 3D 框和 NPC 程序，世界引擎把这些框投影成用户视角下的 2D 框，流式视频模型再据此生成每一段画面。因为 2D 框能从真实视频中跟踪得到，视频模型的训练不需要昂贵的 3D 标注或场景重建。它为“agent 写逻辑、视频模型出画面”的交互世界提供了一种轻量接口。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.22951)　`论文` `Agent` `视频`

### InnovatorVL-v2：基于 Qwen3.5-9B-Base 的科学多模态模型

InnovatorVL-v2 是以 Qwen3.5-9B-Base 为基座的 9B 稠密多模态模型，训练流程覆盖数据选择、指令合成、配比优化和 token 级信用分配。作者报告它在 22 个基准上的科学类平均分比 Qwen3.5-9B 高 +17.70，在 21/22 个基准上胜出，权重已放到 Hugging Face。需要科学图表与文献理解的开发者可以把它当作小模型基线。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.21257)　`论文` `多模态` `开源`

### Sage Evolve：用隔离的黑盒评测驱动自进化后训练

Sage Evolve 是开源的自进化后训练框架，评测组件 Sage Atlas 独立于训练反馈演化，用动态题库和能力矩阵代替固定基准，避免泄漏和刷分。用它训练的 Sage-Evolve-35B-A3B 在 RULER 128K 上达到 97.8，IFBench 为 84.2。基准容易饱和的团队可以参考这种把评测与训练隔离的做法。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.24800)　`论文` `训练`

## 🛠 开源与工具

### Claude Code v2.1.349：可订阅 MCP 服务器事件，内置 Claude Platform 插件

新版加入订阅 MCP 服务器事件（Pro、Max、Ultra 上的可选 beta），以及构建时搜索 Claude API 文档的内置插件 Claude Platform，并新增 CLAUDE CODE WEB SEARCH MODEL 用来指定执行网页搜索的模型。同时修复了 2.1.347 引入的超过 10,000 字符的 Bash 命令被误拦截等回归。

来源：[anthropics/claude-code v2.1.349](https://github.com/anthropics/claude-code/releases/tag/v2.1.349) · [anthropics/claude-code v2.1.350](https://github.com/anthropics/claude-code/releases/tag/v2.1.350) · [anthropics/claude-code v2.1.351](https://github.com/anthropics/claude-code/releases/tag/v2.1.351)　`工具` `Agent` `代码`

### llama.cpp v1.2.0：llama-server 加入服务模式，扩展 MoE 缓存

新版支持 clef-2、Cohere Transcribe 2.0、NVIDIA Nemotron 3.5 Decision 8B 等模型，MoE 缓存加入图内专家查找和流水线直接 I/O。llama-server 新增带 .sock 控制端点的服务模式和 /models/unload?wait=1，Llama Chat 把 MCP 做成内置扩展。

来源：[GitHub Releases](https://github.com/ggml-org/llama.cpp/releases/tag/v1.2.0)　`开源` `推理` `工具`

### Ollama v0.40.23：本地运行决策模型 Nemotron 3.5 Decision 和 clef-2

Ollama 新增三款决策模型：NVIDIA 的 nemotron-3.5-decision（7.2 GB）、Cloudflare 基于 Qwen4-35B-A3B 的多模态 clef-2，以及 2.2B 的 d3.1-nano，它们按你给的问题返回选项、是/否概率或评分。用 --ask 参数就能在本地做分类、路由这类判断，不必再解析自由文本。

来源：[GitHub Releases](https://github.com/ollama/ollama/releases/tag/v0.40.23)　`工具` `开源` `推理`

### Cohere 推出企业级 AI 编程平台 North Code

North Code 把编码 agent、每个 PR 可选的安全审查和集中治理放进一个平台，安全审查由 Cohere 自己训练的网络安全模型驱动。目前运行在为企业专用的 Cohere 基础设施上，本地部署计划 2027 年推出；模型可以用 Cohere 模型、开放权重，或通过 Amazon Bedrock、Microsoft Azure、Google Vertex AI 接入。对需要数据主权和自选模型的企业团队，多了一个可控的 agent 编程方案。

来源：[Cohere](https://cohere.com/blog/introducing-north-code)　`工具` `代码` `Agent`

## ⚡ 快讯

- **插件可加入“用 Claude 登录”，目前为 beta** 插件开发者现在可以在 MCP 服务器中加入用 Claude 账号注册和登录（beta），它只用于登录，不包含 Claude 额度或套餐用量。 [Claude Blog](https://claude.com/resources/articles/connect-plugins-with-claude-account)
- **RadAIBench：前沿模型写完整 CT 报告，最好的也有 81.4% 含重大错误** 在 70 例配对 CT 上，表现最好的 GPT-6.3 Astra 也只有 13 份完整报告没有重大临床错误，其他前沿模型更差。 [radaibench.org](https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/)
- **Anthropic 与 Arm 扩展 Model Hardware Standard，准备开源** Model Hardware Standard 让 agent 通过统一接口操作物理设备，Arm 帮它从单台设备扩展到大规模设备群，AWS 正在 Strands Agents 中加入支持。 [Anthropic News](https://www.anthropic.com/news/model-hardware-standard-arm)
