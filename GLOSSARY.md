# AI 晨报

每天把一手来源里的 AI 动态编辑成一期中文日报（并行一份英文版）。这里只收这个项目自己的说法。

## 内容

**期**：
以柏林时间日期为期号的一份日报，覆盖 D-1 04:00 到 D 06:00 的内容。
代码和英文里叫 issue（`Issue`、`web/data/issues/`），和 GitHub issue 无关。
_Avoid_: 天、篇

**信源**：
`sources.yaml` 里登记的一个抓取入口（一个博客、一个 Release 列表、一个榜单）。
_Avoid_: 数据源、源站

**停抓**：
信源连续失败满 7 期后程序自动不再抓它，每 7 天重试一次。和 `sources.yaml` 里手动写的 `enabled: false`（停用）不同。
_Avoid_: 用「停用」指自动停抓

**候选**：
抓取并去重后、等待编辑挑选的一条内容。
_Avoid_: 原始条目、新闻

**过滤**：
抓取器按内容跳过条目（与 AI 无关、热度低于阈值、衍生权重），发生在去重之前。跳过的条目记录在 `candidates.json` 的 `filtered` 里。
_Avoid_: 去重（去重是合并或丢弃重复的候选）、筛选（筛选是编辑挑选候选）

**条目**：
日报里的一条，由一个或多个候选合并而成，带来源和逐字摘录的 evidence。
_Avoid_: 新闻、卡片（卡片只指页面上的样式）

**补位**：
一期不足保底条数（10 条）时补进来的条目：先用前几天的高分候选，再用当天 4 分的候选。页面上标「补充」。
_Avoid_: 凑数、填充

## 编辑

**编辑通道**：
产出一期日报的一种方式。现在有两条：**Claude 通道**（Claude Code 会话运行 daily-editor skill）和 **API 通道**（Actions 里调用云端模型 API）。日报的 `channel` 写明它来自哪条通道；各通道的优先级等属性集中在 `skills/ai-daily-digest/scripts/daily/routes.py` 的通道表里（降级版也占一行）。
_Avoid_: 编辑器、后端、路线

**主版**：
网站和 RSS 默认展示的那一份中文日报。按 Claude 通道 > API 通道 > 降级版的优先级选出。
由编辑通道写成的主版，在页面上叫「正式版」，和降级版相对；降级版当主版时不叫正式版。
_Avoid_: 默认版；用「正式版」指降级版

**Beta 版**：
API 通道产出、在主版之外单独展示的那一份日报（`/<期号>/beta/`）。API 通道的日报被选为主版时，它就是主版，不再另算 Beta 版。
_Avoid_: 实验版、API 版

**降级版**：
没有任何编辑通道及时产出合格日报时，只有标题和链接的那一份。
_Avoid_: 兜底版、fallback 版

**英文版**：
沿用主版的条目、来源和 evidence，直接依据英文原文写成的英文日报。不是中文日报的翻译。
_Avoid_: 翻译版

**生成记录**：
一个编辑通道产出一期日报的逐步记录：打分、挑选、自检和每一轮 validate 删掉了什么、在哪一步失败、adopt 是否采用。每个通道一份 `trace.<通道>.json`，网站上的「生成过程」页依据它显示。
_Avoid_: 日志、log

## 命名（#79）

**AI 晨报 / AI Daily**：
产品：每天自动发布的日报网站，repo 是 `ai-daily`。用在 repo、网站和 README 标题。
_Avoid_: 用 `ai-daily-digest` 指网站

**ai-daily-digest**：
对外发布的 skill：让用户在自己的文件夹里生成一份日报。在 `skills/ai-daily-digest/`；`/ai-daily-digest`、Agensi、`npx skills add`、video-kit 里的视频文件夹都用这个名字。要发 npm 包也用它（npm 上 `ai-daily` 已被占用）。
_Avoid_: AI 晨报 skill、daily-digest

**daily / deploy**（#88）：
两个 Python 包。`daily` 在 skill 里（`skills/ai-daily-digest/scripts/daily/`），是抓取、去重、校验、渲染的唯一一份代码；`deploy` 在 repo 根目录，是 repo 每天运行用的命令行（`python -m deploy`）、API 通道、ingest 和降级版，不进 skill。`deploy` import `daily`，反过来不行。
_Avoid_: 用「流水线」只指 `deploy`

对外发布的 skill 一律叫 `ai-daily-<做什么>`，例如 Pro 版的 `ai-daily-digest-pro`（#78）。
只在本 repo 内部用的 skill 不加前缀（如 `daily-editor`），并在 frontmatter 里写 `metadata.internal: true`，不让 `npx skills` 列出。
