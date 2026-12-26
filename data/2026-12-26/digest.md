# 2026-12-26 · AI 晨报

## 今日要点

- inclusionAI 开放 Ling-3.3-flash 权重：560B 总参数、25B 激活的原生多模态 MoE，支持 1M token 上下文。
- vLLM v0.36.0 发布，含 1,055 个提交，新增 Qwen4 MoE 等模型支持和多项 KV cache 改进。
- Artificial Analysis 评测中 Claude Opus 5.6 (max) 以 65 分登顶 Intelligence Index。

## 🔥 头条

### inclusionAI 开放 Ling-3.3-flash：560B 多模态 MoE

Ling-3.3-flash 是原生多模态 MoE 模型，560B 总参数、每 token 激活 25B，支持文本、图像和视频输入与 1M token 上下文，以 MIT 许可发布。模型卡称它在 Artificial Analysis Intelligence Index v5.1.1 上得 41 分，比同规模的 Ling-3.2-flash 高 11 分。需要可自部署、长上下文多模态开放权重的团队可以评估，模型卡附有 SGLang 和 vLLM 部署方法。

来源：[Hugging Face Trending Models](https://huggingface.co/inclusionAI/Ling-3.3-flash)　`模型` `开源` `多模态`

### vLLM v0.36.0 发布，新增 Qwen4 MoE 等模型支持

vLLM v0.36.0 包含来自 427 位贡献者的 1,055 个提交，新增 Qwen4 MoE（覆盖 NVIDIA、AMD ROCm 和 Intel XPU）、Molmo3、Cohere Transcribe 2.0 等模型支持。KV cache 方面加入 Hopper 上经 FlashAttention 4 的原生 FP8-KV 注意力，以及全注意力层 NVFP4 KV cache。自建推理服务的团队升级后可直接使用这些模型和量化 KV 选项。

来源：[GitHub Releases](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)　`工具` `推理` `开源`

### Artificial Analysis：Claude Opus 5.6 登顶智能指数

Artificial Analysis 评测显示，Claude Opus 5.6 (max) 在 Intelligence Index 上得 65 分，比此前第一的 Fable 5.2 高 3 分，比 Opus 5.5 高 10 分；Sonnet 5.6 (high) 以 54 分、$1.40 位于成本前沿。选型时可把这份第三方成绩与各档推理强度的成本一起参考。

来源：[artificialanalysis.ai](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6) · [HN 讨论](https://news.ycombinator.com/item?id=51056347)　`模型` `行业`

## 🧠 模型

### Neuphonic 发布端侧 TTS 模型 NeuTTS Mini 1

NeuTTS Mini 1 是在手机、笔记本和服务器本地运行的小型语音合成模型，下载约 80 MB，支持九种语言、流式输出、词级时间戳和几秒音频的声音克隆，只用处理器、无需 GPU 和 PyTorch。许可为 NeuTTS Open License 1.1，下载前需同意条款。适合需要离线、低延迟语音输出的移动端和嵌入式应用。

来源：[Hugging Face Trending Models](https://huggingface.co/neuphonic/neutts-mini-1)　`语音` `模型`

### Meta 发布 ActionMeshV2：按视频动作驱动 3D 资产

ActionMeshV2 让网格或 3D Gaussians 资产跟随一段视频的动作，它把资产分解为固定外形和 128 个形变节点，只生成节点运动，因此能扩展到长视频。权重在首次运行时自动下载，需要 NVIDIA GPU，许可为 FAIR 非商业研究许可。做 3D 动画或游戏原型的开发者可以用它从参考视频生成动画。

来源：[Hugging Face Trending Models](https://huggingface.co/facebook/ActionMeshV2)　`图像` `开源`

## 📄 论文

### 论文：把每个 token 的 KV 压成 2 KB 并直接注意

论文把一个 token 所有层的 key 和 value 压缩 64-72 倍，成为一个共享的 2 KB int4 编码，并在融合的 Triton kernel 中直接对其做注意力，不解包回 bf16；模型权重冻结，编码器在单卡上几小时训完。在 Qwen3-4B 和 Llama-3.1-8B-Instruct 上保留 98.8-99.3% 的 LongBench 精度，单张 24 GB L4 可同时跑 64 条 32k 序列。长上下文推理受显存限制的场景值得关注。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.40502)　`论文` `推理`

### RSIBench：测试 agent 能否改进自己的 harness

RSIBench 让 agent 在权重不变的情况下，根据任务轨迹反复修改自己的开源 Pi harness，并在留出任务上评估最终 harness。在 7 个模型、100 个任务上，Claude Opus 5 的 RSI lift 为 +8.33 个百分点，GPT-5.5 只有 +0.55。结果提示自动优化 harness 的收益因模型而异，评估时必须看留出集。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.41450)　`论文` `Agent`

### LLaVA-OneVision-2.5：按编码代价选帧的流式视频模型

LLaVA-OneVision-2.5 是 4B 和 9B 多模态模型，用视频码流的编码代价做 token 化，支持最高 30 fps 的全帧率流式理解，离线和流式共用一套权重。OV2.5-9B 在 23 个离线视频基准中的 22 个上超过均匀抽帧的 Qwen3.5-9B，在 OVO-Bench 上得 72.0。做电脑操作 agent 或具身应用、需要连续视频输入的团队可以参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.38897)　`论文` `多模态` `视频`

### ReSink：修复混合模型驱逐 KV 后的复读问题

论文发现混合线性循环与注意力的模型在驱逐历史 KV 但保留循环状态时会陷入严重复读，原因是边界 token 的注意力 sink 被抹掉。ReSink 是免训练规则，只让边界 token 从零线性状态计算，延迟开销低于 0.7%，可直接集成进未修改的 vLLM 和 SGLang。部署混合架构长上下文模型的团队可以直接试用。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.32186)　`论文` `推理`

## 🛠 开源与工具

### Pydantic 开源 Monty：Rust 写的 AI 代码沙箱

Monty 是用 Rust 编写、专门运行 LLM 生成代码的 Python 沙箱，开源版以 MIT 许可作为包安装，另有托管在 Pydantic Logfire 的 Agent Sandboxes。从运行中的池里新建一个开源版沙箱不到 1ms，而沙箱服务约 1500ms；沙箱内没有文件系统、环境变量和网络。需要让 agent 执行代码又不想上容器的场景可以用它。

来源：[GitHub Trending](https://github.com/pydantic/monty)　`工具` `安全` `代码`

## ⚡ 快讯

- **3DGameAgentBench：多轮需求变更下评测编码 agent** 基准跟踪 65 个浏览器 3D 游戏的 529 条用户需求，发现通过全部最终轮测试的 53 个构建中有 25 个没通过至少一项早期测试。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.41291)
- **Omni-Agent：让任意 LLM 读懂各类模态文件的开源 harness** Omni-Agent 无需训练即可让 LLM 感知任意模态的数据，相比只用工具的 agent，平均把难题感知提升 10.1 分、整体答题准确率提升 8.8 分。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.35524)
- **Inference Cooperative：会员共治的 AI 推理服务** 这是由会员治理的推理项目，会员按浮动比例付费，获得聊天和 API 访问，由非营利组织 Metagov 担任财务托管方。 [docs.inference.coop](https://docs.inference.coop/)
