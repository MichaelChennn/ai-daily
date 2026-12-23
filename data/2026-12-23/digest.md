# 2026-12-23 · AI 晨报

## 今日要点

- Prime Intellect 开源 INTELLECT-4：284B 总参数、13B 激活的 MoE agent 模型，MIT 许可，附整套训练栈。
- Google DeepMind 的安全监督 agent 在执行前审核 agent 动作，已开始在 Google Antigravity 的 Auto 模式上线。
- SGLang v1.0.1 加入免训练层循环 --training-free-loop 和在线 NVFP4 量化。

## 🔥 头条

### Prime Intellect 开源 284B MoE agent 模型 INTELLECT-4

INTELLECT-4 是从 DeepSeek-V4-Flash-Base 后训练的 MoE 模型，284B 总参数、13B 激活，1M 上下文，MIT 许可，原生以递归语言模型（RLM）方式写 Python、调工具、委派子 agent；权重与 prime-rl、verifiers、prime-agent 训练栈一起开源。在 14 个 agent 基准中有 13 个超过同底座的 DeepSeek-V4-Flash-0731。想自建长时程 agent 的团队可以直接拿到 MIT 许可的权重和整套 RL 训练流程来复现或二次训练。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.35428) · [Hugging Face Trending Models](https://huggingface.co/PrimeIntellect/INTELLECT-4)　`模型` `开源` `Agent`

### Google DeepMind 为 AI agent 加上实时安全监督 agent

DeepMind 介绍了内置的安全监督 agent：在 agent 执行前检查多步工作流中的真实动作，而不只是检查提示词和输出，高风险操作会暂停等待批准或直接阻止。它已保护 Google 内部数千万次开发者操作，并开始在 Google Antigravity 的 Auto 模式和 Gemini 应用的代码执行中上线；对抗测试中攻击成功次数比纯 AI 监控少 4x，内部约 99% 的动作不受打扰。给 agent 加“执行前审核层”、而不是只过滤输入输出，是做 agent 产品时值得参考的防御思路。

来源：[Google DeepMind Blog](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/)　`安全` `Agent`

## 📄 论文

### 微软研究院：让 agent 团队自己管理组织方式

论文提出 Self-Managing Agent Teams（SMAT），团队中每个成员都有同等权力决定成员加入、暂停、恢复和离开，并维护共享上下文。在 ProgramBench、SWE-sweep 和 Terminal-Bench 4.1 上，它在不增加成本的情况下超过独立运行、编排者主导和固定规模的团队，在 ProgramBench 上比 32-agent 团队高 8.9 分、成本低 43%。做多 agent 系统时，可以考虑把“谁来干、何时停”交给团队本身而不是固定编排器。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.34628)　`论文` `Agent`

### ProgramBench Pro：让 coding agent 黑盒重建完整 GUI 应用

新基准包含 37 个成熟应用，覆盖全栈 Web、浏览器前端、桌面文档、桌面媒体和终端 TUI，agent 只能通过黑盒界面探索参考软件，在八小时内独立实现，看不到源码、功能列表和隐藏测试。11 个前沿模型的 21 种配置中最高分为 69.1，7 个模型最佳配置也低于 35。说明从零交付完整软件仍远未解决，评估 coding agent 时可用它补上端到端场景。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.33947)　`论文` `代码` `Agent`

### 清华 CyberPlayground：仓库级 agent 漏洞发现基准

基准包含 90 个真实开源项目中的 178 个审计任务和 501 个合成漏洞，用合成新漏洞而不是移植已知 CVE，以避开预训练污染，并可控制漏洞位置和模式。评测的 9 个前沿模型中最强的也只有 61.7% 的已验证召回率。用 agent 做代码安全审计的团队可以用它找出 agent 在哪类漏洞上漏检。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.18102)　`论文` `安全` `Agent`

## 🛠 开源与工具

### SGLang v1.0.1：免训练层循环和在线 NVFP4 量化

新版本加入 --training-free-loop，推理时把模型中间层多跑几遍、无需重训，gpt-oss-20b 在低推理强度下 AIME 2025 提高 7.6 分，推理 token 多约 40%；--quantization nvfp4_online 让 BF16 或 FP8 checkpoint 不经转换直接以 NVFP4 服务，Qwen3.6-27B 在一张 B300 上解码快 1.8x、显存从 51 GB 降到 19 GB。还运行在 PyTorch 2.15 for CUDA 13.4 上。自建推理服务的团队可直接升级试用这两项开关。

来源：[GitHub Releases](https://github.com/sgl-project/sglang/releases/tag/v1.0.1)　`工具` `推理` `开源`

### Codex 0.180.0：codex exec 可设推理强度，跟踪长时 MCP 任务

codex exec 和 codex review 新增 --effort 设置推理强度，本地运行还支持 --verbosity 和 --reasoning-summary；Codex 能跟踪长时间运行的 MCP 任务直到完成，并在 TUI 和 codex exec 中显示实时进度。符合条件的 workspace-write 会话默认改为自动审批审查。在脚本和 CI 里调用 Codex 的开发者可以按任务调低或调高推理成本。

来源：[GitHub Releases](https://github.com/openai/codex/releases/tag/rust-v0.180.0)　`工具` `代码` `Agent`

### NVIDIA 开源 NOCA：研究安全电脑操作 agent 的工具包

NOCA 是面向研究者的实验性工具包，在隔离的目标机上跨桌面应用、浏览器和终端运行 agent 任务，由 planner 提出步骤、executor 执行、assessor 按任务要求评估结果，可配置工具审批并记录动作以供分析。规划和执行角色可接不同的 OpenAI 兼容端点，不附带模型权重，NVIDIA 代码采用 Apache License 2.0。想测试电脑操作 agent 的沙箱、凭据隔离等防护效果，可以拿它当实验台。

来源：[GitHub Trending](https://github.com/NVIDIA/NOCA)　`工具` `Agent` `开源`

## ⚡ 快讯

- **Mistral 成立科学发现团队 Mistral Discovery** Mistral 宣布成立 Mistral Discovery 研究团队，现有十几位科学家，称 Mistral 5 Flash 在今年 IMO 拿到满分 42/42。 [Mistral AI News](https://mistral.ai/news/mistral-discovery/)
- **Riemann-8K：从黎曼假设 Lean 证明库挖出可验证训练数据** 上海交大用黎曼假设 Lean 证明库构建 8,058 条经 Lean 验证的推理示范，微调后 Qwen3.8-27B 在 miniF2F 上的 pass@4 从 39.34% 升至 70.49%。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.32252)
- **SpaghettiCodeBench：衡量 agent 写出的代码是否好维护** 北大的新基准让独立维护者在 agent 构建的仓库上完成后续任务，10 个构建模型的 Future Pass@20 在 50.3% 到 74.7% 之间，低于参考实现的 93.3%。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.25624)
- **StrideKV：批量长上下文解码按固定步长复用 KV 检索** StrideKV 在整个 batch 上按固定间隔每 s 步才检索一次 KV 条目，针对检索在 60K 上下文下最多占关键路径 77.1% 的问题。 [Hugging Face Daily Papers](https://huggingface.co/papers/2612.35527)
