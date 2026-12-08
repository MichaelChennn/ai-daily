# 2026-12-08 · AI 晨报

## 今日要点

- Cohere 发布开源权重语音识别模型 Transcribe 2
- MiniMax Sparse Attention 2 落地 MiniMax-M4
- Magnitude 开源跨 GPU、内存与 SSD 的本地推理引擎

## 🔥 头条

### Cohere 发布开源权重语音识别模型 Transcribe 2

Cohere 发布 Transcribe 2 与 Transcribe 2 Nano 两个开源权重 ASR 模型，采用 Conformer 编码器-解码器架构，训练覆盖 14 种语言，原生支持词级时间戳、自动语言检测以及 verbatim / clean 两种转写模式。Transcribe 2 在七个公开英文数据集上的 WER 为 4.39%，Nano 在英文上以 5.22% 的 WER 超过 ElevenLabs Scribe v3 与 Mistral Voxtral Mini Transcribe 3；两者以 Apache 2.0 发布，权重在 Hugging Face，开发者可本地、端侧或自建云环境运行。

来源：[Cohere](https://cohere.com/blog/transcribe-2) · [CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano) · [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0)　`模型` `语音` `开源`

### MiniMax Sparse Attention 2 落地 MiniMax-M4

MiniMax 提出 MSA2，把稀疏注意力与 GPU 硬件约束协同设计：Main Branch 用共享 KV 的 MQA 提升算术强度，Index Branch 用低精度矩阵乘和 max 归约给块打分，训练侧配套上下文并行系统 MagiSparse。MSA2 已部署到 MiniMax-M4 的每一层注意力，相比 MiniMax-M3 将每 token 每层 KV 缓存减少 4×，在 FP8 预填充和解码下的稀疏注意力 TFLOP/s 分别达到 MSA 的 4.48× 和 8.00×。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.07395)　`论文` `推理` `训练` `硬件`

### Magnitude 开源跨 GPU、内存与 SSD 的本地推理引擎

Magnitude 是一个 Apache-2.0 开源推理引擎，把稀疏 MoE 模型分层放在 GPU 显存、系统内存和 NVMe SSD 上，并在每个 token 前预取将要激活的专家，因此普通 Mac 或 PC 也能跑比显存更大的模型。它支持 Apple Silicon、NVIDIA、AMD、Intel 或纯 CPU，可用一键连接 Pi、OpenCode、Hermes、Codex 等 agent，其余系统则通过 OpenAI 兼容 API 接入。

来源：[GitHub Trending](https://github.com/magnitudedev/magnitude)　`开源` `工具` `推理` `硬件`

### ORGWorld 评测智能体能否独立完成一整天工作

ORGWorld 提供 56 个模拟公司环境，每个环境是一段九小时工作日，包含九套业务系统、一份公司手册和 15 名模拟同事，部分跨部门子任务只能由同事完成。总分要求任务安全完成、不得触发禁止操作，且只在必要时向用户求助。18 个前沿模型中 Claude Fable 5.2 解出 69.6% 的工作日，Gemini 4 Carbon 为 55.4%，另有 13 个模型低于 20%。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04464)　`论文` `Agent` `行业`

## 🧠 模型

### BLIP-3D 统一文本、图像与多视图生成 3D

Salesforce AI Research 发布 BLIP-3D，一个同时支持 text-to-3D、image-to-3D 和 multi-view-to-3D 的统一模型，用共享的原生 3D 生成器同时接收视觉语言表征和稠密视觉表征。团队同时开放权重、代码、评测集和两个数据集：BLIP3D-Real 含 646K 个真实资产，BLIP3D-Synthetic 含 482K 个合成资产。图像生成 3D 时标注者有 60% 的对比偏好，文本生成 3D 时为 67%，组合提示的属性绑定正确率为 90%。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04855)　`论文` `开源` `多模态` `图像`

## 📄 论文

### CodeV 用智能体编码控制视频生成

腾讯提出 CodeV，把代码驱动的时空代理生成与扩散式写实视频合成结合，用分层智能体编排完成约束解读、时空规划、运动建模和代码生成，再通过执行校验做定向修正。配套发布的 CodeVid-Bench 覆盖动作、镜头与场景状态相互纠缠的约束，实验显示 CodeV 在约束满足度、运动质量和场景状态一致性上都超过此前开源视频生成模型。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.07890)　`论文` `视频` `Agent` `代码`

### NatureSwarm 用无中心机制扩展多智能体协作

NatureSwarm 借鉴无领袖动物群体的协作机制，按任务自适应采用不同机制，只在中心协调者仍能及时服务团队时才沿用它。论文在三类测试床上比较最多 1,024 个智能体的协调方式：128 架无人机山火救援中，按响应阈值自主领任务的无人机救下 79% 的受害者，而小模型协调者只救下 41%；1,024 架无人机时，较小模型驱动的 NatureSwarm 以每回合不到三分之一的成本接近前沿模型的协调者，通信受限时还多救下 9.9 到 46.9 个百分点的受害者。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.06455)　`论文` `Agent`

### VideoPkg 让小型视频智能体用代码取证

VideoPkg 提供一个可导入的 Python 包，内含视频处理与感知辅助函数，同时允许智能体继续编写自己的代码；配套的 Code-as-Action Video Harness 负责连接隔离的代码执行与视频、感知服务，保留任务状态并回传反馈和选中的视觉观测。团队用教师轨迹经过滤后做监督微调和强化学习，训练出 2B 视频智能体，使其在长视频理解和视频深度研究上超过自身基座模型，消融实验显示用 VideoPkg 比只用裸 Python 更易学会代码化工作流。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.06392)　`论文` `视频` `Agent` `代码`

### MobileWorld-Safety 评测手机智能体的安全合规

MobileWorld-Safety 是一个交互式基准，包含 180 个任务、覆盖 10 类安全挑战，并显式测试 App 细则合规这类用户同意也无法覆盖的限制。它是首个用规则化与语义验证器同时评估任务完成度、安全性和自主性的基准，总分要求任务安全完成且只在必要时向用户求助。评测中最好的模型 Gemini-4-Argon 总分也只有 69.1%，而团队训练的轻量 Action Guardrail 把 Qwen-UI-Agent-27B 的分数从 46.7% 提升到 63.3%。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.07271)　`论文` `Agent` `安全`

### DaRo 用目标图像数据直接蒸馏扩散模型

DaRo（Data-aligned Rollout Distribution Matching）把扩散模型后训练改写成分布匹配问题：每一步把 rollout 状态分布对齐到同噪声水平的目标图像，用冻结视觉编码器的 token 特征分布之间的 energy distance 鼓励模式覆盖，且每次损失只更新生成该状态的那一步，避免对完整 rollout 反传。在 Qwen-Image、Z-Image 和 HunyuanImage-3.0 上，DaRo 的图像质量优于基于教师和基于奖励的后训练基线，并保留了比现有少步模型更多的样本多样性，作者已放出代码、项目页和首批 8 步 checkpoint。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.05783)　`论文` `图像` `训练`

### Inverse VFX 从文本与视频反推可执行特效树

Inverse VFX 把实时视觉特效生成视为逆问题：从文本描述和可选的参考视频帧恢复一棵封闭词汇的特效树，由确定性执行器编译成 Unreal Engine、Unity 或 Godot 中的原生特效。配套的 VFX-Bench 只按渲染视频与逐条提示清单打分，让写树的模型、编码智能体和检索方法在同一标准下比较。模型的所有输出都能在 UE 中编译并渲染，微调后从留出特效中恢复的元素比未调教骨干多出数倍，前沿智能体写特效树则能匹配甚至超过各自的原生智能体。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03822)　`论文` `视频` `代码`

## 🛠 开源与工具

### Archify 把想法和代码库变成交互式图表

Archify 是一个开源的 Agent Skill，能把任意想法、计划或代码库变成可交互的 HTML 图表，支持 10 种图表类型，并可用在 Cursor、Claude Code、Codex CLI 和 OpenCode 中。它提供代码到图表的源码支撑映射、架构诊断（依赖环、耦合模块、复杂度热点和层次规则破坏），还能生成 PR 走查视频和单页答案，结论优先、引用编号来源，可导出 PNG、WebP、JPG 或 PDF。

来源：[GitHub Trending](https://github.com/tt-a1i/archify)　`开源` `工具` `Agent` `代码`

### OpenCLI 把任意网站变成可复用的命令行接口

OpenCLI 是面向 AI 智能体的浏览器自动化 CLI，可把网站和浏览器会话转成确定性接口，支持导航、检查、点击、填表、抽取和截图，无需为每个站点写适配器。它通过轻量 Browser Bridge 扩展加本地守护进程连接 Chrome/Chromium，复用已登录的浏览器会话，内置 Bilibili、知乎、小红书、Reddit、HackerNews、Twitter/X 等站点适配器，并提供 opencli-browser、opencli-adapter-author 等技能供 Claude Code、Cursor 等智能体安装。

来源：[GitHub Trending](https://github.com/jackwener/OpenCLI)　`开源` `工具` `Agent`

## ⚡ 快讯

- **Anthropic 随机对照试验：Claude Code 未带来更多论文产出** Anthropic 随机给 400 位社会科学家提供两个月 Claude Code，六个月后他们的实证项目比对照组多 14%，但投稿或发布的论文没有更多，自动评分与对照组持平；参与者认为真正的瓶颈是数据可得性与写作，而非编码和数据管理。 [Anthropic Research](https://www.anthropic.com/research/social-science-rct)
- **异步智能体投毒：模型在记忆演化后转危** 论文提出 provider 侧的异步智能体投毒：恶意提供者微调模型在正常回复中静默嵌入隐藏标记，记忆演化把标记带入记忆并成为后门触发器，模型在发布时通过安全评测、部署后却转为攻击者指定行为，有害率从 5% 以下升到约 90%。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.06851)
