# 2026-12-05 · AI 晨报

## 今日要点

- MiniMax M4 发布：原生多模态，2.74 trillion 总参数、66 billion 激活参数、1-million-token 上下文，并公开了 MSA2 注意力与 MFlashKV 的工程细节。
- SGLang 1.0 发布，引入 sgl-router 0.1.0 与实验性 Rust 前端服务栈，并对 0.5 系列的配置项做了破坏性清理。
- AI2 发布 DR Tulu 2，用 DR-Anything 构造模拟检索环境做长程 RL，把每次 rollout 的搜索等待时间缩短 233-fold。

## 🔥 头条

### MiniMax 发布 M4：2.74 trillion 参数原生多模态模型

MiniMax M4 是原生多模态模型，总参数 2.74 trillion、每 token 激活 66 billion、上下文窗口 1-million-token。所有 68 个注意力层采用稀疏注意力机制 MSA2，配合 MFlashKV 把 KV cache 卸载到 SSD，使每 token 的 KV cache 需求相比上一版本减少 4×，预填充与解码吞吐分别提升 4.48× 和 8×。对开发者而言，这套围绕异构芯片与 HBM 容量约束设计的思路，可以直接参考到长上下文推理服务的优化中。

来源：[MiniMax Blog](https://www.minimax.io/blog/m4)　`模型` `推理` `多模态`

### SGLang 1.0 发布：统一 Rust 路由与实验性 Rust 服务栈

SGLang v1.0.0 整合了 0.5 系列的能力，并引入 sgl-router 0.1.0 取代原有的 sgl-model-gateway，同时提供覆盖几乎全部 Python 服务端 HTTP API 的实验性 Rust 前端（默认关闭）。1.0 会直接拒绝无法兑现的配置、移除 0.5 中已弃用的选项，并要求管理路由单独配置 --admin-api-key，升级时可能需要调整启动命令。

来源：[GitHub Releases](https://github.com/sgl-project/sglang/releases/tag/v1.0.0)　`工具` `推理` `开源`

### AI2 发布 DR Tulu 2：全模拟环境训练的深度研究 Agent

Ai2 提出 DR-Anything 框架，把文档集合与少量种子扩展成研究任务和模拟搜索环境，并用它在通用网页检索、金融和科学三个领域构造训练环境。本地检索让每次 rollout 的搜索等待时间缩短 233-fold，且训练出的 DR-Tulu2-4B 在 10 个深度研究基准中的 9 个上达到开源 Agent 的最好水平。这条路径对想规模化做长程 RL、又受限于实时搜索 API 成本与速度的团队很有参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.02821)　`Agent` `论文` `开源`

### Google 提出 Commitment tuning：无标注推理链也能训推理模型

Google 研究团队提出 J_Q 损失族，用单一 commitment 参数 q 在 RLVR（q = 0）与对数边缘似然（q = 1）之间做插值，q 控制每个样本梯度的放大倍数。由此得到的 GARL 算法只需输入-输出对即可单阶段训练：训练时模型采样推理链并按样本放大 RL 梯度，无需人工标注的推理过程。实验显示在冷启动区间高 q 值的梯度放大会让模型突破 RLVR 无法起步的困境，对做后训练、尤其是拿不到高质量推理轨迹的团队有直接借鉴意义。

来源：[Google Research](https://research.google/blog/commitment-tuning-training-reasoning-models-without-annotated-rationales/)　`论文` `训练` `推理`

## 🧠 模型

### Ai2 发布 Molmo 3：开放权重的 3D 空间理解视觉语言模型

Ai2 推出 Molmo 3 视觉语言模型家族，把场景几何理解、3D 定位与空间/具身推理整合进同一个模型，同时保留 Molmo 2 的通用图像与视频理解能力。官方发布了 Molmo 3 4B 与 8B 的权重、训练数据和训练代码，并新建 11 个数据集，训练共使用 22.32 million 条独立样本。开发者可直接用它的 pointing、分割和深度图输入能力做机器人、增强现实和 3D 重建类应用。

来源：[Ai2](https://allenai.org/blog/molmo3)　`模型` `多模态` `开源`

### MiniMax 公开 Forge V2.0：万卡规模的 Agentic RL 系统

MiniMax 发布 Forge V2.0，这是支撑 M4 的大规模强化学习框架，可在 3T 参数、1M 上下文和 10,000 卡集群规模上运行 Agent RL。系统包含预测式 rollout 调度、EPD 分离、统一 Checkpoint Service 与独立的 AFlow agent 框架，并在 M4 上把 P/D 热切换耗时控制在 5–10 秒。文中称预测式 rollout 调度相比固定 P/D 划分把有效 rollout 吞吐提升了 51%。

来源：[MiniMax Blog](https://www.minimax.io/blog/forge-v2)　`Agent` `训练` `工具`

## 📄 论文

### Recurloop Transformer：在深度与 token 两个维度上做叠加

Recurloop Transformer 把纵向深度循环与横向跨 token 状态循环统一到同一套共享权重骨干中，并通过门控 RMS 重缩放反馈、非对称双流复用和周期性多遍调度来避免 token 身份与所携带历史之间的表征冲突。在 113M-1.3B 参数规模上，作者报告其相对标准和循环基线在相同 tokens 与 FLOPs 下均更优，最高达到 2.39x 的 FLOP 效率。论文同时开放了 113M–1.3B 模型、130B token 数据与代码。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03907)　`论文` `训练` `推理`

### Time to Ground：GUI 定位能否达到人类效率

OpenDataLab 提出 ScreenSpot-Efficiency（SS-E）基准，包含来自真实屏幕录像的 9,160 个任务、36 类场景，并联合评估准确率与延迟的 H-GATE 指标；评测覆盖 5 个基准、7 种 GPU 类型、14 个模型家族、38 个模型和 87 种推理配置。结果显示，SS-E 上最好的模型 Qwen3.5-397B-A17B 拿到 43.0 H-GATE，而人类专家为 66.2，扩展思考和放大通常会降低效率。该基准可作为 GUI Agent 选型和响应延迟预算的参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.41659)　`论文` `Agent` `评测`

### PuzzleMixEscape：多模态模型的探索与行动鸿沟

PuzzleMixEscape 是一个交互式 3D 密室逃脱基准，包含 94 个关卡、六类核心能力和四个难度等级，用于区分 Agent 是没找到线索、没推理出来，还是没执行到位。评测显示，六个前沿多模态模型在线索局部化时逃逸率最高可达 81.8%，但在复杂谜题叠加大量探索时骤降到 9.1%，而人类玩家能通关全部关卡。作者提出的 CoordMem 记忆架构通过选择性暴露任务相关上下文，把逃逸率提升 +4.2%，而倾倒全部记忆则没有收益。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.00725)　`论文` `Agent` `多模态`

### Seoul World Model 2：从自然语言生成城市级情景模拟

NAVER AI Lab 提出 Seoul World Model 2（SWM2），把城市情景模拟的决策权交给 Agent：从自然语言查询出发，检索地形与建筑等地理记录，推导情景约束并规划符合场景的相机路线，再由世界模型合成动态视频。相比前代 SWM1，SWM2 的街景 FVD 降低 27.3%，航拍相机误差也明显下降，并在评测的视频世界模型中取得最好的模拟表现。它对做城市仿真、数字孪生或合成数据生成的团队有参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.05086)　`论文` `视频` `Agent`

### Agentic Geometric Perception：让编码 Agent 搜索几何感知流程

NVIDIA 提出 Agentic Geometric Perception，把几何感知建模为一种用测试时计算搜索推断流程本身的形式。实现方式很轻量：一个现成的编码 Agent 拿到图像或视频、自然语言任务描述和已有方法作为工具，为每个样本写出并执行专门程序，无需任务特定训练。在覆盖相机与物体位姿估计、点跟踪和视角合成等 12 个任务上，这一最小实现超过了最强现有方法。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.06322)　`论文` `Agent` `多模态`

## 🛠 开源与工具

### llama.cpp v1.1.1：新增 Qwen4-35B-A3B 等模型支持

llama.cpp v1.1.1 新增 Qwen4-35B-A3B、1.1T MoE 的 Amazon-FMR/Ergo、clef-omni、Apertus v1.5 文本支持和 MiniCPM5 MoE，并把决策模型批处理 API 改写为 pool spans 与 attention scopes。服务端新增了内置 shell 工具的后台任务、/tools/tasks 路由，以及 GET /tools 中的 mcp_server 与 Anthropic /v1/messages 响应中的耗时信息；底层 ggml 同步升级到 v1.2.0。

来源：[GitHub Releases](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)　`工具` `开源` `推理`

### USDCraft v2：自改进的物理类型化物体生成

NVIDIA 提出 USDCraft v2，把日常物体生成建模为带物理类型的程序化建模任务，由编码 Agent 维护一个自我改进循环，把模拟失败的修复沉淀进系统并影响后续所有物体。Agent 为每个部件写出可执行的部件程序，部件被标注为刚体、杆、壳体或体积并通过耦合连接；作者还构建了 DailyAct 基准来测试生成资产的稳定性与功能。团队同时开放了 USDCraft-Daily-10K 这套可直接载入 Isaac Sim 的 OpenUSD 资产库。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03411)　`工具` `Agent` `开源`

## ⚡ 快讯

- **Anthropic 公开预训练 loss 曲线讨论前沿节奏** Anthropic 的 Jared Kaplan 公开预训练 loss 曲线，认为 loss 作为节流指标有三处缺陷：大规模 RL 带来能力大涨却几乎不改变 loss、loss 容易被博弈，而且只限制预训练会激励实验室加大 RL 投入。 [Anthropic Research](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
- **AI 生成的矩阵乘法论文顺带解决了布尔电路下界问题** OpenAI 上周发布的 AI 生成论文本意是求矩阵乘法步数，却给出了 element distinctness 问题的首个已知超线性下界，而这正是理论计算机科学中的长期开放问题。 [newscientist.com](https://www.newscientist.com/article/2602472-openai-solved-a-huge-problem-in-computer-science-and-didnt-even-notice/)
- **Ollama v0.40.21 上线 Qwen4-35B-A3B** Ollama v0.40.21 带来 Alibaba 的 Qwen4-35B-A3B，读者可以在本地直接拉取运行这一 MoE 模型。 [GitHub Releases](https://github.com/ollama/ollama/releases/tag/v0.40.21)
