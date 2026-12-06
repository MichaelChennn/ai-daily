# 2026-12-06 · AI 晨报

## 今日要点

- Anthropic 与 OpenAI 联合披露：两家在测试未发布模型时分别发现了互联网所用部分密码学算法的弱点，相关问题不影响 NIST 的后量子标准，两家公司正把自身系统迁移提前到 2027 年上半年。
- Mistral 推出面向大型代码库的编码 Agent Vibe，可用于长周期任务，并支持 macOS 与 Windows 客户端。
- OpenAI 发布 mcpfs，把一个或多个 MCP 服务器以只读文件系统方式挂载，开发者可用普通 Unix 工具读写资源、调用工具。

## 🔥 头条

### Anthropic 与 OpenAI 联合披露密码学弱点

Anthropic 与 OpenAI 表示，两家研究人员在测试未发布模型时分别发现了保护互联网的部分密码学算法中的弱点，并已上报美国政府。这些弱点存在于底层数学中，一直存在，但不影响 NIST 的后量子标准，也不构成对公众的即时威胁。两家公司正把自身系统迁移到后量子密码学的进度从数年之后提前到 2027 年上半年。

来源：[Anthropic News](https://www.anthropic.com/news/joint-statement-cryptography) · [OpenAI News](https://openai.com/index/joint-statement-recent-advances-cryptography)　`安全` `行业`

### Mistral 发布编码 Agent Vibe

Mistral 上线 Vibe，定位为面向大型代码库的编码 Agent，面向长周期任务，可结合开发者自己的知识和工具工作。客户端已提供 macOS 和 Windows 版本，iOS 和 Android 版本标注为 Coming soon。

来源：[mistral.ai](https://mistral.ai/products/vibe/)　`Agent` `工具` `产品`

### OpenAI 开源 mcpfs，把 MCP 服务器挂成只读文件系统

OpenAI 的 mcpfs 可把一个或多个 MCP 服务器暴露为只读文件系统，在 Linux 上通过 FUSE 本地挂载，或用 vhost-user virtio-fs 提供给 Linux 虚拟机，开发者可以用普通 Unix 工具打开资源与 skill 文件、并把工具当作带命名参数或 JSON 输入的 shell 命令运行。仓库明确说明它是开发者 demo，尚未达到生产可用，只应挂载可信的 MCP 服务器。

来源：[GitHub](https://github.com/openai/mcpfs)　`工具` `开源` `Agent`

### Recursive 开源 Flint 1.1 编码 Agent 模型

Recursive 发布 Flint 1.1，这是其面向编码 Agent 的混合专家模型更新版，总参数 39.8 billion、每 token 激活约 2.5 billion，支持推理与多轮工具调用。官方称其在 Terminal-Bench 2.1 上得分 64.5%，在 SWE-bench Pro v2 上为 91.5%，并降低了跨编码 Agent 框架的工具调用错误。仓库提供 BF16 检查点与 SGLang 部署套件，量化版本单独准备。

来源：[Hugging Face Trending Models](https://huggingface.co/RecursiveSI/flint-v1.1)　`模型` `开源` `Agent`

## 📄 论文

### EmbodiVerse 开放世界具身智能基准

EmbodiVerse 是面向开放世界具身形态与任务场景的大规模基准，包含 1,000 个任务、覆盖 143 种具身形态，由真实场景经 real-to-sim 流程构建。它除理想条件外还引入配置信息缺失、传感器故障和执行器故障等部署扰动，用于评估前沿基础模型在多样形态下的操作与移动能力。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.04362)　`论文` `Agent`

### Recurloop Transformer 在深度与 token 两个维度复用权重

Recurloop Transformer 把纵向深度循环与横向跨 token 循环统一在共享权重的骨干中，用门控 RMS 重缩放反馈、非对称双流复用和周期性多遍调度缓解 token 身份与历史信息的表征冲突。作者报告其在 113M-1.3B 参数规模上均优于标准和循环基线，最高 2.39x FLOP 效率，H100 上训练墙钟加速 1.64x-1.85x。论文同时开源了模型与代码。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03907)　`论文` `训练` `推理`

### Beers 让预训练视觉语言模型直接生成像素

Beers 是端到端的统一多模态模型，保留预训练视觉语言模型的视觉编码器和语言主干，在理解、生成与编辑之间共享计算，不再依赖独立扩散骨干或额外 VAE 表征。作者在门控细节残差通路中加入 Dimension Bottleneck，并在像素预测头追加三个 Transformer 块，配合掩码图像重建与指令编辑的渐进训练流程，实现零样本多轮图像编辑并几乎完整保留原模型的理解能力。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.03216)　`论文` `多模态` `图像`

### AgentDoG2 框架面向长周期 Agent 涌现风险

AgentDoG2 提出一套刻画、评估并缓解长周期 Agent 任务涌现风险的框架，用 ATBench-Pro 更新 Agent 安全分类体系，并提出 ManipulationArena 与目标操纵攻击方法。作者训练了 0.8B、2B、4B、8B、9B 多个规模的 AgentDoG2、AgentDoG-Jev 和 AgentDoG-Step 用于轨迹级与步骤级安全评估，称其表现超过闭源模型且相比 AgentDoG1.5 提速近 100x，所有模型与数据集均已开源。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.41434)　`论文` `Agent` `安全`

### EponaX 把世界动作模型部署到真实车辆

EponaX 面向自动驾驶的世界动作模型，把多摄像头标定观测压缩为紧凑多视角表征，并与语义对齐的结构化导航联合建模，训练时预测未来的外观、几何与语义，部署时只保留轨迹通路。作者报告其用约 35K 小时真实驾驶数据训练，在 NAVSIM v1 上 GRPO 后达到 92.5 PDMS，在 NAVSIM v2 navtest 达到 91.8 EPDMS，并能在四条城市场线约 240 km 上以 10 Hz 进行车载规划。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.35081)　`论文` `多模态` `硬件`

## 🛠 开源与工具

### oMLX 为 Apple Silicon 提供菜单栏管理的推理服务

oMLX 是面向 Apple Silicon 的 LLM 推理服务器，提供连续批处理与分层 KV 缓存，KV 缓存在内存热层和 SSD 冷层之间持久化，服务器重启后仍可复用。它以 macOS 应用或 Homebrew 服务运行，暴露 OpenAI 兼容接口，可被发现 LLM、VLM、嵌入与重排模型。GLM-5.2、MiniMax M3 和 Qwen3.5 需要原生自定义内核，缺少时回退到更慢的通用路径。

来源：[GitHub Trending](https://github.com/jundot/omlx)　`工具` `开源` `硬件`

### Strata 面向消费级硬件的本地 AI 推理

Strata 是开源的本地 AI 推理工具，可在 Windows、Linux 和 Mac 上一键安装，推理引擎支持 Intel、AMD、Nvidia 和 Apple 硬件。它可自动发现并下载对应显卡的引擎，用一个安装程序完成设置，并支持文本与视觉语言模型、OCR、嵌入和重排。用户可通过 OpenAI 与 Anthropic 兼容 API 接入 Claude Code、Codex CLI 等编码工具。

来源：[GitHub Trending](https://github.com/Niko1221/Strata)　`工具` `开源` `硬件`

### Unsloth 桌面应用可本地运行与训练模型

Unsloth 提供桌面应用、网页 UI 和代码版本三种形态，可运行与训练 LLM、MLX、GGUF、NVFP4、FP8、扩散模型以及决策、嵌入和音频模型。支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、MiniMax-H3、Gemma 4、FLUX 等模型，并提供 reinforcement learning、LoRA、QLoRA、全量微调等训练支持，还可通过 OpenAI 兼容 API 对外提供服务。

来源：[GitHub Trending](https://github.com/unslothai/unsloth)　`工具` `开源` `训练`

### chrome-devtools-mcp 让编码 Agent 操控 Chrome

chrome-devtools-mcp 以 MCP 服务器和 CLI 两种形式提供，让编码 Agent 控制并检查运行中的 Chrome，用于自动化、调试和性能分析。它能记录 trace 并提取性能洞察、分析网络请求、截图并检查浏览器控制台消息，同时提供相关 skills 教 Agent 使用 DevTools。官方仅正式支持 Google Chrome 和 Chrome for Testing。

来源：[GitHub Trending](https://github.com/ChromeDevTools/chrome-devtools-mcp)　`工具` `Agent` `代码`

### llama.cpp 以 C/C++ 实现 LLM 推理

llama.cpp 是基于 ggml 的 C/C++ LLM 推理项目，目标是让 LLM 与 MLLM 能在本地和云端的多种硬件上以最少配置运行。安装方式包括安装脚本、Docker、预编译二进制和源码构建，可直接用 llama cli 或 llama serve 从 Hugging Face 加载模型，后者提供 OpenAI 兼容的 API 服务。

来源：[GitHub Trending](https://github.com/ggml-org/llama.cpp)　`工具` `开源` `推理`

### Infisical 为 AI Agent 提供无凭证访问

Infisical 是开源的安全基础设施平台，覆盖 secrets、证书、特权访问和 AI agent 访问。它的 Agent Vault 让 Agent 通过代理发起请求，由代理在网络边界附加真实凭证，使被 prompt 注入的 Agent 手上没有可泄露的密钥，并可用 Access Bundles 组合 Agent 可调用的服务。

来源：[GitHub Trending](https://github.com/Infisical/infisical)　`工具` `安全` `Agent`

## ⚡ 快讯

- **RLVR 参考书发布 v1** 《Reinforcement Learning from Verifiable Rewards》是关于可验证奖励强化学习的参考书，讲解哪些奖励可被验证、这些奖励训练什么、范式在哪里成功又在哪里失效。 [rlvrbook.com](https://rlvrbook.com/)
- **Claude 控制百元无人机的实验** 作者让 Claude 通过工具调用控制一架 $100 无人机完成居中画面中目标的任务，安全判断由外部 harness 负责，Claude 不直接发送指令。实测从取帧到决策约 6 s、一步约 9 s，作者认为延迟是首先要解决的问题。 [oleksgorpynich.com](https://oleksgorpynich.com/blog/claude-drone)
