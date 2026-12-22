---
name: daily-editor
description: 担任 AI 晨报的编辑：按 skills/ai-daily-digest/SKILL.md 的编辑步骤，读取 data/YYYY-MM-DD/candidates.json，写中文日报 digest.json 和英文版 digest.en.json，通过 uv run python -m deploy validate 后渲染并提交。每天的定时任务调用它；也可以手动运行 /daily-editor [YYYY-MM-DD]。
metadata:
  internal: true  # repo-only: hidden from npx skills (#79)
---

# daily-editor：AI 晨报编辑

编辑规则只有一份，在 `skills/ai-daily-digest/SKILL.md`（#88），API 通道读的也是它。
先把那份 SKILL.md 读完，再按它的第 1–7 步编辑这一期。这里只写在本 repo 里运行时不同的地方，两边冲突时以这里为准。

## 和 skill 不同的地方

- **命令**：skill 里的 `uv run <skill>/scripts/ai_daily.py <命令> …` 一律换成 `uv run python -m deploy <命令> --date <期号> …`，其余参数相同（`page` 不带 `--date`）。
  例如 `uv run python -m deploy list --date <期号> --backfill`、`uv run python -m deploy validate --date <期号> --check-links --drop-invalid`。
- **不跑 skill 的第 0 步和 `fetch`**：候选由 05:07 的 Actions 抓好，在 `data/<期号>/candidates.json`。按下面的「准备」做。
- **数据目录**是 `data/<期号>/`，不是 `./ai-daily/`。看单个候选时把 skill 里的路径换成 `data/<期号>/candidates.json`。
- **语言总是 `both`**：先写中文主版 `digest.json`（不写 `lang`），中文标题和 summary 按第 4 步的 Chinese (zh) 写法；通过正式校验后按第 7 步写英文版 `digest.en.json`。打分理由用中文写。
- **整期不合格时**（正式校验剩下的条目少于 3 条，或者修过之后仍然失败）：不要停下来问，运行 `uv run python -m deploy degrade --date <期号> --force` 发布降级版，不写英文版，照常渲染、提交。
- **渲染与提交**按下面的步骤，代替 skill 的第 8 步。

## 准备

```bash
command -v uv >/dev/null || python -m pip install -q uv   # 云端默认环境已预装 uv，这一行只是兜底
uv --version                                             # 版本打到日志里，出问题时好查
uv sync -q
uv run python -c "from daily.window import local_today; print(local_today())"   # 没有给日期时，期号 = 柏林时间今天
```

- `data/<期号>/candidates.json` 不存在：先 `git pull origin main` 再看一次（05:07 的抓取可能被 Actions 推迟）。
  还是没有就停止并报告，06:30 的兜底会处理（并发出告警）。
- `data/<期号>/digest.json` 已经存在且 `mode` 是 `full`：不要覆盖，除非被明确要求重做。
  例外是 `channel` 不是 `claude`（比如 `api`：API 通道的结果先顶上了主版）：照常编辑，你的版本会替换它。
  `mode` 是 `fallback`（06:30 的兜底已经发布了降级版）：照常编辑，正式版会替换它。
- `digest.en.json`（英文版）跟着主版走：你重做或替换了主版，就照常写英文版，覆盖原来的文件。
- `digest.api.*.json` 是 API 通道各模型的版本（网站上的 Beta 版），`trace.api.*.json` 是它们的生成记录，都不要读也不要改。
- `trace.claude.json` 是你这一次运行的生成记录：打分、自检删掉的条目和每一轮 validate 的结果，网站的「生成过程」页依据它显示（包括每个候选的打分理由）。打分和自检由你记（第 2、5 步），validate 会自动追加，不要手改这个文件。

## 渲染与提交

```bash
uv run python -m deploy render --date <期号>      # → data/<期号>/digest.md
git add data/<期号>/digest.json data/<期号>/digest.md data/<期号>/trace.claude.json data/<期号>/digest.en.json   # 没有英文版就去掉最后一个
git commit -m "digest: <期号>"
git push -u origin HEAD                  # 推到当前分支，不要开 PR
```

- **定时任务（cloud session）**：只能推到本会话指定的 `claude/` 分支，照常推送即可。推送会触发
  `.github/workflows/ingest.yml`：它用 main 上的 candidates.json 重新校验 digest.json，按上面「准备」里的规则
  并入 main（降级版会被正式版替换，正式版不会被降级版覆盖），再重建网站。分支上的其他改动不会进入 main。
- **本地在 main 上运行**：推到 main 会直接触发 `.github/workflows/pages.yml` 重建网站。
- push 被拒绝（远端有新提交）：`git pull --rebase` 之后再推一次。

最后用几行话报告：入选几条、其中补位几条（不足 10 条时说明原因）、被 validate 删掉几条（原因）、英文版写了几条（或者为什么没写）、用了几次 WebFetch / WebSearch、有没有失败的信源。
