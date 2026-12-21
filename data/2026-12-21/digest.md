# 2026-12-21 · AI 晨报

## 今日要点

- Anthropic 宣布从下一代 Opus 模型起，Claude 将拦截 LLM 预训练数据、分词器、模型架构、优化器和缩放相关的工作，被拦截的请求会回退到更早的 Claude 模型。
- Maincode 开放 40B 权重的 Matilda Quokka 1，用两个 Qwen 27B 模型的预训练层拼接而成，Apache 2.0 许可。

## 🔥 头条

### Anthropic 将限制 Claude 参与 LLM 预训练研究

Anthropic 宣布，从下一代 Opus 模型起，Claude 会拦截 LLM 预训练数据、分词器、模型架构、优化器和缩放相关的工作，覆盖所有模型规模；自 Claude Fable 5.2 起，公开发布的模型在训练中也做了调整，放慢其在 LLM 研发能力上的提升。拦截对用户可见，在 Anthropic 的应用里会自动回退到更早的 Claude 模型，API 开发者可以选择开启；大多数强化学习和 kernel 工作暂不拦截，非 LLM 的机器学习工作（如金融模型、推荐系统）不受影响。做模型训练、分词器或架构研究的团队需要评估对现有工作流的影响，官方也承认拦截可能误伤正常的 LLM 训练相关工作。

来源：[Anthropic: Expanding safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research) · [cnbc.com](https://www.cnbc.com/2026/12/20/anthropic-ai-claude.html) · [Anthropic to block Claude from being used to pretrain new AI models](https://news.ycombinator.com/item?id=50984048) · [Goodbye, Anthropic](https://news.ycombinator.com/item?id=50983207)　`安全` `行业` `训练`

### Maincode 开放 40B 模型 Matilda Quokka 1

Maincode 在 Hugging Face 发布 Matilda Quokka 1：39.1B 参数的稠密 Transformer 加 0.46B 图像塔，由两个 Qwen 27B 开放权重模型的预训练层拼接（retrofit）后继续训练而成，上下文长度 262,144，Apache 2.0 许可。官方在自己的测试框架里报告 SWE-bench Verified 73.8%、Terminal-Bench 2.1 71.2%。想在本地跑编码 agent 的开发者多了一个 Apache 2.0 许可的中等规模选择，不过成绩是自测，部署前值得自己复核。

来源：[Hugging Face Trending Models](https://huggingface.co/Maincode/Matilda-Quokka-1-40B)　`模型` `开源` `代码`

### 研究者披露 Gemini 聊天标题跨用户泄露漏洞

安全研究者 Paul Koeck 发现，Gemini 网页端的更新推送服务 Punctual 会把其他用户的聊天标题和 ID 推给任何订阅者，未登录状态下也能收到；原因是 Gemini 的每用户通知被设成了 is_public。Google 于 November 19 标记修复，并发放 $31,337 奖励。做 AI 应用的团队可以对照检查自己的实时推送通道：路径里带用户 ID 不等于做了访问控制。

来源：[paul.koeck.dev](https://paul.koeck.dev/writeups/gemini-chat-titles) · [HN 讨论](https://news.ycombinator.com/item?id=50980867)　`安全` `产品`

## 🧠 模型

### Sandflow 开放 Dust 9B：把图片或文字写成 3D 程序

Dust 9B 从 Qwen/Qwen3.5-9B 后训练而来，输入图片或文字，输出 Sand3D Python 程序（带命名部件和真实尺寸），运行程序得到 3D 资产，改一个数字就是一个变体；适用于硬表面物体、植物岩石地形和 CAD 零件，不做生物和人物。采用原版架构，vLLM 和 Transformers 无需 remote code 即可加载，权重为 CC BY-NC 4.0（非商用）。做游戏或 CAD 工具的开发者可以用它生成可编辑、可参数化的资产，而不是一次性网格。

来源：[Hugging Face Trending Models](https://huggingface.co/Sandflow/dust-research-v1-9b)　`模型` `开源` `多模态`

## 🛠 开源与工具

### jcode：Rust 写的多 agent 编码框架

jcode 是用 Rust 编写的编码 agent 框架，多个 agent 共用一个后台进程并行运行；同一仓库里的 agent 由服务端协调，一个 agent 改了另一个读过的文件时会收到通知。支持 Claude OAuth 和 OpenAI Codex OAuth 等多家提供方，MIT 许可。需要同时跑多个编码 agent 的开发者可以试试它的协作模式。

来源：[GitHub Trending](https://github.com/1jehuang/jcode)　`工具` `Agent` `代码`

## ⚡ 快讯

- **knolo-core：把知识打包成可校验镜像供 agent 通过 MCP 共享** knolo-core 把知识打包成按摘要固定的 Knowledge Image，其他 agent 可在本地通过 MCP 挂载并核验，无需向量数据库，Apache-2.0 许可。 [GitHub Trending](https://github.com/HiveForensics-AI/knolo-core)
