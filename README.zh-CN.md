<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/hero-zh-dark.svg">
  <img src="docs/assets/readme/hero-zh-light.svg" width="100%" alt="AI 晨报：每天 06:00 一期 AI 技术日报，每个数字都能追到一手来源的原文">
</picture>

[![deploy](https://img.shields.io/github/actions/workflow/status/MichaelChennn/ai-daily/pages.yml?branch=main&style=flat&label=deploy&logo=githubactions&logoColor=white)](https://github.com/MichaelChennn/ai-daily/actions/workflows/pages.yml)
[![网站](https://img.shields.io/badge/%E7%BD%91%E7%AB%99-AI%20%E6%99%A8%E6%8A%A5-2563EB?style=flat&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiPjxjaXJjbGUgY3g9IjEyIiBjeT0iMTIiIHI9IjEwIi8%2BPHBhdGggZD0iTTEyIDJhMTQuNSAxNC41IDAgMCAwIDAgMjAgMTQuNSAxNC41IDAgMCAwIDAtMjAiLz48cGF0aCBkPSJNMiAxMmgyMCIvPjwvc3ZnPg%3D%3D)](https://michaelchennn.github.io/ai-daily/)
[![RSS](https://img.shields.io/badge/RSS-%E8%AE%A2%E9%98%85-F26522?style=flat&logo=rss&logoColor=white)](https://michaelchennn.github.io/ai-daily/feed.xml)
[![edited by Claude](https://img.shields.io/badge/edited%20by-Claude-D97757?style=flat&logo=claude&logoColor=white)](https://github.com/MichaelChennn/ai-daily/tree/main/skills/ai-daily-digest)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB?style=flat&logo=python&logoColor=white)](pyproject.toml)
[![built with Astro](https://img.shields.io/badge/built%20with-Astro-BC52EE?style=flat&logo=astro&logoColor=white)](web/)
[![skill on Agensi](https://img.shields.io/badge/skill-on%20Agensi-5763EC?style=flat)](https://www.agensi.io/skills/ai-daily-digest)
[![code: MIT](https://img.shields.io/badge/code-MIT-16A34A?style=flat)](LICENSE)
[![content: CC BY-NC 4.0](https://img.shields.io/badge/content-CC%20BY--NC%204.0-EF9421?style=flat&logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)

[English](README.md) · **简体中文**

</div>

## 01 功能

- **每个数字都有出处**：信源分两类：官方和一手 31 个，博主与周报 10 个。正文里的每个数字、模型名和版本号都要能在来源和逐字摘录的 evidence 里找到，找不到就整条删掉，不做“修正”。
- **两条编辑通道**：Claude 和云端模型 API 每天各编一份。Claude 那份优先成为主版，API 那份作为 Beta 版并排展示；两条都失败时，发布只有标题和链接的降级版。
- **中英双语**：英文版沿用主版的条目和 evidence，依据英文原文直接写成，不是翻译。
- **全文 RSS 与归档**：[中文 RSS](https://michaelchennn.github.io/ai-daily/feed.xml)、[English RSS](https://michaelchennn.github.io/ai-daily/feed.en.xml)；网站上有往期归档和每个信源的抓取统计。

## 02 流水线

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/pipeline-zh-dark.svg">
  <img src="docs/assets/readme/pipeline-zh-light.svg" width="100%" alt="流水线：官方和一手 31 个、博主与周报 10 个信源抓取去重后交给 Claude 通道和 API 通道编辑，validate 逐条核对引文，通过后按 Claude 通道、API 通道、降级版的顺序选出今日日报，发布中文、英文和 RSS">
</picture>

每天柏林时间 05:07 抓取并去重，05:30 两条通道开始编辑，`deploy validate` 逐条核对后在 06:00 发布；06:30 还没有合格的日报就发布降级版。

细节见 [docs/pipeline.md](docs/pipeline.md)（抓取、去重、质量闸门）和 [docs/operations.md](docs/operations.md)（定时任务、发布、网站）。两条通道的取舍见 [ADR 0001](docs/adr/0001-two-editor-routes.md)。

## 03 快速开始

需要 Python 3.11+ 和 [uv](https://docs.astral.sh/uv/)；网站另需 Node 24。

```bash
uv sync                                            # 按 uv.lock 建好 .venv
uv run python -m deploy fetch                       # 抓取今天这一期 → data/YYYY-MM-DD/candidates.json
uv run python -m deploy list                        # 浏览候选
uv run python -m deploy validate --check-links      # 校验 digest.json
uv run python -m deploy render                      # digest.json → digest.md

cd web && npm ci && npm run dev                    # 本地网站：http://localhost:4321/ai-daily/
```

Claude 通道在 Claude Code 里运行 `/daily-editor 2026-10-30`。全部命令、环境变量和 API 通道的用法见 [docs/cli.md](docs/cli.md)。

## 04 作为 skill 使用

https://github.com/user-attachments/assets/33279cd2-5a56-48a9-ad16-ce98af8ff131

`ai-daily-digest` 是从本仓库打包出来的独立 Claude Code skill。在任意文件夹里输入 `/ai-daily-digest`，它会抓取同一批信源过去一天的内容，写出今天这一期（英文、中文或两种都写），并逐个核对每个数字都出现在原文引文里。输出 `digest.md`，以及一份装着你自己各期日报的本地网站（日报、归档、生成过程、信息源），双击就能打开。不需要 API key，没有定时任务，也不用部署。生成网页要用 Node.js，没有的话 uv 会自动下载一份。

一条命令安装（运行时需要 [uv](https://docs.astral.sh/uv/)）：

```bash
npx skills add MichaelChennn/ai-daily --skill ai-daily-digest
```

加 `-g` 装到所有项目。也可以在 [Agensi](https://www.agensi.io/skills/ai-daily-digest) 免费安装，或从各个 [`skill-v*` Release](https://github.com/MichaelChennn/ai-daily/releases) 下载 zip。打包方式见 [docs/cli.md](docs/cli.md)。

## 05 项目结构

<details>
<summary>展开目录</summary>

```
skills/ai-daily-digest/        ai-daily-digest skill，也是流水线唯一的一份代码
  SKILL.md                     编辑规则：任意 agent 和 repo 的两条通道都用它
  sources.yaml                 信源白名单
  scripts/ai_daily.py          skill 的命令行
  scripts/daily/               Python 流水线，repo 每天运行也用它
    fetchers/                  各类信源的抓取器
    dedup.py                   三层去重
    digest.py                  digest.json 的 schema 与 validate
    issue.py                   一期目录：文件名与 JSON 读写
    commands.py                fetch、list、validate、trace、page：两个命令行共用的一份
    publish.py                 选主版的规则
    export.py                  各期、信息源和 RSS → 网站数据
skills/build.py                把 LICENSE 和网站样式、脚本复制进 skill
deploy/                        repo 每天运行用的包，不进 skill（python -m deploy）
  cli.py                       repo 的命令行
  edit.py                      API 通道（编辑步骤在 api_editor.py，模型 API 在 llm.py）
  ingest.py, fallback.py       把日报并入 main；降级版
web/                Astro 网站
data/YYYY-MM-DD/    每期的候选、日报（中文、英文、Beta 版）
.claude/skills/daily-editor/   Claude 通道：在本 repo 里按 skill 的规则编辑
.github/workflows/  抓取、编辑、并入、兜底、部署
docs/               开发文档、ADR、调研
```

</details>

术语表见 [GLOSSARY.md](GLOSSARY.md)，立项书见 [docs/charter/00_Project_Charter.md](docs/charter/00_Project_Charter.md)。

## 06 信源

在 [`sources.yaml`](skills/ai-daily-digest/sources.yaml) 里登记，网站的[信息源页](https://michaelchennn.github.io/ai-daily/sources/)有每个信源最近 30 期的抓取统计。

<details>
<summary>展开信源列表</summary>

| 类别 | 信源 |
|---|---|
| 官方博客 | OpenAI、Anthropic News / Research、Claude 博客、Google DeepMind、Google AI、Google Research、Microsoft Research、Apple ML Research、Ai2、Mistral、Hugging Face、Meta AI、xAI、Cohere、Cursor、Liquid AI、Black Forest Labs、Stability AI、Thinking Machines、MiniMax、Kimi、DeepSeek、Qwen、字节 Seed、百度 ERNIE |
| 论文 | Hugging Face Daily Papers |
| 开源 | GitHub Releases（vLLM、Ollama、llama.cpp、transformers 等 14 个仓库）、GitHub Trending、Hugging Face Trending Models |
| 博主与周报 | Simon Willison、Interconnects、Import AI、Latent Space、Sebastian Raschka、Andrej Karpathy、Lilian Weng、Answer.AI、Sam Altman、Ethan Mollick、科学空间、Recode China AI、ChinAI |
| 社区 | Hacker News、Reddit（r/LocalLLaMA + r/MachineLearning） |

</details>

## 07 许可

- 代码：[MIT](LICENSE)
- 日报内容（`data/` 下的各期日报和网站上的文字）：[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)。转载请署名并链接原文，不得用于商业用途。
