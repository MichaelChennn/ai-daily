# 2026-12-01 · AI 晨报

## 今日要点

- Anthropic 公开一组由内部研究 Claude 模型发现的格密码结果并附 Lean 4 形式化，CIRG 评估认为这一量子攻击远不足以威胁 ML-KEM 和 ML-DSA。
- Mistral 开源 1.2B 多模态嵌入模型 Clipstral，Ai2 发布五个尺寸的全开放混合架构小模型 Olmicro。
- Claude projects 在 Team 和 Enterprise 计划开启 beta：一个主对话拆出并行线程推进工作。

## 🔥 头条

### Anthropic 公开 Claude 发现的格密码结果，CIRG：不威胁现行标准

Anthropic 在 GitHub 公开四篇格密码论文及其 Lean 4 形式化，结果由一个内部研究 Claude 模型发现，最主要的是一个针对部分 Module-LWE 等模块格问题的量子拟多项式时间算法。CIRG 的初步评估认为，该攻击用在 ML-KEM 和 ML-DSA 上所需计算量比已知攻击大得多，“远不足以”攻破现行 NIST 标准，经典攻击也没有改进，并建议继续推进后量子迁移。对开发者来说，不必因此推迟 PQC 迁移，但这也是 AI 开始产出可形式化验证的密码学研究的一个信号。

来源：[anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices) · [cirg.org](https://cirg.org/statements/1/?dedupe) · [HN 讨论](https://news.ycombinator.com/item?id=50707834)　`安全` `行业`

### Mistral 开源 1.2B 多模态嵌入模型 Clipstral

Mistral Multimodal Embed（Clipstral）把图像、视频和多语言文本嵌入同一个向量空间，共 1.24B 参数，权重和推理代码以 Apache 2.0 许可发布在 Hugging Face。官方称它在 4B 参数以内的开放权重多模态模型中图像和视频检索最强，图像检索平均 R@1 为 80.2%。单张 H100 或 H200 即可部署，适合在本地或 VPC 里做以图搜图、视频检索和素材去重。

来源：[Mistral AI News](https://mistral.ai/news/mistral-multimodal-embed/) · [Hugging Face Trending Models](https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B)　`模型` `开源` `多模态`

### Ai2 发布全开放混合架构小模型 Olmicro

Olmicro 是五个基座模型（275M 到 2.7B），80% 为循环 Gated DeltaNet 层、20% 为全注意力层，上下文扩展到 64k，同时公开 1,707 个中间检查点、训练数据和代码。Olmicro 2.7B 在 OlmoBaseEval 上平均 56.5，与 SmolLM3 3B 的 56.7 相当，训练 token 不到其一半。这是 Ai2「Beyond the Model」本周四项发布中的第一项；需要在有限算力上研究训练动态或混合架构的团队可以直接拿来用。

来源：[Introducing Olmicro: Small, efficient hybrid models built in the open](https://allenai.org/blog/olmicro) · [Hugging Face Blog](https://huggingface.co/blog/allenai/olmicro) · [One week, four new tools to help researchers study and build AI](https://allenai.org/blog/beyond-the-model)　`模型` `开源` `训练`

### Claude projects 在 Team 和 Enterprise 计划开启 beta

新版 projects 每个项目有一个叫 coordinator 的主对话，用户在里面描述工作，Claude 创建多个线程并行推进，可以随时打开任一线程调整细节。符合条件的 Team 组织从 December 9 起默认开启，Enterprise 需要 Owner 手动打开；原有项目改称 classic projects，照常可用。对团队来说，原本要分散在多个对话里的工作可以集中到一个项目中跟进，但它消耗计划额度比单个对话快。

来源：[Claude Blog](https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise)　`产品` `Agent`

### OpenAI 提出共享 AI 安全标准的两条原则

OpenAI 提议行业共享安全标准：对超级智能相对人类的能力设置随时间调整的上限，并且只有证明有足够防护后才能越过每个能力阈值。它认为 perplexity 结合其他评测是划定能力阈值最有希望的依据，越过第一个阈值的标准应聚焦可监控性，并将公开自己的 perplexity 进展。这份提案可能影响前沿实验室之间安全规范的讨论方向。

来源：[OpenAI News](https://openai.com/index/people-must-remain-in-control-of-the-future)　`安全` `行业`

## 🧠 模型

### IBM 发布 Granite Docling V2 文档转换模型

Granite Docling V2 有 2B 和 500M 两个版本，以 Apache 2.0 开源，一步把整页文档转换成保留结构和阅读顺序的 DocLang 格式。2B 版本在十个基准上准确率最高，500M 版本在单卡上每秒处理 18.49 页。支持 Transformers、vLLM、MLX-VLM 和 Docling，适合批量把 PDF、表格和公式转换成结构化数据喂给 RAG。

来源：[Hugging Face Blog](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models) · [Hugging Face Trending Models](https://huggingface.co/ibm-granite/granite-docling-v2-2b)　`模型` `开源` `多模态`

### 腾讯开源翻译模型 Hy-MT3，覆盖 102 种语言

Hy-MT3 有 1.8B、7B 和 30B-A3B（MoE）三个尺寸，语言从 Hy-MT2 的 38 种扩展到 102 种，以 Apache-2.0 发布。官方称 Hy-MT3-30B-A3B 只激活 3B 参数，在非思考模式下总体表现最好，并且相比 Hy-MT2 误译减少 43%。需要自部署多语种翻译的团队可以把它当作通用大模型之外的选择。

来源：[Hugging Face Trending Models](https://huggingface.co/tencent/Hy-MT3-30B-A3B)　`模型` `开源`

### 字节 Seed 发布 Seed Audio 1.5，单次生成最长六分钟

Seed Audio 1.5 把单次生成的最长时长从两分钟提高到六分钟，可以用文本、音频和视频作为参考，一次请求最多提供六段音频，并能把人声、音效和环境声分轨输出。时间戳控制扩展到音乐、音效和环境声，已在 Dreamina 等平台上线。分轨输出让生成结果更容易进入后期剪辑流程。

来源：[ByteDance Seed](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)　`语音` `多模态` `产品`

### 百度开源 Unlimited-SVG：把图片重绘成可编辑 SVG

Unlimited-SVG 基于 DeepSeek-OCR，只激活 0.5B 参数，把任意图片重绘为结构化、可编辑的 SVG，以 MIT 许可发布。它把 2048 × 2048 的图像压缩成 1024 个视觉 token，用来应对完整 SVG 动辄超过 10,000 token 的长输出问题。做图标矢量化、设计稿还原的开发者可以试用。

来源：[Hugging Face Trending Models](https://huggingface.co/baidu/Unlimited-SVG)　`模型` `开源` `图像`

## 📄 论文

### DMTP：用原生 MTP 起头、DFlash 并行补全的投机解码

DMTP 让原生 MTP 模块提出每个草稿块的第一个 token，再由 DFlash 并行生成其余部分。在 Qwen3.6-27B 等模型上，接受长度比 DFlash2 最多提升 35.64%，服务吞吐比 DFlash 提升 17.10%–23.75%。基于 sglang 的实现已开源，做推理加速的团队可以直接对比试用。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.37561)　`论文` `推理`

### 研究发现：给蒸馏老师更多信息，RAG 学生反而可能更差

论文分析带特权信息的 on-policy 蒸馏：给老师模型加上金标准证据，并不能稳定提升学生，在 HotpotQA 上 F1 反而下降 2.05。作者用可达性、投影和兼容性来解释这一现象。用 OPD 训练 RAG 模型的团队，不应默认“老师知道得越多越好”。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.36826)　`论文` `训练`

### BaseRSI：把 harness 的增益免训练写回模型权重

BaseRSI 让基座视觉语言模型先改进自己的 harness，再通过免训练的逐块权重编辑把 harness 带来的提升写进自身权重，一轮轮递归进行。作者在十个视觉推理基准上报告，模型在分布内和留出基准上都持续提升，代码已开源。它提供了一种不靠梯度训练、把提示和工具层面的收益固化进模型的思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.24578)　`论文` `训练` `多模态`

### LongWM-Bench：评测世界模型 60–180 秒的长时交互

LongWM-Bench 包含 300 个任务，目标展开时长 60-180 秒，考察持续控制和回访记忆。对 12 个交互式世界模型的评测发现，外观一致性相近的模型在回访记忆上差别很大，镜头响应准确也不代表物理和因果合理。做世界模型或游戏生成的团队可以用它补上短片段评测看不到的问题。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2611.36088)　`论文` `视频`

## 🛠 开源与工具

### NVIDIA 开源模型失败分析工具 AutoFA

AutoFA 用两种方式分析评测中的失败：按固定分类法给每次失败归因到模型、harness 或任务本身，并让编码 agent 自动发现分类法里还没有的失败模式，写成可复用的 Python 检测器。在 4,110 次失败尝试上，它还发现 CharXiv 有 11% 的失败其实来自错误的参考答案。做模型评测的团队可以用它从总分深入到具体的失败原因。

来源：[Hugging Face Blog](https://huggingface.co/blog/nvidia/autofa)　`工具` `开源` `Agent`

### Claude Code v2.1.333：/code-review 支持 REVIEW.md

本地 /code-review 现在会遵循仓库默认分支根目录的 REVIEW.md；workflow 中可以单独停止一个正在运行的 agent，其余继续；/plugin 新增 Built-in 标签页。团队可以把代码审查规范写进 REVIEW.md，让本地审查按统一标准执行。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.333)　`工具` `代码` `Agent`

## ⚡ 快讯

- **Hugging Face 发布 2026 秋季开源报告** 报告称开放模型落后专有前沿只有几个月、成本约为其十分之一，科研数据集上传速度是去年的四倍多。 [Hugging Face Blog](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- **微软研究：遗忘后的模型在对抗提问下仍会泄露信息** 在 Llama-3.2-3B-Instruct 上，看似遗忘效果最好的方法在对抗提问下仍有 72.8% 到 84.3% 的尝试泄露目标事实，接近未做遗忘的 87.5%。 [Microsoft Research](https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/)
- **Claude Mythos 5.2 登陆 AWS GovCloud，面向美国公共部门网络防御** 经过验证的美国公共部门安全团队现在可以在 AWS GovCloud (US) 中使用 Claude Mythos 5.2、Opus 5.5 和 Sonnet 5.5 做网络防御。 [Claude Blog](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud)
