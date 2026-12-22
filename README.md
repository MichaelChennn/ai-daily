<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/hero-en-dark.svg">
  <img src="docs/assets/readme/hero-en-light.svg" width="100%" alt="AI Daily: an AI tech digest every morning at 06:00, where every number traces back to a primary source">
</picture>

<!-- [![deploy](https://img.shields.io/github/actions/workflow/status/MichaelChennn/ai-daily/pages.yml?branch=main&style=flat&label=deploy&logo=githubactions&logoColor=white)](https://github.com/MichaelChennn/ai-daily/actions/workflows/pages.yml) -->
[![website](https://img.shields.io/badge/website-AI%20Daily-2563EB?style=flat&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiPjxjaXJjbGUgY3g9IjEyIiBjeT0iMTIiIHI9IjEwIi8%2BPHBhdGggZD0iTTEyIDJhMTQuNSAxNC41IDAgMCAwIDAgMjAgMTQuNSAxNC41IDAgMCAwIDAtMjAiLz48cGF0aCBkPSJNMiAxMmgyMCIvPjwvc3ZnPg%3D%3D)](https://michaelchennn.github.io/ai-daily/en/)
[![RSS](https://img.shields.io/badge/RSS-feed-F26522?style=flat&logo=rss&logoColor=white)](https://michaelchennn.github.io/ai-daily/feed.en.xml)
[![edited by Claude](https://img.shields.io/badge/edited%20by-Claude-D97757?style=flat&logo=claude&logoColor=white)](https://github.com/MichaelChennn/ai-daily/tree/main/skills/ai-daily-digest)
[![skill on Agensi](https://img.shields.io/badge/skill-on%20Agensi-5763EC?style=flat)](https://www.agensi.io/skills/ai-daily-digest)
[![code: MIT](https://img.shields.io/badge/code-MIT-16A34A?style=flat)](LICENSE)
[![content: CC BY-NC 4.0](https://img.shields.io/badge/content-CC%20BY--NC%204.0-EF9421?style=flat&logo=creativecommons&logoColor=white)](https://creativecommons.org/licenses/by-nc/4.0/)

**English** · [简体中文](README.zh-CN.md)

</div>

## 01 Features

- **Every number has a source**: items come from 31 official and primary sources, plus 10 writers and newsletters. Every number, model name and version in an item has to appear in its sources or their verbatim evidence quotes. If one doesn't, the whole item is dropped, never "fixed".
- **Two editor routes**: Claude and cloud model APIs each edit the issue every day. Claude's edit takes priority as the main issue, and the API edit is shown next to it as a Beta. If both fail, a fallback issue with only titles and links goes out.
- **Chinese and English**: the English edition keeps the main issue's items and evidence and is written straight from the English originals, not translated.
- **Full-text RSS and archive**: [English RSS](https://michaelchennn.github.io/ai-daily/feed.en.xml), [Chinese RSS](https://michaelchennn.github.io/ai-daily/feed.xml); the website has the archive and fetch stats for every source.

## 02 Pipeline

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/pipeline-en-dark.svg">
  <img src="docs/assets/readme/pipeline-en-light.svg" width="100%" alt="Pipeline: 31 official and primary sources plus 10 writers and newsletters are fetched and deduped, the Claude route and the API route edit, validate checks every quote, and today's issue is chosen in the order Claude, API, fallback and published in Chinese, English and RSS">
</picture>

Every day, Berlin time: fetch and dedupe at 05:07, both routes start editing at 05:30, and the issue that passes `deploy validate` goes out at 06:00. If nothing has passed by 06:30, the fallback goes out.

Details, in Chinese: [docs/pipeline.md](docs/pipeline.md) (fetching, dedup, the quality gate) and [docs/operations.md](docs/operations.md) (schedule, publishing, website). Why two routes: [ADR 0001](docs/adr/0001-two-editor-routes.md).

## 03 Quick start

Needs Python 3.11+ and [uv](https://docs.astral.sh/uv/); the website also needs Node 24.

```bash
uv sync                                            # create .venv from uv.lock
uv run python -m deploy fetch                       # fetch today's issue → data/YYYY-MM-DD/candidates.json
uv run python -m deploy list                        # browse the candidates
uv run python -m deploy validate --check-links      # check digest.json
uv run python -m deploy render                      # digest.json → digest.md

cd web && npm ci && npm run dev                    # local site: http://localhost:4321/ai-daily/
```

The Claude route runs as `/daily-editor 2026-10-30` in Claude Code. Every command, environment variable and the API route are in [docs/cli.md](docs/cli.md) (in Chinese).

## 04 Use it as a skill

https://github.com/user-attachments/assets/33279cd2-5a56-48a9-ad16-ce98af8ff131

`ai-daily-digest` is a standalone Claude Code skill built from this repo. Type `/ai-daily-digest` in any folder: it fetches the last day of posts from the same sources, writes today's issue in English, Chinese or both, and checks every number against a quote from its source. You get `digest.md` and a local copy of this website with your own issues, opened from disk: the digest, the archive, how each issue was made and the sources. No API key, no schedule, no hosting. The pages need Node.js; uv downloads a copy if you have none.

Install it with one command (it needs [uv](https://docs.astral.sh/uv/) to run):

```bash
npx skills add MichaelChennn/ai-daily --skill ai-daily-digest
```

Add `-g` to install it for all your projects. It is also on [Agensi](https://www.agensi.io/skills/ai-daily-digest) (free), and each [`skill-v*` release](https://github.com/MichaelChennn/ai-daily/releases) has it as a zip. How it is built: [docs/cli.md](docs/cli.md) (in Chinese).

## 05 Project structure

<details>
<summary>Show the tree</summary>

```
skills/ai-daily-digest/        the ai-daily-digest skill, and the one copy of the pipeline
  SKILL.md                     the editing rules: for any agent, and both of the repo's routes
  sources.yaml                 the source list
  scripts/ai_daily.py          the skill's command line
  scripts/daily/               the Python pipeline, shared with the repo's daily run
    fetchers/                  one fetcher per kind of source
    dedup.py                   three-level dedup
    digest.py                  digest.json schema and validate
    issue.py                   an issue's folder: file names and JSON
    commands.py                fetch, list, validate, trace, page: one copy for both command lines
    publish.py                 which edit becomes the main issue
    export.py                  issues, sources and RSS → website data
skills/build.py                copies the LICENSE and the site's CSS and scripts into the skill
deploy/                        the repo's daily run, not in the skill (python -m deploy)
  cli.py                       the repo's command line
  edit.py                      the API route (steps in api_editor.py, model API in llm.py)
  ingest.py, fallback.py       bring edits into main; the fallback issue
web/                Astro website
data/YYYY-MM-DD/    each issue's candidates and digests (Chinese, English, Beta)
.claude/skills/daily-editor/   the Claude route: the skill's rules, run in this repo
.github/workflows/  fetch, edit, ingest, fallback, deploy
docs/               developer docs, ADRs, research
```

</details>

Terms are defined in [GLOSSARY.md](GLOSSARY.md); the project charter is [docs/charter/00_Project_Charter.md](docs/charter/00_Project_Charter.md) (both in Chinese).

## 06 Sources

Listed in [`sources.yaml`](skills/ai-daily-digest/sources.yaml). The website's [sources page](https://michaelchennn.github.io/ai-daily/en/sources/) shows each source's fetch stats over the last 30 issues.

<details>
<summary>Show the source list</summary>

| Kind | Sources |
|---|---|
| Official blogs | OpenAI, Anthropic News / Research, Claude Blog, Google DeepMind, Google AI, Google Research, Microsoft Research, Apple ML Research, Ai2, Mistral, Hugging Face, Meta AI, xAI, Cohere, Cursor, Liquid AI, Black Forest Labs, Stability AI, Thinking Machines, MiniMax, Kimi, DeepSeek, Qwen, ByteDance Seed, Baidu ERNIE |
| Papers | Hugging Face Daily Papers |
| Open source | GitHub Releases (14 repos including vLLM, Ollama, llama.cpp, transformers), GitHub Trending, Hugging Face Trending Models |
| Writers & newsletters | Simon Willison, Interconnects, Import AI, Latent Space, Sebastian Raschka, Andrej Karpathy, Lilian Weng, Answer.AI, Sam Altman, Ethan Mollick, Kexue.fm, Recode China AI, ChinAI |
| Community | Hacker News, Reddit (r/LocalLLaMA + r/MachineLearning) |

</details>

## 07 License

- Code: [MIT](LICENSE)
- Digest content (the issues under `data/` and the text on the website): [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit and link to the original when you republish; no commercial use.
