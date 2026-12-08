# ai-daily

- 术语（期、信源、候选、条目、主版……）：[GLOSSARY.md](GLOSSARY.md)
- 每日时间表、各 workflow 的分工、发布顺序：[docs/operations.md](docs/operations.md)
- 抓取、去重、质量闸门：[docs/pipeline.md](docs/pipeline.md)
- 命令：[docs/cli.md](docs/cli.md)；两条编辑通道的取舍：[docs/adr/](docs/adr/)
- 网页样式（#43 新风格的 token、组件、动效）：[docs/design-system.md](docs/design-system.md)；数值以 `web/src/styles/press.css` 为准，两边一起改
- 架构图、流程图：由 `docs/diagrams/gen_*.py` 生成；改图时改脚本，不要手改 HTML

CLI 的命令与参数、`data/` 下的文件格式由 workflow、daily-editor skill 和网站共用。改动前先跟用户确认。

提交前跑一次 `pre-commit install`，之后每次提交都会跑 ruff 和 pytest，与 CI 一致。

## ai-daily-digest skill（#75）

`skills/ai-daily-digest/` 是提交进 repo 的完整 skill，`npx skills add` 直接从这里安装（#79）。
其中 SKILL.md 和 `scripts/*.py` 手写；`scripts/daily/`、`sources.yaml`、`LICENSE`、`assets/web/` 由 `skills/build.py` 从 `daily/`、根目录和网站复制，不要手改（pre-commit 会重新复制，测试检查是否最新；命令见 [docs/cli.md](docs/cli.md)）。
改了这些会进 zip 的东西，同一个 PR 里把 `skills/ai-daily-digest/SKILL.md` 的 `version` 升一级（只能用数字和点，Agensi 不接受重复或更小的版本）。
合并到 main 后 `skill-release` workflow 自动打 tag `skill-v<version>`、发 GitHub Release 附上 zip，不用手动打 tag。用户再把 zip 上传到 Agensi。

