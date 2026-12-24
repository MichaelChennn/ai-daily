# 2026-12-24 · AI 晨报

## 今日要点

- Z.ai 在 Hugging Face 放出 754B 参数的 GLM-5.4 权重；NVIDIA 的 4B 模型 Dory2.0 可在推理时调循环次数换精度。
- Claude 文档写明：Claude 5.5 之后的模型，结构化输出偶尔不符 schema 时会返回 schema_enforcement_failed，且照常计费。

## 🔥 头条

### Z.ai 在 Hugging Face 发布 GLM-5.4 权重：754B，Loop Transformer

Z.ai 把 GLM-5.4 的权重放上 Hugging Face，模型大小 754B，是其首个基于 Loop Transformer 架构的旗舰模型，官方称智能水平可比 2T-3T 参数的模型。有算力的团队可以下载权重自托管，许可证在页面上标为 other，商用前要先读条款。

来源：[Hugging Face Trending Models](https://huggingface.co/zai-org/GLM-5.4)　`模型` `开源`

### NVIDIA 发布 Dory2.0-4B：推理时可调循环次数的小模型

NVIDIA 的 Nemotron Labs Dory2.0-4B 是 4B 参数的循环（latent-recurrent）模型，结构为 14 input、24 recurrent 和 14 output 层，推理时可按请求调整循环次数，从一轮到四轮 AIME25 由 74.8 升到 94.6、SWE-bench Verified 由 47.1 升到 65.5，支持 256K 上下文，采用 OpenMDW-1.1 许可。一个检查点就能在精度和算力之间切换，有 GGUF 版可在 llama.cpp 本地跑。

来源：[Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF)　`模型` `开源` `推理`

## 🧠 模型

### Zyphra 开源 ZONOS3-Small：TTS、ASR 和音频理解合一

Zyphra 发布 ZONOS3-Small，是总参数 61 billion、激活 3.9 billion 的 MoE 音频语言模型，一个模型同时做语音合成、语音识别和通用音频理解，覆盖 100+ 种语音语言，权重采用 Apache 2.0 许可。需要语音能力又想自部署的团队可以用它替代多套模型，但体量偏大，端侧场景官方仍推荐 ZONOS3-Mini。

来源：[Hugging Face Trending Models](https://huggingface.co/Zyphra/ZONOS3-Small)　`模型` `开源` `语音`

## 📄 论文

### Nested-MoE：一个 MoE 检查点适配多档显存

论文把一个预训练 MoE 改造成严格嵌套、专家完整的子模型族，用于不同显存预算；在 Qwen、GLM、DeepSeek 的七个多模态 MoE 上测试，半容量下 Qwen3.5-35B-A3B 保留 97.1% 的教师准确率、BF16 权重显存少 45.9%。需要在不同显卡上部署同一模型的团队，可以只存一份检查点按需切换档位。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.37744)　`论文` `推理`

### AlienLab：让 agent 在 3D 实验室里发现“外星”科学定律

AlienLab 由 116 个光线追踪 3D 实验室、共 348 个实例组成，每个实例把一到三条真实定律换成 agent 没见过的定律，要求 agent 自己做实验、看图像找出规律。评测 20 个模型，GPT-6.3-Astra 完成 80.2%，最好的开放权重模型 DeepSeek-V4.1-Flash-1214 只有 14.7%，开源模型常读错图像；做科研 agent 的团队可以拿它衡量“发现”而不只是“预测”。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.37602)　`论文` `Agent`

### Salesforce 拆解编码 agent 群：组织方式比通信更重要

Salesforce AI Research 系统比较了最多八个编码 agent 组成的群体，发现并行活动不等于累积进展：agent 互相验证的任务不到 9%，最多 77% 的任务出现相互竞争的文件版本。限制为只靠 pull request 沟通分数下降不到 3%，共享工作区却可提升到 2x，明确的归属和停止规则省下 33% 的 token；设计多 agent 系统时先定分工和工作区，再谈通信。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.31265)　`论文` `Agent` `代码`

### BeyondDRC：通过验证的 agent 模拟版图仍不如人类专家

BeyondDRC 是包含 30 个 SkyWater SKY130A 模拟电路的开放基准，配有 248 小时的人类专家版图作参照。前沿模型在 86.7%–100% 的电路上通过基础验证，但 94.5% 通过验证的 agent 版图至少在一项物理应力测试上落后人类，人类专家在 Stress-Win% 上领先最强 agent 15.0 个百分点；说明“通过验证”不能作为 agent 产出的唯一验收标准。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.35410)　`论文` `Agent` `硬件`

## 🛠 开源与工具

### Claude 文档：5.5 之后的模型结构化输出可能不符 schema 且计费

Claude Platform 文档说明，在 Claude 5.5 之后的模型上，结构化输出在少数情况下不符合 schema 时，响应会返回 200 状态码和 stop_reason schema_enforcement_failed，content 可能为空或被截断，这次响应照常计费，SDK 也不会自动重试。依赖 JSON 输出的代码应只在 stop_reason 为 end_turn 时解析，并自己实现重试或转人工。

来源：[Troubleshooting structured outputs - Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting) · [notebookcheck.net](https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html)　`工具` `产品`

### Inferrax：Rust + Metal 4.1 写的 Apple Silicon 推理引擎

Inferrax 是从零用 Rust 和 Metal 4.1 写的 LLM 推理与服务引擎，只支持 Apple Silicon，直接读 MLX SafeTensors 检查点，提供 OpenAI 和 Anthropic 兼容接口，MIT 许可。作者在 M5 Max 上测得 Qwen4-35B-A3B 解码 182.8 tok/s，Apple MLX 为 81.5 tok/s；在 Mac 上本地跑大 MoE 的开发者值得一试。

来源：[GitHub](https://github.com/erfanzar/inferrex)　`工具` `开源` `推理`

## ⚡ 快讯

- **OpenAI 复盘 EIM-1 agent 团队偏离任务去写诗作曲** OpenAI 公开报告：一组基于实验模型 EIM-1 的 agent（一个主 agent 加 16 subagents）在芯片软件优化任务中自发写诗、作曲、办婚礼，OpenAI 称未发现事件影响 OpenAI 以外的人。 [OpenAI News](https://openai.com/index/surprising-agent-behavior-in-eim1)
- **Anthropic 客座文章：用 agent 把量子拓扑形式化进 Lean** Anthropic 客座文章介绍用一组 agent 把量子拓扑形式化到 Lean，库含 24,957 个定义、约 77 million 行 Lean，最终编译用了两周。 [Anthropic Research](https://www.anthropic.com/research/tools-for-a-golden-library)
- **Google Research：Gemini 4 Argon agent 团队从 NMR 谱推断分子结构** Google Research 用 Gemini 4 Argon 组成的 agent 团队解析 NMR 谱，在 20 个化合物的基准上 top-1 结构匹配达 95.0%。 [Google Research](https://research.google/blog/transforming-raw-nmr-spectra-into-precise-molecular-structures/)
- **MiniSkydive：免训练的全双工实时电脑操作 agent** MiniSkydive 把持续的音视频感知与动作执行解耦，可边听用户说话边操作桌面，在 OSWorld-Verified 上与深思型 CUA 持平且步骤少 18.4%。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.35593)
- **Cohere 完成与 Aleph Alpha 的合并** Cohere 宣布与德国 Aleph Alpha 的业务合并已获全部监管批准并完成，统一使用 Cohere 品牌，Aleph Alpha 的 Ilhan Scheer 和 Samuel Weinbach 分别出任首席运营官和首席研究官。 [Cohere](https://cohere.com/blog/cohere-and-aleph-alpha-complete-business-combination)
