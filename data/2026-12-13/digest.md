# 2026-12-13 · AI 晨报

## 今日要点

- openai/math 中扩展黎曼猜想等命题的 Lean 证明在一份核验报告里全部通过检查，报告也提醒命题是否符合论文原意是另一回事。
- Cloudflare 开放决策模型 Clef-2：基于 Qwen4-35B-A3B，不生成文本，直接输出各选项的概率。
- CopilotKit 开源可自托管的 AI 同事工作区 OpenBot，任何支持 AG-UI 的 agent 都能接入。

## 🔥 头条

### 核验报告：OpenAI 扩展黎曼猜想的 Lean 证明通过全部检查

一份针对 openai/math 仓库的核验报告，检查了扩展黎曼猜想（ERH）、黎曼猜想和 GRH 等命题的 Lean 证明，结论是「all pass」：证明本身有 1,081 个模块、199,784 行 Lean，2008 个模块在 Lean 内核重放中全部通过，0 失败。报告同时强调，它只核对了 OpenAI 写的形式化命题，这些命题是否说的就是论文声称的内容，是另一个没有被这些检查解决的问题。对关注形式化数学的开发者，这是一份可复现的大规模 Lean 证明验证流程样本。

来源：[math.mit.edu](https://math.mit.edu/~drew/erh/) · [HN 讨论](https://news.ycombinator.com/item?id=50870672)　`推理` `行业`

### Cloudflare 开放决策模型 Clef-2，直接输出选项概率

Clef-2 是 Cloudflare 在 Hugging Face 上以 Apache-2.0 发布的多模态决策模型：输入文本、JSON、图片或视频形式的状态和一组带类型的问题，一次前向传播返回每个允许选项的概率，不做自由文本生成。骨干是 Qwen4-35B-A3B（BF16，含视觉编码器），上面加一个对所有问题联合打分的 schema head。做路由、分类、审批这类选项固定的决策时，可以省掉输出解析和格式出错的处理。

来源：[Hugging Face Trending Models](https://huggingface.co/Cloudflare/clef-2)　`模型` `开源` `多模态`

### CopilotKit 开源可自托管的 AI 同事工作区 OpenBot

OpenBot 是 CopilotKit 推出的可自托管 AI 同事工作区，可以选择自己的模型，内置 Bot 跑在 OpenBot 服务端，也可以通过 AG-UI 接入在其他执行平台上运行的现有 agent，工具通过 MCP 连接。应用模板以 MIT 许可开源，可以 fork、修改、换品牌；其中用到的 CopilotKit Intelligence 单独授权。想在团队内部部署多 agent 协作环境、又不想绑定闭源产品的开发者可以参考。

来源：[GitHub Trending](https://github.com/CopilotKit/OpenBot)　`Agent` `开源` `工具`

## 🧠 模型

### Meta 开放脑信号基础模型 Universal Brain Model

AI at Meta 在 Hugging Face 发布 universal-brain-base，一个统一处理 EEG、MEG、iEEG、fMRI 和 fNIRS 五类脑活动记录的基础模型；它在 113k 小时公开记录上以掩码自编码器方式预训练，base 版 12 层、宽度 768、85M 参数。许可是 cc-by-nc-4.0，只能非商用；页面说明这个 checkpoint 只用了部分预训练数据，更大的模型即将发布。做脑机接口和神经数据解码的研究者可以把它当作通用编码器。

来源：[Hugging Face Trending Models](https://huggingface.co/facebook/universal-brain-base)　`模型` `开源`

### Steelman Labs 发布电脑操作 VLA 模型 Dexter-1 0.8B

Dexter-1 0.8B 是用于电脑操作的 Vision-Language-Action 模型：给一条简短指令，它把屏幕当视频感知，直接控制光标完成点击、拖拽、滚动等鼠标操作。模型基于 Hcompany/Holo-3.1-0.8B（底座是 Qwen 3.5 0.8B），Apache 2.0 许可，设计上作为 LLM planner 的执行器，也能单独使用。做 computer-use agent 时，可以把规划和鼠标执行拆开，用小模型负责后者。

来源：[Hugging Face Trending Models](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)　`模型` `Agent` `多模态`

## 📄 论文

### Vidu S3 技术报告：实时角色、视频编辑和代码驱动游戏

Vidu S3 技术报告介绍三个模型：Vidu S3-Avatar 由语音、文字指令和参考图生成可在直播中改动作和服装的角色视频，Vidu S3-Editing 实时编辑视频流，新介绍的 Vidu S3-Game 让 agent 编写和更新游戏代码、再由流式视频模型按指定风格渲染画面。三者都用大型 MoE 骨干，在消费级 GPU 上实时输出 1080p，并支持左右眼同步视图。报告给出了这套实时视频系统的设计细节，适合做互动视频和游戏生成的开发者参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.05429)　`论文` `视频`

### Seoul Drive Model：把首尔街道和交通变成可编程驾驶世界

这篇论文把城市级交通仿真和视频生成结合：在基于车道级地图、信号数据和交通测量的首尔仿真里，LLM server agent 把自然语言的 what-if 请求转成可执行程序并依据仿真结果修正，client agents 驾驶周围车辆。视频生成器以仿真状态和街景图为条件，从任意车辆视角渲染，Consensus Cache 保证各个独立生成的视角呈现同一个世界。它展示了让世界模型不仅还原城市外观、还能回答交通假设问题的一种做法。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.11222)　`论文` `视频` `Agent`

### ECOS：解决在线自蒸馏中奖励外推导致的训练崩溃

On-policy self-distillation（OPSD）用奖励外推放大师生对数概率差来强化监督，但作者发现这样训练在不同随机种子间很不稳定，崩溃时学生生成的熵骤降、输出变短且退化。ECOS 估计每个外推目标对生成熵的影响，保留与教师一致的目标，重新校准会过度降低熵的目标；在十五个任务和规模设置上取得更好的效果和跨种子稳定性。用自蒸馏做后训练的团队可以把熵骤降当作崩溃的早期信号。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.09310)　`论文` `训练`

## 🛠 开源与工具

### ARTEX：自托管的多 agent 自动化渗透测试系统

ARTEX 是自托管、模型无关的 LLM 驱动渗透测试系统：planner 负责探索，worker 运行真实工具，每个发现都绑定到证明它的资产和 HTTP 流量；自主操作要经过人工审批、范围/拒绝规则和 token 与轮次预算。项目是 Autumn-27/ARTEX 的社区延续版，AGPL-3.0 许可，README 要求只对自己拥有或明确获得授权的系统使用。安全团队可以拿它做有证据链的授权测试。

来源：[GitHub Trending](https://github.com/BaaRai/ARTEX)　`安全` `Agent` `开源`

### Weave Router：按请求自动选模型的 API 代理

Weave Router 是一个为每个 API 请求选择模型的代理，兼容 Anthropic、OpenAI 和 Gemini 的 API，用 HMM 分类策略在已启用的模型中挑选，支持流式、工具调用和视觉。`npx @weave-os/router` 可以把 Claude Code、Codex、Copilot、opencode 等工具接到托管版；自托管版是冻结的精简策略。项目自称路由延迟 <50ms、可省 40-70% 成本，页面没有给出评测结果，选型前最好自己测。

来源：[GitHub Trending](https://github.com/weave-os/router)　`工具` `Agent`

### LangBot：把 AI agent 接进 Discord、微信、飞书等聊天应用

LangBot 是开源的聊天应用 AI agent 平台，提供 Workflow、Agent、知识库编排和插件系统，官方维护 Discord、Telegram、Slack、LINE、QQ、微信、企业微信、飞书、钉钉等平台接入。它内置 MCP Server 和命令行工具 lbctl，方便让编码 agent 来部署和管理实例，Apache 2.0 许可可商用。需要在国内外 IM 里落地 bot 的团队可以省掉逐个平台对接的工作。

来源：[GitHub Trending](https://github.com/langbot-app/LangBot)　`Agent` `开源` `工具`

## ⚡ 快讯

- **Claude 定价页列出 Ultra 档：$200/月，每周 10x Pro 用量** Claude 定价页上的 Ultra 档每月 $200，包含 Max 的全部内容，每周 10x Pro 用量，另含每月 $200 API 额度。 [claude.com](https://claude.com/pricing) · [HN 讨论](https://news.ycombinator.com/item?id=50869666)
- **OpenAI 发布预印本，称证明了 Schanuel 猜想** OpenAI 在 openai/math 仓库发布 December 11, 2026 版预印本《Schanuel's conjecture》，称用周期估计证明了该猜想，结论尚待数学界检验。 [openai/math](https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026) · [GitHub](https://github.com/openai/math/blob/main/preprints/Schanuels-conjecture-December-11-2026/paper.pdf)
- **Anthropic 安全负责人谈防守方如何应对 AI 驱动的攻击** Anthropic 网络安全负责人 Michael Moore 介绍安全团队现在可以采取的防御步骤，并解释他为什么认为长期来看 AI 会利好防守方。 [Claude Blog](https://claude.com/resources/articles/giving-defenders-the-advantage-in-the-ai-transition)
- **科学空间发布 any-gram：训练一次即可当任意阶 n-gram 用** 科学空间博客分享小工具 any-gram，训练一次就能随时当作 1-gram、6-gram 乃至无穷阶的统计语言模型使用；背景是作者发现分词库 BytePiece 优化的 uni-gram BPB 与 LLM 的目标并不一致。 [科学空间](https://kexue.fm/archives/12048)
