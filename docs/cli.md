# 命令行

所有命令都在仓库根目录通过 `uv run python -m deploy <命令>` 运行。先 `uv sync` 建好 `.venv`（按 `uv.lock` 装依赖、dev 工具和本项目）。

```bash
uv run python -m deploy fetch                       # 今天这一期 → data/YYYY-MM-DD/candidates.json
uv run python -m deploy fetch --date 2026-10-20     # 指定期号（柏林时间日期）
uv run python -m deploy fetch --only hackernews     # 只跑某个信源，调试用（可重复）

uv run python -m deploy list --date 2026-10-21      # 精简列出候选（给编辑看）
uv run python -m deploy list --date 2026-10-21 --backfill   # 列出补位候选：前几天打分够高、还没发过的
uv run python -m deploy health --date 2026-10-21    # 健康报告（Markdown）；--alerts FILE 把前一天没有的告警写进文件（health.yml 用）
uv run python -m deploy page <url> --grep 关键词     # 打印原始页面里关键词附近的原文，用来逐字摘录 evidence
uv run python -m deploy validate --date 2026-10-21 --check-links --drop-invalid   # 程序闸门
uv run python -m deploy degrade --date 2026-10-21   # digest.json 缺失或不合格时，写入“标题 + 链接”降级版
uv run python -m deploy render --date 2026-10-21    # digest.json → digest.md
uv run python -m deploy adopt --date 2026-10-21 --from x.json   # 按规则并入一份 digest.json（--en 并入英文版，--trace 带上那次运行的生成记录）
uv run python -m deploy ingest --ref FETCH_HEAD     # 并入编辑分支这次提交改过的全部 digest 和生成记录（ingest.yml 用）
uv run python -m deploy ingest --from-dir run/      # 并入 edit --out 留下的一次 API 通道运行（editor-api.yml 用）
uv run python -m deploy edit --model nvidia:minimaxai/minimax-m3.1-flash   # API 通道：逐个模型编辑（逗号分隔，默认取 EDITOR_API_MODEL），写 digest.api.<slug>.json；会成为主版的那份再写英文版 digest.en.<slug>.json（需要对应的 API key）
uv run python -m deploy edit --model … --out run/   # 同上，另把 digest、英文版、生成记录和顺序清单 run.json 留在 run/
uv run python -m deploy edit --en data/2026-10-21/digest.api.deepseek.json   # 只补写这一份的英文版（它会成为主版时）
uv run python -m deploy export                      # 已发布各期 → web/data/（JSON）和 web/public/feed.xml，给前端用，不提交

uv run pytest -q && uv run ruff check . && uv run ruff format --check .
```

Claude 通道的编辑环节在 Claude Code 里运行 skill：`/daily-editor 2026-10-21`（[.claude/skills/daily-editor/SKILL.md](../.claude/skills/daily-editor/SKILL.md)）。
它只写本 repo 不同的地方（命令、数据目录、中英两版、降级、提交），编辑规则在 [skills/ai-daily-digest/SKILL.md](../skills/ai-daily-digest/SKILL.md)，API 通道也读这一份（#88）。

## 环境变量

| 变量 | 用途 |
|---|---|
| `GITHUB_TOKEN` | 可选，用于 GitHub Releases（不设置时限额 60 次/小时） |
| `NVIDIA_API_KEY` | `deploy edit` 调用 NVIDIA NIM 的模型时需要 |

本地运行时把 key 写进 `.env`（已忽略），`set -a; . ./.env; set +a` 后再跑。

## 退出码

`fetch`：`0` 成功（个别信源失败只记录在输出里）；`1` 所有信源都没有拿到内容；`2` 参数错误。

## 独立 skill：ai-daily-digest（#75）

`skills/ai-daily-digest/` 是可以脱离本仓库运行的精简版：在任意文件夹里抓取、编辑、校验，输出 `digest.md` 和三种单文件 HTML（日报、生成过程、信息源，样式和脚本来自网站），没有定时任务、API 通道和网站。
它提交在 repo 里，`npx skills add MichaelChennn/ai-daily --skill ai-daily-digest` 直接从这里复制（#79）。

skill 是唯一的来源（#88）：SKILL.md、`sources.yaml` 和 `scripts/`（含 `daily` 包）只有这一份，本 repo 也从 `scripts/daily/` import 它（`pyproject.toml` 的 `package-dir`）。
本 repo 的命令行在根目录的 `deploy/` 包里（`python -m deploy`），连同 API 通道、ingest 和降级版，它们不进 skill。`fetch`、`list`、`validate`、`trace`、`page` 在 repo 和 skill 的 `scripts/ai_daily.py` 里是同一份实现（`daily/commands.py`），两边只有默认参数不同：抓取窗口（repo 按柏林时间的期号，skill 从现在往回 26 小时）和数据目录。
放在 repo 别处的 `LICENSE` 和网站的 press.css、页面脚本由 `skills/build.py` 复制到 `LICENSE`、`assets/web/`：

```bash
uv run python skills/build.py                                  # 重新复制
uv run python skills/build.py --check                          # 只检查复制的文件是否最新
uv run python skills/build.py --zip dist/ai-daily-digest.zip   # 另打一个 zip（上架 Agensi 等用）
```

`LICENSE` 和 `assets/web/` 不要手改：pre-commit 的 `skill-build` hook 在相关文件改动时重新复制，`tests/test_skill.py` 在它们和原文件不一致时失败。
`.claude/skills/daily-editor/` 是包在 skill 外面的一层，只在本 repo 内用，frontmatter 里的 `metadata.internal: true` 让 `npx skills` 不列出它。
SKILL.md 的 frontmatter 要是严格的 YAML（含 `: ` 的 description 要加引号），否则 `npx skills` 会跳过这个 skill。

改了 `skills/ai-daily-digest/` 里的任何文件（包括 `daily` 包和 `sources.yaml`），或 `web/src/` 的 press.css 和页面脚本之后，重新 build 并升 SKILL.md 的 `version`（CI 的 `skill-version` 会检查）：合并到 main 后 `skill-release` workflow 自动发 GitHub Release（tag `skill-v<version>`，附 zip）。
