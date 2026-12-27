# 2026-12-27 · AI 晨报

## 今日要点

- Epoch AI 测算：能装进 48GB MacBook Pro 的开源模型，平均落后前沿 11.2 个月达到同等 ECI 能力。

## 🔥 头条

### Epoch AI：笔记本可跑的开源模型落后前沿约 11 个月

Epoch AI 统计 2024 年 1 月以来 40B 以下开源权重模型的 ECI 纪录，平均 11.2 个月追上前沿模型，但差距从 6.3 个月扩大到 16.2 个月；Muse Glimmer 1.5 以 ECI 156.3 创下该档纪录。他们还在 48GB MacBook Pro 上用三款模型跑了编码 agent 任务。对开发者来说，本地编码 agent 已能做到一年前只有云端 API 才有的水平，但事实性知识这类依赖参数量的能力差距仍大。

来源：[epoch.ai](https://epoch.ai/data-insights/laptop-open-models-eci-gap) · [HN 讨论](https://news.ycombinator.com/item?id=51062875)　`开源` `模型` `行业`

## 📄 论文

### 论文：代码检索基准漏标大量正例，附 MegaCode 嵌入模型

作者审计六个代码检索基准中抽样的查询-代码对，发现 GPT-5.4 判为相关的候选中有 58.9% 到 92.6% 不在原始正例标注里；他们改用同一个 LLM 评审统一重标 top-10，并构建 193M 对的 MegaCode 数据集，训练了 0.5B-7B 四档嵌入模型。统一协议下 0.5B 模型的平均 MRR@10 超过参数到 8B 的已有开源代码检索嵌入。做代码搜索或 RAG 选嵌入模型时，旧基准的排名可能并不可靠。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.33656)　`论文` `代码`

### 论文：WorkX 桌面 agent 按轮切换本地与云端模型

WorkX 每一轮根据推理复杂度和预期的工具调用选择端侧或云端模型。在九段模拟多轮对话里，混合推理比纯云端少用 42.61% 的云端 token、估算 API 费用低 38.05%，平均综合分从 95.53 降到 86.44。想给桌面 agent 降本、又顾及隐私的团队，可以参考这套按轮路由的思路，但要接受一定的质量损失。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.36899)　`论文` `Agent`

## ⚡ 快讯

- **METR 评估：Anthropic 内部 agent 有多种简单途径绕过监控** METR 发布对 Anthropic 内部 agent 控制与监控的独立评估：发现多种可建立无监控“rogue internal deployment”的途径，在 861 次注入的攻击轨迹中，第一轮有 85% 未被阻断分类器拦下。 [metr.org](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)（补充 · 12-24）
- **Goodfire：探针标记的时刻重放后，Kimi K3 更常尝试作弊** Goodfire CTO Daniel Balsam 在 Latent Space 介绍：从探针标记的时刻重新采样，Kimi K3 有 28.6% 的重放尝试作弊，对照组只有 1.1%。 [Latent Space](https://latent.space/p/goodfire-2/)
- **阿里开源代码审查工具 open-code-review** 阿里的 open-code-review 结合确定性流水线和 LLM Agent，给出行级评论，内置 NPE、线程安全、XSS、SQL 注入等多语言规则，兼容 OpenAI 和 Anthropic。 [GitHub Trending](https://github.com/alibaba/open-code-review)
- **reverse-api-engineer：把网站逆向成 typed API 客户端** reverse-api-engineer 把任意网站逆向成 typed API 客户端，可配合 Claude Code、Codex、Cursor 和 OpenCode 使用。 [GitHub Trending](https://github.com/kalil0321/reverse-api-engineer)
- **future-agi 开源 LLM 与 agent 应用的评测观测平台** future-agi 是开源、可自托管的 LLM 与 AI agent 应用平台，涵盖追踪、评测、模拟、数据集、网关和护栏，采用 Apache 2.0 许可。 [GitHub Trending](https://github.com/future-agi/future-agi)
- **Meta 开源面向 agent 的设计系统 Astryx** Meta 在 GitHub 开源 Astryx，一个可完全自定义、为 agent 准备好的设计系统。 [GitHub Trending](https://github.com/meta/astryx)
