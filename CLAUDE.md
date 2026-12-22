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
它是唯一的来源（#88）：SKILL.md、`sources.yaml` 和 `scripts/`（含 `daily` 包）只有这一份。
编辑规则只写在这份 SKILL.md 里（英文）：Claude 通道的 `.claude/skills/daily-editor/` 只写本 repo 不同的地方，API 通道（`deploy/api_editor.py`）读它的第 2、4、5、7 节。改规则就改这一份，章节编号别动。
根目录的 `deploy/` 是 repo 每天运行用的包（命令行 `python -m deploy`、API 通道、ingest、降级版），只在 repo 里、不进 zip；它 import skill 的 `daily`，反过来不行（`tests/test_skill.py` 检查）。抓取、列候选、校验、记录、查原文这几个命令两边共用 `daily/commands.py`。`LICENSE`、`web/` 由 `skills/build.py` 从根目录和网站复制，不要手改（pre-commit 会重新复制，测试检查是否最新；命令见 [docs/cli.md](docs/cli.md)）。
页面代码只有根目录 `web/` 这一套（#95）：skill 的 `render` 用 `SITE_OUTPUT=local` 构建同一份源码，两种输出的差别都看 `web/src/lib/output.ts` 的 `LOCAL` 和 `web/local.mjs`。改网页时两种输出都要能用。
改了这些会进 zip 的东西（包括 `web/` 的源码），同一个 PR 里把 `skills/ai-daily-digest/SKILL.md` 的 `version` 升一级（只能用数字和点，Agensi 不接受重复或更小的版本）。
合并到 main 后 `skill-release` workflow 自动打 tag `skill-v<version>`、发 GitHub Release 附上 zip，不用手动打 tag。

新的 `skill-v<version>` Release 出来后，用 ego lite（ego-browser skill）把 zip 更新到 Agensi。Agensi 没有 API key，只能登录使用，所以接不进 CI；它的 MCP connector 太重，不用。
1. `gh release download skill-v<version>` 到 `/mnt/c/Users/11690/ego/` 下的新文件夹：ego 的脚本在 Windows 上跑，要用 `C:/Users/11690/ego/...` 路径。
2. 打开 `https://www.agensi.io/dashboard`，进 Creator Studio → Skills，点 AI Daily Digest 的铅笔图标（编辑页）。
3. 展开「Replace Skill ZIP」，点「Click to replace」上传 zip。`Version` 会自动填成 SKILL.md 的版本，核对一下；`Changelog` 写一两句这一版改了什么，listing 文字里不能放外部链接。
4. 点右上角「Resubmit」，会弹出「Final review before submission」，再点「Submit for review」才算提交。只点 Resubmit 就离开页面，什么也不会提交。
5. 回到 Creator Studio → Skills，「Version Updates」里应出现 `v<旧> live → v<新>`、Pending Review。审核期间旧版本照常可用。

