# 2026-12-18 · AI 晨报

## 今日要点

- Mistral 发布 Mistral 5 Nano（95B，7B 激活）和 Flash（422B，24B 激活）预览版开放权重，支持 1M 上下文。
- Anthropic 公开 Claude agent 生成的生物学猜想目录 Claude Conjectures，并设立最高 $100 million 的资助计划。
- PyTorch 2.16.0 移除 TorchScript 前端 API，torch.compiler.precompile 可捕获整个程序。

## 🔥 头条

### Mistral 发布 Mistral 5 Nano 和 Flash 预览版开放权重

Mistral 5 Nano 为 95B 参数（7B 激活），Mistral 5 Flash 为 422B（24B 激活），与 NVIDIA 通过 Nemotron Coalition 联合预训练，支持 1M 上下文，权重以 NemoChonk 之名放在 Hugging Face，采用修改版 MIT 的 Mistral Ecosystem Open-Weight 5 许可。API 预览价 Flash 为每百万 token 输入 $0.21、输出 $0.60，Nano 为 $0.105 / $0.30，Mistral 称 Nano 可在单张 NVIDIA Hopper GPU 上运行。对开发者来说，这是又一组可本地部署、价格很低的开放权重 MoE 选择，但模型托管商和大公司使用需留意许可限制。

来源：[Mistral AI News](https://mistral.ai/news/mistral-5/) · [HN 讨论](https://news.ycombinator.com/item?id=50940325) · [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) · [mistralai/NemoChonk-Flash-422B-A24B-Preview](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview) · [docs.mistral.ai](https://docs.mistral.ai/models/mistral-5-flash) · [twitter.com](https://twitter.com/MistralAI/status/2133584867233268201)　`模型` `开源`

### Anthropic 发布 Claude Conjectures：Claude 生成的生物学猜想目录

Anthropic 的分子生物学团队让 Claude agent 分析公开基因组数据，得到数以万计的候选发现，从中整理出几百条放进公开目录，并设立最高 $100 million 的资助计划，每个入选项目先获 $120,000 现金和 $100,000 Claude 额度。Anthropic 称已在自己的实验室为其中四条找到初步证据。这是 agent 用于科学发现的一个大规模实例，猜想仍需实验验证。

来源：[anthropic.com](https://www.anthropic.com/conjectures)　`Agent` `行业`

### PyTorch 2.16.0 移除 TorchScript 前端，precompile 可捕获整个程序

PyTorch 2.16.0 删除了已弃用的 TorchScript 前端 API（torch.jit.script、trace、load、save 等），调用会直接报错，官方建议迁移到 torch.export、torch.compile 或 ExecuTorch。torch.compiler.precompile 默认用 DynamoTracer，一次捕获可跨越 graph break，部署时可以完全不编译；可选的 C++ FakeTensor 让每个算子快约 22x、编译时间最多减少 30%。还在用 TorchScript 的项目升级前要先完成迁移。

来源：[GitHub Releases](https://github.com/pytorch/pytorch/releases/tag/v2.16.0)　`工具` `训练`

## 🧠 模型

### Google 发布医疗嵌入模型 EmbeddingGemma for Biomedicine

EmbeddingGemma for Biomedicine 把医学影像、临床文本和单细胞基因表达数据映射到同一个 768 维空间，上下文 8,192 token，可按需只加载文本或图文编码器。按模型卡，它在 33 项主要生物医学基准中的 32 项上超过基线。模型以 HAI-DEF 使用条款发布在 Hugging Face、Kaggle 等处，Transformers、vLLM、llama.cpp、Ollama 都能直接用，适合在本地或离线环境里做医疗数据检索与分类。

来源：[Google AI Blog](https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/)　`模型` `多模态`

### IBM 发布 Granite Switch 4.1.2：小模型给前沿模型做路由与核查

Granite Switch 4.1.2 重新训练了 Decision adapter，30B LoRA 在 Jev Decision Index 上从 53.8 升到 67.6，8B LoRA 从 48.2 升到 64.4。新版还内置澄清问题、可答性检查、幻觉检测和引用生成等 agent adapter，以 MCP server 形式提供，任何支持工具调用的模型都能调用。适合把路由、核查这类细分任务交给便宜的小模型，前沿模型只处理其余部分。

来源：[Hugging Face Blog](https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2)　`模型` `Agent`

### Hugging Face 开源 SmolSwarm：自蒸馏训练小模型协作

Hugging Face 用 Qwen3.5-9B 自己成功的团队协作轨迹微调出 SmolSwarm-9B：在 AoPS Bench 上，4 个 SmolSwarm-9B agent 准确率 76.0%，超过 16 个基座模型 agent 的 74.6%，输出 token 少 4.8×。模型、训练数据和训练评测代码都已开源，想用多个小模型协作解题的开发者可以直接复用这套配方。

来源：[Hugging Face Blog](https://huggingface.co/blog/smolswarm)　`开源` `Agent` `训练`

## 📄 论文

### Apriel Agent Preview：基于 Gemma 后训练的企业 agent 开放权重

论文用约 12,500 GPU-hours 对 google/gemma4-26B-A4B-it 做后训练，通过 AutoSynthData 生成难度可控的可验证任务、分阶段训练，再蒸馏合并各专项能力。作者称它在工作流自动化、客服和表格分析等企业基准上超过 Gemma，并以 MIT 许可发布权重，可作为企业 agent 后训练的参考配方。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.25636)　`论文` `Agent` `开源`

### Embodied-SafeWorld：以人为中心的具身智能安全基准

基准包含 21.6K 对危险与安全任务，覆盖 9 类风险和 6 个任务维度，并带自演化红队模块；对 4 个模型家族的 23 个模型评测发现普遍存在以人为中心的安全缺陷。做机器人或世界模型的团队可以用它检查行为是否会对人造成实际伤害，而不只是动作是否合规。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.21936)　`论文` `安全`

### 论文：AI 助手的回答常偏离用户当下关注点

作者构建了 40,375 轮真实对话的用户注意力预测基准：近一半的追问关注的是回答结尾之前的内容，而在这类轮次上所有被测 LLM 的 top-1 命中率都低于 46%。实验显示把预测的关注点提到回答最前面能减少对话轮数，对设计多轮助手的回答结构有参考价值。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.11568)　`论文`

### PixVerse-Omni：原生生成 90 秒 2K 视频的统一模型

论文介绍 PixVerse-Omni，用单一主干完成文本、图像和多模态参考下的视频生成与编辑，作者称是首个原生生成 90-second、2K 分辨率视频的模型。推理端用 NVFP4 专家执行等手段，服务算力成本比全精度基线降低约 60%。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.25958)　`论文` `视频`

## 🛠 开源与工具

### Ai2 以 vLLM 插件支持 Molmo 3 的指点与分割

Ai2 把 Molmo 3 的 pointing 和 segmentation 头移植到 vLLM，基于 vLLM-Omni 保存每个请求的 grounding 状态，以插件形式提供而无需 fork vLLM。目前不支持 prefix caching、流水线并行和投机解码；需要大规模部署视觉 grounding 的开发者可以直接试用，文章也讨论了推理框架如何反过来约束模型设计。

来源：[Ai2](https://allenai.org/blog/molmo3-vllm) · [Hugging Face Blog](https://huggingface.co/blog/allenai/molmo3-vllm)　`工具` `多模态` `推理`

### NVIDIA 微调 Nemotron 3.5 Decision，让编码 agent 适时切换到小模型

NVIDIA 微调 Nemotron 3.5 Decision 来判断编码 agent 何时可以把执行交给另一个模型；配合 Switchyard，在 Terminal-Bench 2.1 上 actor API 花费降低 44.2%、解题率相近，在 DeepSWE 1.1 上降低 39.0%、解题率低 2.95 个百分点。文章附 NeMo AutoModel 微调配方，可用自己的数据训练这类路由器来降低 agent 成本。

来源：[Hugging Face Blog](https://huggingface.co/blog/nvidia/nemotron-decide-handoff)　`工具` `Agent` `代码`

### gemini-skills：Gemini API 的 agent skills 合集

google-gemini/gemini-skills 收录 gemini-api-dev 等 skills，给编码 agent 补充 Gemini API 和 SDK 的最新用法，可用 npx skills add 安装，也提供 Claude Code、Codex、Cursor 的插件方式，许可为 Apache-2.0。用编码 agent 写 Gemini 应用时装上可减少过时 API 写法；README 注明这不是 Google 官方支持的产品。

来源：[GitHub Trending](https://github.com/google-gemini/gemini-skills)　`工具` `Agent`

### Stability AI 推出 Signature Models：用自己的音频定制 Stable Audio 3

Signature Models 让用户上传有权使用的音乐或音效，训练出带有自己风格的 Stable Audio 3 模型，一次生成最多可混合 14 个模型。除了 StableAudio.com，也提供 Signature Models API endpoint，开发者可以把定制训练和生成接进自己的应用。

来源：[Stability AI](https://stability.ai/news-updates/introducing-stable-audio-signature-models)　`工具` `语音`

## ⚡ 快讯

- **Claude Code v2.1.352：/code-review 支持堆叠分支** Claude Code v2.1.352 新增 /code-review --stack，一次审查一个分支及其所堆叠的分支；设置文件支持针对 MCP 工具的单个参数写 deny 和 ask 规则。 [GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.352)
- **Codex 0.179.0：取消沙箱重试需单独审批，TUI 支持 Vim 式复制** OpenAI Codex 0.179.0 要求在取消沙箱限制重试命令时单独审批，并支持用 Vim 式移动复制对话记录、在 TUI 侧栏打开文件。 [GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.179.0)
- **Claude 桌面端推出 quick write，听写扩展到 60 种语言** Claude 桌面端推出 quick write（beta），可在几乎任何应用里语音输入或让 Claude 改写；听写支持的语言从 23 种增至 60 种，语音模式从 15 种增至 50 种。 [Claude Blog](https://claude.com/resources/articles/talk-instead-of-type)
- **BytePiece 1.0.0 发布，首次引入高阶训练算法** 以最小化 BPB 为目标的 Unigram 分词器 BytePiece 从 0.9.4 直接升到 1.0.0，作者在科学空间博客介绍这一版首次引入了高阶训练算法。 [科学空间](https://kexue.fm/archives/12052)
