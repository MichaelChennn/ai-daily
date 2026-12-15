# 2026-12-15 · AI 晨报

## 今日要点

- DeepSeek 发布 DeepSeek-V4.1-Flash-1214，强化并行工具调用和电脑操作，权重以 MIT 许可开放。
- OpenAI 推出 Skydive，让 ChatGPT 实时操作 Mac；Google 推出新的 Gemini agent，把聊天和后台任务放进同一个对话。
- Claude Enterprise 上线 beta 版模型路由 Auto，按每个新对话的第一条消息挑选 Haiku 5.5、Sonnet 5.5 或 Opus 5.5。

## 🔥 头条

### DeepSeek 发布 V4.1-Flash-1214：并行工具调用、电脑操作

DeepSeek-V4.1-Flash-1214 已在网页、App 和 API 上线，API 调用方式不变；它用并行工具调用缩短端到端任务时间，并改进长程电脑操作，权重以 MIT 许可放在 Hugging Face。官方称整体表现可比大它数倍的开源模型，但与领先闭源模型仍有差距，在 DeepSWE v1.1 和 Terminal-Bench 4.1 上的性能–耗时曲线明显改善。对开发者来说，现有 API 接入无需改动就能用上新版本，也可以本地部署做 agent。

来源：[DeepSeek News](https://api-docs.deepseek.com/news/news261214/) · [Hugging Face Trending Models](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · [HN 讨论](https://news.ycombinator.com/item?id=50889013) · [openrouter.ai](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1214)　`模型` `开源` `Agent`

### OpenAI 推出 Skydive：让 ChatGPT 实时操作 Mac

Skydive 是 ChatGPT macOS 桌面版里的新功能，用文字或语音下指令，它看着屏幕实时点击、输入、切换应用；它向模型发送整个桌面的实时视频流，而不是一张张截图。OpenAI 称其响应速度是现有 ChatGPT computer use 的 17 倍（Fastest 档 26 倍），在 OSWorld 2.1 上每个任务约 2 分钟，之前是 11 分钟，准确率相近。目前面向 EEA、英国和瑞士以外的 Pro 用户以及全球 Business Premium 用户，Windows 版尚未推出。

来源：[OpenAI News](https://openai.com/index/meet-skydive)　`Agent` `产品`

### Google 推出新的 Gemini agent：聊天与后台任务合为一个对话

新的 Gemini agent 把快速提问、长期计划和后台任务放进同一个连续对话，可以用语音、摄像头或屏幕共享交代任务，每天早上汇总 Gmail 和日历，发消息、改日程、预订或付款前都会先请用户确认。它免费向美国、加拿大、澳大利亚和韩国 18 岁以上的个人 Google 账号推出，覆盖移动端、网页和桌面。对做 agent 产品的开发者，这是大厂把后台任务和主动提醒做成默认入口的一个参照。

来源：[gemini.google](https://gemini.google/overview/agent/) · [HN 讨论](https://news.ycombinator.com/item?id=50893169)　`Agent` `产品`

### Claude Enterprise 推出 beta 版模型路由 Auto

管理员开启后，Auto 成为模型选择器的默认项，Claude 读取每个新对话的第一条消息，在 Haiku 5.5、Sonnet 5.5 和 Opus 5.5 之间选择模型和 effort 档位。Anthropic 的测试中 Auto 整体大致成本持平，但因组织而异，原来默认用小模型的组织花费略高。对企业管理员来说，这省去了让员工自己判断该用哪个模型的麻烦。

来源：[Claude Blog](https://claude.com/resources/articles/auto-model-router)　`产品` `模型`

## 🧠 模型

### 字节 Seed 发布 3D 生成模型 Seed3D 3.0

Seed3D 3.0 相比 Seed3D 2.0 几何更精细、纹理和材质更细致，几何分辨率最高 4K，PBR 纹理可选 4K 和 8K；提供 Low 到 Ultra 五档几何精度，可输入一到六张参考图，并能单独细化选中的部件。API 计划在 BytePlus 上线，目前没有开放权重。适合关注 3D 资产生产、仿真和 3D 打印流程的开发者留意。

来源：[ByteDance Seed](https://seed.bytedance.com/en/blog/introducing-seed3d-3-0-finer-detail-more-control)　`模型` `图像`

## 📄 论文

### OpenSauce：用编码 agent 把机器人经验蒸馏成可迁移技能

论文让编码 agent 把调试机器人任务的经验写成与平台无关的技能，再由另一个 agent 适配到新机器人，不需要新数据或重新训练；sim-to-real 迁移的平均成功率从 30.0% 提到 89.4%，sim-to-sim 从 41.1% 到 93.3%。作者把 OpenSauce 作为开源机器人技能平台发布，对做具身 agent 的开发者是“用技能代替权重”的一条可试路线。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.17072)　`论文` `Agent` `开源`

### Lento 1.0：基于 Qwen3.8-27B 的开放权重实时机器人 agent

Lento 1.0 在 Qwen3.8-27B 上只用 6.6k 条仿真闭环轨迹做 SFT，不用 RL 和真机数据；8 个仿真基准的总体成功率从基座的 7.04% 提到 52.44%，接近 GPT-6 Astra 的 54.40%，迁移到 Franka FR3 真机平均 82.5%。权重 RLinf/Lento-1.0 和推理加速代码已公开，想用开放模型做低延迟机器人控制可以直接参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.18627)　`论文` `Agent` `开源`

### Qwen-Image-2.1 技术报告：统一生成、编辑与透明图

报告介绍 Qwen-Image-2.1 如何在一个模型里统一文生图、单图和多图编辑以及透明图生成：用对齐的 RGB 和 RGBA VAE，并设计混合粒度因果注意力，把参考图和编辑指令预先算成静态 KV cache；在 1024x1024、八张参考图的设置下端到端提速 6.70x。模型权重此前已在 Hugging Face 发布，采用 Qwen Research License，这份报告补上了训练和加速细节。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.18943) · [QwenLM/Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1)　`论文` `图像` `开源`

### RSI-Compass：评测自主研究与递归自我改进的框架

RSI-Compass 是一个开放、可扩展的评测框架和基准套件，在防泄漏的设置下衡量自主研究、自我改进和递归自我改进。作者评测了六个前沿研究系统和三种自我进化范式，发现没有一个系统全面领先，外层循环的自我改进能让中档 agent 追上更强的静态系统，但激进的进化更新容易负迁移。给做研究型 agent 的团队提供了一套可复用的评测。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.18769)　`论文` `Agent`

## 🛠 开源与工具

### Claude Code v2.1.347：新增 /eval-builder，拦截删除主目录的命令

新版加入 /eval-builder（付费计划 beta），用过去的 pull request 测试 /code-review，看 REVIEW.md 的修改是否有用；auto mode 拦下操作后可以按 ctrl+x y 永久允许或 ctrl+x o 允许一次。在 macOS、Linux 和 WSL 上，它会拒绝删除主目录、整个磁盘或顶层系统目录，脚本里也不例外。

来源：[GitHub Releases](https://github.com/anthropics/claude-code/releases/tag/v2.1.347)　`工具` `代码` `Agent`

### HeyGen 开源 HyperFrames：用 HTML 写视频、让 agent 剪片

HyperFrames 是 HeyGen 的开源 AI 视频编辑器，底层框架把 HTML、CSS、JavaScript、媒体和动画渲染成确定性的 MP4，同样输入得到同样的帧，适合 CI 和回归测试。它以 Apache 2.0 许可发布，可以在 Claude Code、Codex 和 Cursor 里通过 skills 调用，今天在 GitHub Trending 排第 1。想让编码 agent 直接产出视频的开发者可以试试。

来源：[GitHub Trending](https://github.com/heygen-com/hyperframes)　`开源` `工具` `视频`

### IBM 提出 Programmatic Inference：把请求编译成自带校验的程序

ProgInf 用一个 LoRA 适配的生成器为每个请求写一段 Python 程序，程序里调用模型并附带检查，失败就带着反馈重试，再由 Granite 4.1 基座模型执行。在七个指令遵循基准上，Granite 4.1 3B 的平均分从 37.4 提到 42.1，8B 从 41.0 提到 46.3。程序用开源的 Mellea 库编写，适配器本身尚未发布。

来源：[Hugging Face Blog](https://huggingface.co/blog/ibm-research/programmatic-inference)　`推理` `工具`

### 微软研究：小幅改权重就能去掉拒答，Fool's Gold 防御仍然有效

Microsoft Azure 研究者让 Claude Opus 5.5 只改动 Qwen3-14B 和 Qwen3.5-27B 0.04-0.39% 的权重，就去掉了拒答行为；但加了训练型防御 Fool's Gold 的模型，53-96% 看似有用的有害回答仍带关键缺陷。他们把方法做成工具包 Sparbliterate，在七个模型上把 HarmBench 攻击成功率提到 71.7–93.7%。对开放权重模型的安全设计，这说明只靠拒答不够。

来源：[Microsoft Research](https://www.microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/)　`安全` `开源`

## ⚡ 快讯

- **langchain-openai 1.8.10 新增提示缓存中间件** langchain-openai==1.8.10 加入 OpenAIPromptCachingMiddleware，并刷新了模型 profile 数据。 [GitHub Releases](https://github.com/langchain-ai/langchain/releases/tag/langchain-openai%3D%3D1.8.10)
- **Sebastian Raschka 上线 LLM Memory Calculator** 这个网页工具按权重精度、KV cache 精度、上下文长度和 batch size 估算推理显存，也能按显存预算列出得分最高的模型。 [sebastianraschka.com](https://sebastianraschka.com/llm-architecture-gallery/memory-calculator/) · [HN 讨论](https://news.ycombinator.com/item?id=50891904)
- **MIT 学者用 Claude Code 核验 Alpöge 的 Lean 证明** Andrew Sutherland（MIT）用 Claude Code 检查了 15 个 Lean 项目，Alpöge 公布的 41 条命题全部被证明并通过已完成的检查，但命题是否表达了原意另当别论。 [math.mit.edu](https://math.mit.edu/~drew/alpoge-anon-claude/index.html) · [HN 讨论](https://news.ycombinator.com/item?id=50899093)
- **OpenAI 表示不追求完全递归自我改进** OpenAI 称不会追求完全的递归自我改进，训练或部署前需要人审阅的 safety case，并把内部名为 “RSI” 的团队改名为 Research Intelligence。 [OpenAI News](https://openai.com/index/preserving-human-understanding)
- **Interconnects：美国两项法案草案或冲击开放权重模型** Interconnects 的 Nathan 认为反开源 AI 监管正迎来近几年最大一波，点名 SAFE AI Act（把微调的责任推回原始开发者）和要求开放权重模型做 know your customer 的 TRACE Act。 [Interconnects](https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek)
