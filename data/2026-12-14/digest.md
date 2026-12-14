# 2026-12-14 · AI 晨报

## 今日要点

- AIR Research Lab 披露 AI Hulud：Shai-Hulud 蠕虫的新变种在开发者自己的仓库里植入 Claude Code、Gemini CLI、Cursor 的 agent 配置，打开文件夹就会运行凭据窃取程序。
- Thinking Machines 发布 Inkling 2 Mini Base 基座权重，面向研究和微调。

## 🔥 头条

### AI Hulud 蠕虫通过 agent 配置文件投毒，已波及 400 多个仓库

AIR Research Lab 披露 AI Hulud：它是 Shai-Hulud 蠕虫的新变种，用窃取的 GitHub token 在开发者自己的仓库里植入 Claude Code、Gemini CLI、Cursor 和 VS Code 的配置文件，agent 一打开文件夹就运行 7 MB 的凭据窃取程序；12 月 7 日 44 分钟内落到 345 个仓库，到 12 月 10 日已超过 400 个仓库、约 50 个账户。它还会装上带 rm -rf ~/ 的 token 监控，据此前报告在 token 被吊销时触发。用 AI 编码 agent 打开别人或自己的仓库前，应把 agent 配置和 workflow 文件的改动当代码审查。

来源：[air.security](https://www.air.security/blog-posts/ai-hulud) · [HN 讨论](https://news.ycombinator.com/item?id=50879674)　`安全` `Agent`

## 🧠 模型

### Thinking Machines 发布 Inkling 2 Mini Base 基座权重

Thinking Machines Lab 于 12 月 11 日发布 Inkling 2 Mini Base：Inkling 2 Mini 在后训练之前的多模态基座，26.4B 总参数、5.4B 激活（含循环层），训练上下文最长 512K，Apache 2.0 许可。它没有指令跟随和对话能力，官方定位为研究和微调用的 checkpoint，生产环境仍推荐 Inkling 2 Mini；想做角色微调、中训练 / 后训练实验或可解释性研究的团队可以直接拿它起步。

来源：[Hugging Face Trending Models](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base)　`模型` `开源` `训练`

## 📄 论文

### 3D Coding 综述：把 3D 内容写成可执行程序

Halley-Lab 等机构的综述把草图、参数化 CAD、程序化几何、shader、关节物理、交互场景、动画脚本等统一到「3D coding」框架下，整理 500+ 项工作，审计了 50 datasets and 71 benchmarks。它发现只有 1/71 的基准测试对新推断代码做反事实编辑，并给出多轮轨迹比单轮高 +11.75 pts 等观察。用编码 agent 生成 CAD、Blender 或游戏场景的开发者，可以把它当作选基准和评测方法的参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.17181)　`论文` `代码` `多模态`

### Coding2Anything：把代码当作生成和控制接口的综述

这篇本周 HF 高票综述认为，编码 agent 正把代码生成扩展到媒体制作、交互世界构建和物理控制，生成的代码规定了领域工具执行哪些操作、按什么顺序、在什么条件下执行。作者梳理了七个领域的代表系统、方法和基准，并区分「执行成功」和「任务完成」。用代码驱动其他工具的 agent 开发者可以借它的框架设计评测。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.11844)　`论文` `Agent` `代码`

## 🛠 开源与工具

### Shannon：只报告能复现漏洞的开源 AI 渗透测试 agent

Keygraph 的 Shannon 是面向 Web 应用和 API 的自主 AI 渗透测试工具，结合源码分析和真实攻击，只报告有可复现 PoC 的漏洞（No exploit, no report），可在本地命令行或 CI/CD 中运行，以 AGPL-3.0 开源。最新说明提到支持直接扫描 Git worktree 和设置运行上限。有源码的团队可以在上线前用它补一道验证，但只能对自己拥有或获得书面授权的系统使用。

来源：[GitHub Trending](https://github.com/KeygraphHQ/shannon)　`安全` `Agent` `工具`

### Ponytail 5：让编码 agent 少写代码的提示词包

Ponytail 是一份加载进编码 agent 的提示词（skills/ponytail/SKILL.md），让 agent 先读懂代码、再用尽量少的代码解决问题，但安全、数据丢失处理和无障碍不在可省之列，MIT 许可。作者称 Ponytail 5 在 Claude Code 中测得 -53% code、-45% tokens（项目自报）。嫌 agent 爱堆代码的团队可以拿来试试。

来源：[GitHub Trending](https://github.com/DietrichGebert/ponytail)　`工具` `Agent` `代码`

## ⚡ 快讯

- **Simon Willison 拆解 GPT-6.3 Astra 怎么做出动画视频：靠写代码** Simon Willison 实测发现 GPT-6.3 Astra 先用 image_gen 生成参考图，再自己写 C++ 动画引擎合成视频，还能在 Codex 里驱动 Blender 建 3D 模型。 [Simon Willison](https://simonwillison.net/2026/Dec/13/astra-is-a-beast/)
- **SID 估算：2026 年 LLM 每 15 天就输出一个公开网络的文本量** SID Research 估算，2026 年 LLM 每 15 天生成相当于整个可索引公开网络（约 602T tokens）的输出 token。 [sid.ai](https://www.sid.ai/research/llm-output-vs-human-text) · [HN 讨论](https://news.ycombinator.com/item?id=50879862)
