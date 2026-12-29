# 2026-12-29 · AI 晨报

## 今日要点

- Anthropic 撤下了 Claude Desktop 中覆盖不到 10% 个人账户的反欺诈设备检测，并删除了收集的数据。
- FastAPI 内置了基于 FastMCP 的 MCP 服务器，用 app.mcp() 就能把函数暴露成工具。

## 🔥 头条

### Anthropic 撤下 Claude Desktop 中的反欺诈设备检测

Anthropic 称这项防滥用测试 12 月 15 日至 27 日在 Claude Desktop 中运行，覆盖不到 10% 的 Free、Pro、Max 和 Ultra 账户，不读取聊天和文档；它承认相关代码超出了测试所需，现已对所有用户关闭并删除收集的数据。用 stable 渠道的用户更新到 20.3155.2 即可移除这段代码，Team、Enterprise、API 账户和终端里的 Claude Code 不受影响。

来源：[support.claude.com](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) · [GitHub](https://github.com/LayoutXML/Umber-Finch-check) · [neowin.net](https://www.neowin.net/news/claude-desktop-quietly-ran-hidden-system-checks-on-users-pcs/)　`安全` `产品`

### FastAPI 内置 MCP 服务器支持，基于 FastMCP

安装 mcp extra 后，app.mcp() 会在 /mcp 创建一个 FastMCP 服务器，用 @mcp.tool 装饰器就能把函数暴露成 AI 应用可调用的工具。要注意 FastAPI 的依赖（包括全局依赖）对 MCP 工具不生效，默认能访问服务器的人都能调用工具，上线前应通过 app.mcp(auth=...) 加上认证。

来源：[fastapi.tiangolo.com](https://fastapi.tiangolo.com/tutorial/mcp/)　`工具` `Agent` `开源`

## 🧠 模型

### Sand AI 开放 MAGI-2 权重：482B 音视频联合生成模型

MAGI-2 共 482B 参数、每 token 激活约 27B，一次生成视频和同步声音，支持文生视频、首帧图生视频和参考图像/视频/音频生成，输出 540p 或 720p。推理需要 8 张约 240 GB 显存的 GPU；许可证只允许非商业用途免费使用，营利组织的任何使用都需另签书面许可。

来源：[Hugging Face Trending Models](https://huggingface.co/sand-ai/MAGI-2)　`模型` `视频` `多模态`

## 📄 论文

### 论文：Angle-Scheduled Muon 显式调度 Muon 的更新角步长

作者观察到用 Muon 训练时权重范数持续增长而更新范数几乎不变，每步更新相对权重的比例在隐式衰减；ASM 保留 Muon 的正交化更新方向，把每次更新长度设为当前权重范数的预定比例，让所有权重矩阵按同一角步长调度。它只增加范数计算，可直接替换 Muon，作者称在语言建模和图像分类上稳定优于 Muon 及其近期变体。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.34357)　`论文` `训练`

### 论文：Basil 1B，低算力训练的扩散推理语言模型

Basil 1B 是从零训练、面向数学、代码和科学推理的块扩散语言模型，预训练和微调约用 89B token 和 1,500 H200 GPU 小时，单节点完成。作者称它在四个推理基准上追平训练算力多 55 到 185 倍的 1.7B 到 8B 扩散模型，在一张 H200 上每秒约生成 900 token，论文公开了完整训练配方和各阶段成本。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.37545)　`论文` `模型` `推理`

### 论文：Uspace 用一个 MLLM 同时做流式 3D 重建和空间问答

Uspace 在单次因果处理视频流时，直接从 MLLM 隐状态解码每帧稠密深度和相机位姿，同时回答空间问题并决定何时回应，不需要外部几何模块。Uspace-4B 在 VSI-Bench 上得到 74.2，在 Stream3D-Bench 上回答时机准确率为 96.1%，适合需要边看视频边理解空间的机器人和 AR 应用参考。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.41456)　`论文` `多模态`

### 论文：NumericBridge 用 agent 排查 GPU 与 NPU 间的数值差异

NumericBridge 是一个开源框架，用户只需一句自然语言请求，agent 就能配置两套环境、跑实验、定位原因、实现并验证修复，还能起草上游 pull request，覆盖推理、监督微调和强化学习。截至 2026 年 12 月，社区已记录 1,109 个案例和 279 个经过验证的修复，把模型从 GPU 迁到 NPU 的团队可以先查已有案例。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.41334)　`论文` `硬件` `Agent`

## 🛠 开源与工具

### Agent Sprite Forge：让编码 agent 生成 2D 游戏美术

这套 agent 技能可根据一句请求生成角色、动作、地图，乃至能在浏览器里玩的完整游戏，支持 Claude Code、Codex、Grok 和 Antigravity，不需要 API key。README 说 Codex、Grok 或 Antigravity 都能单独完成，Claude Code 擅长指挥但不能作画，需要搭配其中之一；做独立游戏原型的开发者可以直接试用。

来源：[GitHub Trending](https://github.com/0x0funky/agent-sprite-forge)　`工具` `Agent` `图像`

## ⚡ 快讯

- **OpenAI 公开安全案例实践与输出暂停统计** OpenAI 介绍用安全案例决定训练运行何时开始或暂停，称在主线前沿强化学习和后训练中记录了至少 41 次模型输出暂停，其中 33 次源于监控或其他控制失效，并公开了一份删节版安全案例。 [OpenAI News](https://openai.com/index/openai-safety-cases-update)（补充 · 12-23）
