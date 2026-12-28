# 2026-12-28 · AI 晨报

## 今日要点

- Google DeepMind 开始在 Gemini 最新模型上部署密码分析防护，禁止用模型削弱常用密码学的安全性。
- Intel 公布推理卡 GPU D270：最高 480GB LPDDR5X、350 瓦功耗，单卡跑 Qwen4-35B-A3B 交互场景接近每秒 1,000 个输出 token。

## 🔥 头条

### Google 为 Gemini 加上密码分析防护

Google DeepMind 将更新生成式 AI 禁止使用政策，明确禁止用其模型降低常用密码学的安全性，并已开始在最新的 Gemini 模型（目前是 Carbon 和 Neon）上部署防护，阻止用 Gemini 破解常用密码方案。迁移到后量子密码、用密码库加固软件等防御工作仍可照常进行；Google 也承认这类防护偶尔会误拒正常请求。做安全研究的开发者可能会碰到更多拒答。

来源：[Google DeepMind Blog](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) · [HN 讨论](https://news.ycombinator.com/item?id=51074534)　`安全` `模型`

### Intel 公布推理卡 GPU D270，支持 SGLang 和 vLLM

Intel 公布即将推出的推理加速卡 GPU D270：基于 Xe3P 架构，最高 480GB LPDDR5X 内存，350 瓦功耗，标准 PCIe 风冷。早期测试中，单卡跑 MXFP4 量化的 Qwen4-35B-A3B，SGLang 和 vLLM 下交互场景接近每秒 1,000 个输出 token、平均 TPOT 低于 8 毫秒。对自建推理的团队，这是 NVIDIA 之外又一个能跑主流开源框架的选择，但目前仍是预生产硬件的工程测量。

来源：[intel.com](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/gpu-d270-frontier-ai-models.html)　`硬件` `推理`

### 蚂蚁 inclusionAI 开源电脑操作 agent 模型 Agent-Venus

inclusionAI 发布 Agent-Venus 系列多模态 MoE agent 模型，面向工具、文件、浏览器和桌面应用操作，Apache 2.0 许可；其中 Agent-Venus-35BA3B 基于 Qwen4-35B-A3B，总参数 35B、激活 3B，在 19 个基准上超过基座。模型卡给出了 vLLM 单卡部署示例，并配套 19 个原生桌面工具的 CUA Skill。想在本地跑电脑操作 agent 的开发者可以直接试用。

来源：[Hugging Face Trending Models](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)　`开源` `Agent` `模型`

## 📄 论文

### 论文：多教师在线蒸馏基准，基础方法已接近教师

浙江大学与蚂蚁集团的作者在 6 个能力领域、3 个 Qwen3.5 学生规模（2B / 4B / 9B）上评测 10 种多教师在线蒸馏（MOPD）方法，共 14 个基准、450 次检查点评测、12,915.4 TPU 小时。结论是用标准 OPD 目标的基础 MOPD 已接近领域教师的组合水平，最终精度提升空间有限，差别主要在收敛速度、稳定性和计算成本。做后训练、要把多个专家模型合成一个的团队，可以先从基础方法起步。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.36522)（补充 · 12-24）　`论文` `训练`

### 论文：美团 RSI-Kernel 让 kernel 优化 agent 自我改进搜索策略

美团 LongCat 团队提出 RSI-Kernel，一个双循环的 AI 加速器 kernel 优化框架：内循环按证据迭代 kernel，外循环提炼可复用规则并传给下一代优化器。预先计入约 16M token 的策略学习成本后，它在 QuantMatmul 上比持续运行的 Codex CLI 高 +3.01 分。用编码 agent 做性能优化时，这说明积累搜索规则比单纯多跑几轮更能跳出局部最优。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.33075)（补充 · 12-24）　`论文` `代码` `Agent`

## 🛠 开源与工具

### Agent Reach：让 agent 只读访问小红书、B站等平台

Agent Reach 是 MIT 许可的开源 CLI，可装进 Claude Code、Codex、Cursor 等 agent，让它们搜索和读取 B站、YouTube、Reddit、小红书等平台内容。它只读、不发帖，登录态只留在本机。需要让 agent 读中文社区内容的开发者可以直接用，但仓库建议用小号登录。

来源：[GitHub Trending](https://github.com/Panniantong/Agent-Reach)　`工具` `Agent` `开源`

### E2B 对比 Firecracker 与 gVisor 做 agent 沙箱

E2B 的文章对比两种 agent 沙箱：Firecracker 给每个沙箱独立 Linux 内核，适合要起数据库、跑测试、构建 Docker 的 agent；gVisor 更适合工具链固定且经过测试的 agent，还能在没有 KVM 的云主机上运行并使用 NVIDIA GPU。E2B 自己用 Firecracker，选型时要考虑这一立场。

来源：[e2b.dev](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes)（补充 · 12-24）　`Agent` `安全` `工具`
