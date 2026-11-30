# 2026-11-30 · AI 晨报

## 今日要点

- Liquid AI 发布 1.73B 参数的端侧 Agent 模型 LFM3-1.7B，4-bit 下约 1 GB 内存、256K 上下文。
- Google Antigravity CLI 1.5.17 起，自定义 agent 的请求按更高费率消耗配额，维护者称这是有意为之。
- 论文方面，Floodgates 让循环语言模型无损解码最高提速 7.5x；TrojanMaxxing 让 LLM agent 直接改权重给 VLM 植入后门。

## 🔥 头条

### Liquid AI 发布端侧 Agent 模型 LFM3-1.7B

LFM3-1.7B 是 Liquid AI 面向本地 Agent 的纯文本模型，1.73B 参数，采用短卷积加滑窗 / 全局注意力的三混合架构，256K 上下文，4-bit 下约 1 GB 内存，针对 Hermes Agent、Pi、OpenClaw 等 harness 做了后训练。官方称它能胜任过去需要 9B 参数的 Agent 应用，但不推荐用于 agentic coding 和复杂多步推理；适合在手机、笔记本上做工具调用、结构化输出和单卡领域微调。

来源：[Hugging Face Trending Models](https://huggingface.co/LiquidAI/LFM3-1.7B)　`模型` `Agent`

### Antigravity CLI 1.5.17 起自定义 agent 按更高费率扣配额

有用户报告，Antigravity CLI 从 1.5.17 起用 agy acp --agent 运行自定义 agent 时，每 token 消耗的 Gemini 配额约是 1.5.16 的 4x；维护者回复称这是有意为之而非回归：自定义 agent、插件 agent 及其子 agent 的请求按更高费率计费，默认和内置 agent 不变。依赖自定义 agent 的开发者若想按标准费率，官方建议去掉 --agent，把指令写进 AGENTS.md / GEMINI.md 规则或 skills。

来源：[GitHub](https://github.com/google-antigravity/antigravity-cli/issues/1890)　`工具` `Agent` `产品`

### 腾讯开源全模态多向量检索模型 OmniEVIE-4B

OmniEVIE-4B 由腾讯 IMA 产品中心和优图实验室发布，4.5B 参数，基于 Qwen3.5，一个模型覆盖文本、图片、文档页面和视频的多向量检索，命中结果直接带页面框或视频时间区间；官方称它在 MMEB 榜单 190 个任务上排第一（不含音频），1M 条记录单线程 CPU 检索 54.2 ms。Apache-2.0 许可，可通过 Sentence Transformers 直接调用，适合做多模态 RAG 的检索层。

来源：[Hugging Face Trending Models](https://huggingface.co/tencent/OmniEVIE-4B)　`模型` `开源` `多模态`

## 🧠 模型

### GigaAM-v4：俄英双语语音识别，支持流式

ai-sage 发布 GigaAM-v4 语音识别模型，支持俄语和英语，提供全上下文和 160ms / 320ms / 640ms 流式识别，同时输出原始和带格式的转写，MIT 许可。模型卡给出的俄语平均 WER 为 5.99%（RNN-T），同表 Whisper large-v3 为 16.01%；做俄语语音产品的开发者可以直接替换试用。

来源：[Hugging Face Trending Models](https://huggingface.co/ai-sage/GigaAM-v4)　`模型` `语音` `开源`

## 📄 论文

### Floodgates：循环语言模型自投机解码，无损提速最高 7.5x

论文提出 Floodgates：让循环语言模型的浅层循环一次并行起草多个后续 token（追加一段 mask token 并用 LoRA 训练），再由深层循环验证。在多个模型和基准上，它在多数情况下是最快的无损解码方法，最高提速 7.5x；对部署循环模型的推理侧是一个不改输出的加速方案。

来源：[arXiv](https://arxiv.org/abs/2611.33896)　`论文` `推理`

### TrojanMaxxing：让 LLM agent 直接改权重给 VLM 植入后门

论文把给视觉语言模型植入后门变成“权重空间编程”任务：LLM agent 读懂并直接编辑模型权重、不做梯度训练，同时设计不易察觉的视觉触发器。在内容审核上攻击成功率 93%-100%，OCR 上 78%-100%，且保持干净样本准确率；这说明不经训练、直接改权重也能植入后门，使用第三方权重时更需要警惕。

来源：[arXiv](https://arxiv.org/abs/2611.27425)　`论文` `安全` `多模态`
