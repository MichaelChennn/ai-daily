# 2026-12-31 · AI 晨报

## 今日要点

- 阿里发布图像生成与编辑模型 Qwen-Image-3.5。
- NAVER 公布多模态 agent 模型 HyperCLOVA X OMNI，在 692 个韩国网站任务上完成 88.3%，单任务成本 0.46 美分。
- 开源树搜索框架 SWE-Xplorer 在 SWE-bench Verified 上从 54.6% 提到 61.4%，API 成本更低。

## 🔥 头条

### 阿里发布 Qwen-Image-3.5 图像生成与编辑模型

Alibaba ATH 推出 Qwen-Image-3.5，一个同时做图像生成和图像编辑的新模型，支持文生图。发布文标题强调“从生成到第 100 次编辑”，主打生成与编辑一体，做图像应用的开发者值得关注后续的接入方式。

来源：[Qwen](https://qwen.ai/blog?id=qwen-image-3.5)　`模型` `图像` `多模态`

### NAVER 发布多模态 agent 模型 HyperCLOVA X OMNI

HyperCLOVA X 团队的技术报告介绍了 HyperCLOVA X OMNI：输入文本、图像、视频和音频，输出文本和工具调用；在 24 个韩国真实网站的 692 个任务上以视觉模式完成 88.3%，与所比较的最佳商用 API 模型相差 3.9 分，单任务成本 0.46 美分，是所测六个模型中最低的。报告还指出，只把策略写进 prompt 不足以让模型守规矩，先陈述请求事实后策略遵循率从 34.4% 升到 47.2%，对做服务型 agent 的团队有参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.43893)　`Agent` `多模态` `论文`

## 📄 论文

### SWE-Xplorer：用迭代树搜索扩展编码 agent

SWE-Xplorer 每轮探索多条修复路径、合并代码状态相同的路径，最后用锦标赛选出补丁；在 SWE-bench Verified（gpt-5-mini）上把迭代从三轮加到五轮，解决率从 54.6% 升到 61.4%，而此前的 SWE-Search 只从 54.2% 到 54.8%，API 成本低 64.9%。资源已开源，想用更多推理算力换修复率的团队可以直接试。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.44936)　`代码` `Agent` `论文`

### 研究：让编码 agent 不靠梯度直接改模型权重

论文测试编码 agent 在不用梯度的情况下直接编辑权重：提升推理很难，此前在 MATH-500 上报告的提升很大一部分来自修复重复 bug；但在控制回复格式、修复训练故障上更成功，GPT-6.3 在五条输出规则上平均遵循率 95.6%，在十二个受损 RL 训练中恢复了 78.2% 的损失分数（固定脚本为 23.5%）。作者认为直接改权重可能成为数据工程和算法设计之外调控训练的第三条路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.44245)　`训练` `Agent` `论文`

### YiMu v1：实时可控的音视频数字人生成

YiMu v1 输入参考图、参考音色和一串文本指令，同时生成同步的语音和视频，用户可以在生成中指挥动作、与物体交互和编辑场景；它把双向 MiniMax-H3 主干改造成因果自回归生成。借助并行执行和低精度推理，YiMu v1 以 24 fps 流式输出 768p 视频，TTFT 为 900 ms，适合关注实时数字人和交互视频的开发者跟进。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.45409)　`视频` `多模态` `论文`

### PixelWorld：让 LLM 写代码直接输出视频帧

PixelWorld 是免训练框架，由 LLM 写并执行 Python 代码计算场景动力学、直接输出 RGB 帧，不用物理引擎、3D 渲染器或扩散模型；在 9 个基准上，配合 GPT-6.3-Astra 的 PixelWorld 在主要指标上超过所比较的扩散和混合基线。对需要物理一致视频的场景，这是一个生成成本可能低于商用视频 API 的思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.47147)　`视频` `代码` `论文`

## ⚡ 快讯

- **Cast：按前缀复用为多 agent 推理服务安排共置** Cast 用成本模型决定哪些 agent 放在同一服务实例上以复用前缀 KV，在四个多 agent 工作流上相比 Agentix 把平均调用延迟最多降低 44%、任务完成时间最多降低 42%。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.46239)
- **LossSlice：只更新受监督位置，加速 agent 微调** LossSlice 利用 Shared-KV Transformer 上层只读下层 KV 的结构，只更新受监督位置且保留全部参数梯度，在 Gemma-4-E4B 上把搜索任务微调提速 1.47 倍、编码任务 1.37 倍。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.46746)
- **Ruler-SI：按噪声自适应分配自改进 agent 的评测预算** Ruler-SI 根据观测到的分差和评测噪声动态分配评测任务数，提前淘汰差的候选，评测 token 减少 35%，测试集收益与原生验证相当。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.43788)
- **微软 FocalRL：用局部动作修复做长程 agent 的信用分配** FocalRL 先用 LLM 定位失败轨迹中的关键错误并生成修正细则，再从错误前的状态重采样局部续写打分，在相同 rollout 预算下于 BrowseComp、GAIA 和 SWE-bench Verified 等基准上优于 GRPO。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.37570)
- **博文：编码 agent 写纯 Python 分类器，ImageNet 上超过 AlexNet** 作者让 6.3 Astra 写出不含神经网络、不用梯度下降的 ImageNet 分类器，top-1 达 66.0%，高于 AlexNet 的 56.5%，距 ResNet-18 的 69.8% 不到四个点，文中附复现步骤。 [trinkle23897.github.io](https://trinkle23897.github.io/beating-neural-nets/)
