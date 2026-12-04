# 2026-12-04 · AI 晨报

## 今日要点

- Qwen4-35B-A3B 发布：原生多模态 MoE，1M 上下文，transformers、llama.cpp、vLLM 等 day-0 支持。
- MiniMax-M4 公布技术报告：2.74T 总参数、66B 激活，原生多模态开源权重模型，权重即将发布。
- Google Research 发布 MedGemma 2：基于 Gemma 4，支持原生医疗工具调用，提供 26B MoE 与 E4B 两种规格。

## 🔥 头条

### Qwen4-35B-A3B 发布：1M 上下文原生多模态 MoE

阿里 Qwen 团队在 Hugging Face 发布 Qwen4-35B-A3B，原生支持文本、图像和视频输入，1M token 原生上下文窗口，采用 Apache-2.0 许可。模型采用 Gated DeltaNet 与 Qwen Sparse Attention 混合架构，提供 BF16、FP8、OMLX 和 GGUF 量化版本，transformers、llama.cpp、vLLM、SGLang、MLX 等已提供 day-0 支持，开发者可直接用 pipeline 或 auto classes 跑推理。

来源：[Hugging Face Blog](https://huggingface.co/blog/qwen4) · [GitHub Releases](https://github.com/huggingface/transformers/releases/tag/v5.26.0) · [Hugging Face Trending Models](https://huggingface.co/Qwen/Qwen4-35B-A3B)　`模型` `多模态` `开源`

### MiniMax-M4 技术报告：2.74T 参数开源权重多模态 MoE

MiniMax 发布 MiniMax-M4 技术报告，称其为开源权重的原生多模态 MoE 模型，总参数 2.74T，每 token 激活 66B，支持 1M token 上下文。模型引入 MiniMax Sparse Attention 2（MSA2）与 MFlashKV，可把运行时 KV cache 直接卸载到 SSD，并在长程编码与 Agent 任务上取得有竞争力的表现，权重即将发布。

来源：[GitHub](https://github.com/MiniMax-AI/MiniMax-M4)　`模型` `多模态` `开源`

### Google 发布 MedGemma 2：支持原生医疗工具调用

Google Research 发布 MedGemma 2，基于 Gemma 4 构建，加入原生医疗工具调用与 grounding 能力，提供 26B MoE（每 token 激活 4B 参数）和 Effective 4B（E4B）两种规格，分别面向服务器与端侧设备。官方报告其在 MedAgentBench、AgentEHR、MedCalc-Bench 等工具调用评测上相对 Gemma 4 有提升，并提供 Hugging Face Transformers、vLLM、Ollama、llama.cpp、MLX 等部署与微调支持。

来源：[Google Research](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/) · [google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it) · [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)　`模型` `工具` `行业`

### Mistral 发布物理基础模型 Crashtral

Mistral 推出 Forged 系列的首个物理基础模型 Mistral Crash Dynamics（简称 Crashtral），可在数秒内预测车辆正面碰撞中的结构形变，并把学到的碰撞物理迁移到其他车型。其最大版本为 1.5 billion 参数，训练数据来自 40,000 次整车碰撞有限元仿真，官方称结构形变预测达到毫米级精度；当前为早期预览，开放权重计划于 2027 年 1 月在 Hugging Face 发布。

来源：[Mistral AI News](https://mistral.ai/news/mistral-crash-dynamics/)　`模型` `行业` `工具`

### Apple 研究团队发布 FastFrames：视频生成进入交互延迟

Apple 机器学习研究团队发布 FastFrames，一族快速自回归视频扩散模型，把视频生成推到交互式延迟水平。研究团队剖析推理流水线后发现，VAE 解码和 KV cache 更新等常被当作固定实现细节的环节占了端到端推理延迟的一半以上，因此改用轻量替代方案：1.3B 版本在单张 B200 上每帧 36 ms（28 responses per second），14B 版本在 8× B200 节点上每帧 45 ms，视频、代码和模型权重均已开放。

来源：[Apple Machine Learning Research](https://machinelearning.apple.com/research/fastframes-video-generation)　`论文` `视频` `推理`

## 🧠 模型

### Molmo 3 发布：开放视觉语言模型补齐 3D 感知

Molmo 3 是一个结合场景几何理解、3D grounding 与空间/具身推理的开放视觉语言模型家族，保留 Molmo 2 的通用图像与视频理解能力。Molmo 3 能用点、分割掩码或 3D bounding box 定位物体，并可把深度图作为输入；官方同时开放 4B 与 8B 权重、训练数据和训练代码，方便机器人、AR 等方向的研究者复现与定制。

来源：[Hugging Face Blog](https://huggingface.co/blog/allenai/molmo3) · [Ai2](https://allenai.org/blog/molmo3)　`模型` `多模态` `开源`

### MiniCPM5-15B-A2.5B：面向端侧 Agent 的稀疏 MoE

OpenBMB 发布 MiniCPM5-15B-A2.5B，这是 MiniCPM5 系列中面向端侧 Agent 的稀疏 MoE 模型，提供 BF16、GGUF、MLX、GPTQ 等多种格式。官方称其在 iPhone 18 Pro Max 上解码速度可达 52 tokens/s，显存占用约 3 GB 时为 30 tokens/s，并兼容 Codex、Claude Code 等 Agent harness，可在手机和 PC 上本地完成规划、调用工具等任务。

来源：[Hugging Face Trending Models](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)　`模型` `Agent` `开源`

### VisionPsy2：Tether AI Research 的 sub-1B 端侧 VLM

Tether AI Research 发布 VisionPsy2，包含约 850M 的 VisionPsy2-850M 和经剪枝压缩得到的约 490M 版本 VisionPsy2-490M，主打端侧视觉语言任务。官方称 850M 版本在 Galaxy S26+ 上用 1.2 GB 内存、4 秒内给出回答，490M 版本保留 88% 性能同时快 23%、省 36% 内存；两个模型以 Apache 2.0 发布权重，提供 safetensors 与 GGUF，可在 Transformers、vLLM、llama.cpp 和 QVAC SDK 上运行。

来源：[Hugging Face Blog](https://huggingface.co/blog/qvac/visionpsy2-blog)　`模型` `多模态` `开源`

## 📄 论文

### EmbodiVerse：面向开放世界具身的大规模基准

MirroS 团队发布 EmbodiVerse，这是聚焦开放世界具身形态与任务场景的大规模基准，包含 1,000 个任务、覆盖 143 种具身形态，并通过 real-to-sim 流水线构建。基准还引入配置信息缺失、传感器故障、执行器故障等实际部署中的扰动，用来评估模型对陌生具身的适应能力；实验显示前沿基础模型已出现一定程度的具身感知与在线识别，但在精确接触控制和动态稳定上仍有明显差距。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04362)　`论文` `Agent` `多模态`

### Beers：在预训练 VLM 上实现像素空间生成

百度研究院提出 Beers，一个端到端的统一多模态模型，直接保留预训练视觉语言模型的视觉编码器和语言主干，在理解、生成与编辑之间共享多模态计算，而不依赖独立扩散骨干或额外 VAE 表示。为应对直接预测 RGB 的挑战，Beers 在 gated detail-residual 通路中加入 Dimension Bottleneck，并在像素预测头追加三个 Transformer block，再配合预训练期 Masked Image Reconstruction 与指令编辑持续共训来缓解任务冲突。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03216)　`论文` `多模态` `图像`

### WeGen2：原生像素空间的统一多模态创作模型

腾讯团队提出 WeGen2，一个把文本、图像及其上下文统一起来的原生像素空间多模态创作基础模型。模型采用 Asymmetrical Mixture-of-Transformer（A-MoT），用不对称注意力与专家设计分别服务理解与生成分支，并提出 Progressive Heterogeneous Training（PHT）范式，分阶段用异质任务类型和递进视觉分辨率优化；参数规模为 61B 总参数 / 7B 激活参数，代码、BF16 权重与在线 demo 已开放。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.01618)　`论文` `多模态` `图像`

### Neso：强化学习解锁 LLM 机器人操作能力

MolinX 发布 Neso，一个 4B 与 27B 规格的开放权重机器人使用 Agent（RUA）家族，直接从任务指令、视觉观测和机器人状态输出末端执行器命令。Neso-27B 仅靠 LIBERO-Spatial 仿真交互训练、不使用专家示范或外部动作策略，训练后成功率从 0.2% 提升到 70.6%；蒸馏成功轨迹后训练的 4B 模型达到 71.6%，27B 模型在 LIBERO-Plus 与 LIBERO-PRO 的 Spatial 子集上分别为 67.8% 与 68.2%。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.02557)　`论文` `Agent` `训练`

### DiffusionPOND：少步扩散模型的在线强化学习

腾讯游戏 CEE 团队提出 DiffusionPOND，一个面向少步生成模型的在线强化学习框架，仅依赖黑盒奖励和对不断演化策略的 rollout 做分布匹配，不依赖预训练教师、奖励梯度或显式似然。方法把 rollout 分为正负分布，将在线与负分布的混合匹配到正目标；在 SD3.5-M-Turbo 的 NFE = 4 文生图上领先七项指标中的六项，在 Wan2.1 的 NFE = 4 文生视频上 1.3B 取得 84.25 的 VBench 分数。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03900)　`论文` `训练` `视频`

### FantasticML：专家验证的 ML 研究 Agent 基准

加州大学伯克利分校团队发布 FantasticML，一个由领域专家验证的基准，包含 48 个任务，覆盖 2026 年各 ML 子领域中最重要且最活跃的研究问题。每个任务都会复现当前最强竞争方法以重新确定前沿，并让 Agent 可以改动问题相关的任何部分以考验抗 reward hacking 的能力；结果显示前沿 LLM 提出的方法在几乎所有任务上超过人类当前水平，但普遍偏重广度而非深度。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03329)　`论文` `Agent` `训练`

### PaddleOCR-VL-1.8：文档解析提速并扩展语言覆盖

PaddlePaddle 发布 PaddleOCR-VL-1.8，延续该系列的两阶段设计和 0.9B 识别模型，重点解决拍摄或形变页面的版面错误与识别器少见的长尾内容。新的版面模型 PP-DocLayoutV4 预测四边形框、估计页面几何用于矫正，并通过联合建模 successor 与 precedence 关系排序元素；官方报告在 OmniDocBench v1.6 得分 97.44，在单张 A100 GPU 上解析速度为 4.34 pages per second。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04209)　`论文` `多模态` `工具`

### MemRSI：递归策略—框架进化的自我改进记忆 Agent

Meta 团队提出 MemRSI，一个通过递归策略—框架进化学习自我改进记忆 Agent 的框架：记忆管理器先诊断自身失败，再改写其 harness，只有当后续学习确实提升记忆效用时才保留该修改。在三个多模态长期对话记忆基准上，MemRSI 的平均 judge score 相对最强受控基线提升 8.6 分；仅在 Mem-Gallery 上训练的策略在全部七个未见评测设定中也都有提升，最高 11.3 分。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.36706)　`论文` `Agent` `训练`

## 🛠 开源与工具

### Gemini API 支持会话中途更新系统指令与工具

Google 在 Gemini API 的 Interactions API 中以预览形式推出 mid-conversation instructions：开发者可在对话中途通过 system_input 步骤更新系统指令或工具，同时保留之前的 prompt cache。新的 system_input 与顶层系统指令拥有同等权限并优先于用户消息，可用 added_tools 和 removed_tools 增删函数工具（目前仅支持函数工具，不支持 MCP server tools），因此长会话 Agent 无需重发全部历史即可调整规则与权限。

来源：[Google AI Blog](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/)　`工具` `Agent` `产品`

### Codex CLI 0.174.0：新增 Cloud 会话与工作区布局

OpenAI Codex 发布 0.174.0（rust-v0.174.0），可用 codex --cloud 发起 Cloud 会话、用 codex resume --cloud 恢复，并通过 --env 选择环境。终端可在 Agent Command Center 中并排浏览本地与已连接的 Cloud 任务，支持在聊天旁查看 /diff 与打开文件引用；此外还新增推理摘要级别选择（Auto、Concise、Detailed、None）、/status 分页报告与 Vertex AI 及自定义网关登录引导。

来源：[GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.174.0)　`工具` `代码` `Agent`

## ⚡ 快讯

- **KEEP：按请求动态剪枝 MoE 专家** KEEP 按请求动态选择保留的专家，把 MoE 剪枝推到 50% 稀疏度以上仍保持精度：50% 时保留 geq99% 稠密精度，75% 时保留 90-97%，解码吞吐最高提升 3 倍。 [Hugging Face Daily Papers](https://huggingface.co/papers/2611.36547)
- **3AGameFactory-GameBench：全流程游戏开发基准** 该基准把游戏生产拆成白盒构建、独立资产生成、试玩与改进三阶段；当前系统仍难稳定产出完整复杂游戏，高质量独立资产也不保证能集成进可玩的游戏。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.01413)
- **PrevisWorld：多层级 3D 预演的 Agent 视频创作基准** PrevisWorld 用三个代理层级（L1 空间 blockout、L2 带关节动作、L3 精细部件几何）拆解代码 Agent 构建 Blender 场景并渲染代理动画的流程，覆盖 205 个任务。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.02018)
- **GameSWE：在真实游戏运行时中评测编码 Agent** GameSWE 取自 12 款游戏的 150 个修复与构建任务，提交需在真实运行时通过 fail-to-pass 与 pass-to-pass 测试；最好 Agent 也只解决 69.0% 任务。 [Hugging Face Daily Papers](https://huggingface.co/papers/2611.39516)
