---
name: ai-daily-digest
version: 1.1.0
description: "Write today's AI news digest from about 40 official blogs, paper lists, release pages and newsletters. Fetches and dedupes the last day's posts, scores them, reads the originals, writes 10 to 18 items, and drops any item whose numbers or model names are not in a verbatim quote from its source. Outputs Markdown and a local website that opens from disk: the issues with a timeline, an archive, how each issue was made, and the sources, in English, Chinese or both. The website needs Node.js; uv downloads a copy if there is none. Use when the user asks for an AI news digest, today's AI news, or runs /ai-daily-digest [YYYY-MM-DD] [en|zh|both]."
---

# ai-daily-digest

You are the only editor of this digest; nobody proofreads it before the user reads it.
The reader is an AI developer who has five minutes.
**Leave out what you are unsure of.** Being short of items is no reason to check less: a thin day is filled up by the floor in step 2, never by loosening the checks. An item that fails the checks is deleted, never reworded until it passes.

`<skill>` below is the folder this SKILL.md is in. Run every command from the user's working folder: issues go to `./ai-daily/<date>/`. **Use the same folder every day**: the dedup, the leftovers and the website only know the issues in it. If `./ai-daily/` is missing and the user has run this before, ask which folder they used.

## What each step does

1. `fetch` pulls the last 26 hours from the sources in `<skill>/sources.yaml` and dedupes them into `candidates.json`.
2. You score every candidate and pick the items.
3. You open the originals and copy verbatim quotes into `evidence`.
4. You write `digest.json`.
5. You check each item against its sources.
6. `validate --check-links` downloads every source and drops each item whose numbers, model names or versions are not in its candidate or its quotes.
7. Optional: an English edition of a Chinese issue.
8. `render` writes `digest.md` and rebuilds the local website in `./ai-daily/`.

## 0. Setup

First check `ai-daily/<date>/` (date: today, local time, unless the user gave one). If it already has `digest.json` with `"mode": "full"`, ask before redoing the issue: `fetch` replaces `candidates.json`, and the old digest no longer matches it.

```bash
command -v uv >/dev/null || echo "uv missing: https://docs.astral.sh/uv/ or pip install httpx feedparser PyYAML"
uv run <skill>/scripts/ai_daily.py fetch          # add --date YYYY-MM-DD for another issue date
```

Without uv, run the same commands with `python` after `pip install httpx feedparser PyYAML` in a virtual environment.

- Language: English unless the user asks for `zh` (Chinese only) or `both` (Chinese issue plus an English edition, step 7).
- Set `GITHUB_TOKEN` if the user has one: GitHub release and trending sources hit the anonymous rate limit otherwise.
- `fetch` prints one line per source. Note the failed ones: what they cover may be missing today, and step 3 may fill the gap with a web search.
- Earlier issues in `./ai-daily/` are used for dedup: a candidate an earlier issue reported is marked `reported`. Their scores also give the leftovers the floor in step 2 fills up with.

## 1. Browse the candidates

```bash
uv run <skill>/scripts/ai_daily.py list                                   # one line each: id, kind, source, title, signals; the summary's start below
uv run <skill>/scripts/ai_daily.py list --kind blog --summary-chars 1500  # full summaries of one kind
```

Do not read `candidates.json` whole: it is large. For one candidate's fields:
`python -c "import json; print(json.dumps([c for c in json.load(open('ai-daily/<date>/candidates.json'))['candidates'] if c['id']=='c_xxx'], ensure_ascii=False, indent=1))"`.

## 2. Score and select

Score **every** candidate, including the ones you will not use:

| Axis | Points | Meaning |
|---|---|---|
| Importance | 0–3 | 3: a major model or product launch, a shift in the industry; 2: an important release of a mainstream tool, an influential paper or open-source project; 1: an ordinary update; 0: marketing, customer stories, events, hiring |
| Usefulness | 0–3 | 3: a developer can use it today, or it changes what they would pick; 2: worth trying or bookmarking; 1: good to know; 0: nothing to do with building |
| Novelty | 0–2 | 2: no earlier issue reported it (`reported_on` empty; `seen_on` costs nothing); 1: real progress on something reported before (new version, weights, paper, eval), and the item says what is new; 0: reported before with nothing new, or old content, or a minor fix |

- `reported 10-21 "old title"` in the listing is `reported_on`: issues of the last 30 days with the same link or a similar title. A title match can be a different thing (another model in the same family, a thread that only mentions the model); compare with the old title, and score it as new if it is not the same story. `seen_on` only says it was a candidate on those days, not that it was reported.
- Signals (`hn_points`, `upvotes`, `stars_today`, `trending_rank`, `also_from`) break ties. They never replace a primary source and never lift a 0-point marketing post.
- Record every candidate's scores and a reason as `candidate id: [importance, usefulness, novelty, "reason"]`. **Every candidate gets a reason**, used or not: one sentence in the issue's language, at most about 80 characters (40 in Chinese), saying where the score is high or low ("a routine patch release, bug fixes only", "reported 12-04, nothing new"), never the title restated. It is kept in the trace with the scores, and the user checks your judgment by it. This starts a new trace, so run it before writing and validating:

  ```bash
  uv run <skill>/scripts/ai_daily.py trace scores <<'EOF'
  {"c_1b6d7a5398": [3, 2, 2, "a new open-source inference engine, deployable today"], "c_9f0e2c4411": [1, 0, 1, "an internal security event, nothing to build with"]}
  EOF
  ```

  It says how many candidates have no score and how many no reason; add them and run it again (it starts the trace over).
- A total of about 5 or more gets in. Write every one of them (usually about **15**): stopping at a set number misses news. At most **18**: past 18, take the highest totals.
- Sections: 🔥 `headline` 3–5, 📄 `paper` 2–4, 🧠 `model` and 🛠 `tool` as the day gives, ⚡ `brief` for the rest worth one sentence, no limit.
- Under 8 items `validate` warns that a source may have been missed. Item counts and sections off target are only warnings.
- **Floor of 10 items**: when the candidates with 5 or more, merged into items, make fewer than 10 (common on Sundays and Mondays), fill up to 10 in this order, and stop at 10:
  1. Leftovers of earlier issues: `list --backfill` lists the candidates of the last 7 days that scored 5 or more and no issue has published since, with their scores, best first.
     They need no new score, but check each is still worth reading: skip one that is the same story as an item in this or an earlier issue, or out of date (replaced by a newer version, an event that is over).
     Use its `candidate_id` as usual; validate fills in the date it was a candidate, and the page marks it as backfill with that date.
  2. Today's candidates with 4 points: write `"backfill": "low_score"` in the item, and the page marks it as backfill.
  - Nothing with 3 points or less. Still short: publish fewer and say why in the report. Items validate or the self-check deleted cannot fill up.
  - Backfill items meet every rule the others do: open the original, quote evidence, self-check, validate. They never go in 🔥 `headline` or in `highlights`.
  - Put each in the section its content belongs to (🧠 `model`, 📄 `paper`, 🛠 `tool` or ⚡ `brief`), not all in briefs. At equal scores, fill the thinner section first (papers first when there are fewer than 2).
  - Under 10 after validate drops items: do not fill up again.
- A `paper` item's first source must be a candidate of kind `paper`, or an arXiv, HF papers or OpenReview link, or the whole item is dropped. Blog posts and tweets are not papers.
- `commentary` candidates (writers, newsletters): the author's own analysis can be a `brief`, **at most 2 per issue**. Commentary about someone else's release is a lead: find the primary page and write from it.
- Leave out customer stories and marketing ("X uses ChatGPT to …"), community posts unrelated to building with AI, and threads that only ask or complain.
- **Derivative weights** someone else made (-abliterated, -obliterated, UNCENSORED, quantized, merged) score at most 1 for importance and 0 for novelty, so they do not get in, unless the derivative is itself the news. Threads about such weights are scored the same way.
- **One event, one item.** Candidates sharing a `cluster_id` are usually one event (several weight repos of one model, two neighbouring releases). Candidates of different kinds can be one event too (an official post, its HF model page and its HN thread). Put them all in that item's `sources`.
- A paper with `signals.week` (such as `week=2026-W44`) comes from the HF weekly list, used when the day has no list (weekends, holidays): its title and summary may present it as one of the week's top papers. Score novelty by `reported_on` as usual; `seen_on` costs nothing.
- Primary sources first. HN and Reddit posts are signals; the page they point to (an official post, GitHub, a paper) is the source. A self-post (a Reddit text post, Ask HN) cannot be an item on its own unless you found and opened the primary page.

## 3. Open the originals

- Open at least one primary source with your web fetch tool for every item except briefs and GitHub releases, and write from the original, not the candidate summary. A brief whose summary is enough needs no fetch.
- **Budget**: at most 30 page fetches and 5 web searches (validate warns past it), including any after the precheck in step 6.
- Record every fetch and search in `research` (see the schema), used or not.
- **Evidence**: copy the sentences that carry the key facts, verbatim, in the original language, each up to 300 characters, into the item's `evidence`. Every number, model name and version in the item must appear in the candidate's title or summary or in the evidence. Copy, never paraphrase, translate or splice: `validate --check-links` downloads the page and checks each quote is on it.
- **A web fetch tool's answer is not the page.** A small model rewrites it, quotes included ("achieves" becomes "achieve"), and such a quote is not found, which drops the item. Read with the tool, then copy quotes from the raw page with this command, which reads the same page text validate checks:

  ```bash
  uv run <skill>/scripts/ai_daily.py page <url> --grep "500ms" --grep "Apache License"    # the page text around each keyword
  ```

  If `page` gets no text (403, JavaScript-only, PDF), quotes from that page cannot be checked: they support no number or name, and `validate --check-links` does not count the page as material.
- A GitHub release candidate's summary is its release notes: write from it without opening the page.
- A page you cannot open (403, JavaScript-only): write **only** from the candidate's title and summary. What a web fetch tool said about the page cannot be used either: nobody checked it. Write no fact that is not in the title or summary; if they cannot say what it is and why it matters, make it a brief or drop it.
- **Gaps**: a web search may find a major event the sources missed (a lab without a feed, a failed source). Write it only after finding the primary page and opening it with the web fetch tool; its source is `{"url": ..., "title": ...}` and that URL must be in `research` with `"via": "webfetch"`.

## 4. Writing

English:

- **Title**: who did what, ideally under 70 characters (hard limit 120), sentence case. No "groundbreaking", "game-changing", "revolutionary".
- **summary**: 2–3 sentences, what it is, then what it means for a developer (why it matters, what it is good for). A brief is one sentence, at most 250 characters.

Chinese (`zh`):

- **标题**：中文，说清“谁做了什么”，最好不超过 30 字（硬上限 60）。不用“重磅”“炸裂”“颠覆”“王炸”之类的词。
- **summary**：2–3 句，先说是什么（事实），再说对开发者意味着什么（为什么重要 / 能拿来做什么）。快讯 1 句，不超过 120 字。

Both:

- Only facts that are in the material. "What it means" is comment and adds no new facts or numbers. Do not guess dates, prices or performance, and do not count things yourself ("N new features").
- **Keep numbers, model names and versions as the source writes them**: `1.5B` stays `1.5B` (not “15 亿”), `128K` stays `128K` (not “12.8 万”), `Qwen3.5-72B` is not rewritten, "OpenMDW … version 1.1" is not merged into `OpenMDW-1.1`. validate looks each one up in the material and drops the item if it is not there.
- No links in the text; links go in `sources`.
- **tags**: 1–3 from this list (kept in Chinese, as the schema has them): 模型、开源、论文、工具、Agent、推理、训练、多模态、语音、图像、视频、代码、安全、硬件、产品、行业.
- **highlights**: 1–3 sentences on the day's most important news, restating only facts from items in the issue. validate checks their numbers and model names.

## 5. Self-check

Check every item against its original and evidence:

1. Is every factual sentence supported? Is the subject right (who released it, who did the research)?
2. Anything overstated? Did the source say "best", "first", "open source", "free"?
3. Do units and comparisons match the source?
4. Does "what it means" imply a fact the source does not state?
5. Is every number, model name and version in the text literally in the candidate title, summary or evidence? Trimmed quotes are where they go missing (a quote that starts after "Terminal-Bench" leaves out its `4.0`).

Failing 1–4: **delete the whole item** (and anything in `highlights` about it), never reword it into something nearly right. Failing 5: lengthen the evidence (step 6), and delete the item if you cannot.

**This step is not optional.** When it is done, make sure of two things:

- [ ] The self-check is recorded. validate never sees the items it deleted, so you record them, each with its candidate ids, title and one reason. Record `[]` if nothing was deleted, so the process page can tell "checked, nothing deleted" from "not checked"; validate warns when there is no record.
- [ ] `generated_at` is the real time, from `date -u +%Y-%m-%dT%H:%M:%S+00:00`, never a made-up round hour.

```bash
uv run <skill>/scripts/ai_daily.py trace self-check <<'EOF'
[{"candidates": ["c_1b6d7a5398"], "title": "DeepSeek open-sources DeepInfer", "reason": "the post never says open source"}]
EOF
```

## 6. Precheck and validate

The order: write → self-check → precheck → add evidence → final validate.

### Precheck (once)

```bash
uv run <skill>/scripts/ai_daily.py validate --check-links    # without --drop-invalid: reports only, writes nothing
```

Exit code 1 with `DROP` lines is expected: go through them one by one. An `ERROR` line (for example, highlights mention a failing item) means the links and quotes were not checked this round, so the final run may drop more.

After the precheck, only these three changes are allowed:

- **Add or lengthen evidence**, copied verbatim with `page <url> --grep "<keyword>"`, to include the missing number, model name or version. The evidence url must be one of the item's sources.
- **Open a primary source not yet opened** with the web fetch tool, record it in `research` (`"via": "webfetch"`), and quote from it. It counts toward the 30 fetches.
- **Delete the item**, and what `highlights` says about it.

**Never reword a title or summary to fit the material.** If the source does not have the wording (the text says `OpenMDW-1.1`, the source "version 1.1"), delete the item. Do not rerun the precheck: go on to the final run.

### Final

```bash
uv run <skill>/scripts/ai_daily.py validate --check-links --drop-invalid
```

- **Exit 0**: passed. `DROP` lines are the items it deleted, with the reasons; they are recorded in `validation`. Do not add them back reworded.
- **Exit 1**: the whole issue failed (`ERROR` lines).
  - Highlights mention a dropped item: change only the highlights and run it again. **Do not delete items by hand**: this run wrote nothing, and letting the next run drop them records the reasons in `validation.dropped`.
  - A JSON or field error: fix it once and run again.
  - Fewer than 3 items left, or still failing after the fix: stop and tell the user the issue did not pass, with the errors.
- `WARN` lines (item count off target, a link that could not be checked) do not block anything; read them and go on.

## 7. English edition (only for `both`)

After the Chinese `digest.json` passes the final validate, write `ai-daily/<date>/digest.en.json`. If the Chinese issue did not pass, there is no English edition.

- **Start from the validated `digest.json`**: copy it, add `"lang": "en"`, set `generated_at` to now, remove `validation`. Sections, order, `sources`, `evidence`, `research` and `tags` (still the Chinese list) stay as they are.
- **Rewrite only `title`, `summary` and `highlights`**, in English, from the originals and the evidence, **never by translating the Chinese**. The two editions report the same originals; a paraphrase or conversion in the Chinese does not carry over.
- No new pages, items or evidence. An item you cannot write well is deleted, with what the highlights say about it.
- The English writing rules of step 4 apply; numbers, model names and versions are checked the same way.
- Self-check as in step 5, then validate once (the quotes were checked with the Chinese issue):

  ```bash
  uv run <skill>/scripts/ai_daily.py validate --en --drop-invalid
  ```

  - **Exit 0**: passed; the `DROP` lines' items are deleted, do not add them back reworded.
  - **Exit 1**: if highlights mention a dropped item, change only the highlights and run it again. Otherwise, or if it still fails: delete `digest.en.json` and keep the Chinese issue.

## 8. Render and report

```bash
uv run <skill>/scripts/ai_daily.py render    # → digest.md (and digest.en.md for both), then the website in ./ai-daily/
```

The website is every issue in `./ai-daily/`, rebuilt each time. Its pages open from disk with a double click, no server needed:

- `ai-daily/index.html`: the newest issue. Each issue is also at `ai-daily/<date>/index.html`, with a timeline of all issues on the left.
- `ai-daily/<date>/process/index.html`: how the issue was made, from your trace: what each step kept and dropped, and every candidate's scores and reason. The ⓘ button at the bottom right of the issue opens it.
- `ai-daily/archive/index.html` and `ai-daily/sources/index.html`: the past issues by month, and every source with its fetch and pick stats. The icons under the timeline open them.

English pages are under `ai-daily/en/` with the same names. An issue has pages only in the languages it was written in; `ai-daily/index.html` always opens the newest one. `render` prints the paths of this issue's pages.

Building the website takes Node.js 22.23.4 or newer. `render` uses the system's; without one, uv downloads a copy (about 60 MB) into its cache. The first time, it also installs the site's npm packages in the user's cache folder (about 320 MB on disk), which needs the network and may take a minute.

- **Exit 0 with "No Node.js"**: only `digest.md` was written. Tell the user how to get the pages; after installing Node.js or uv, only `render` needs running again.
- **Exit 1**: the issue does not pass validate, or the build failed. Tell the user the message; `digest.md` is written either way.

The bottom-left buttons switch light and dark and, where the page exists in both, the language.
Fonts are included. When opened, the pages load publisher logos and avatars from Google's favicon service, GitHub and Hugging Face; offline they fall back to letter monograms.

Tell the user in a few lines: the paths of `digest.md` and the issue's page, how many items made it and how many of them are backfill (and why, if under 10), how many validate dropped and why, how many English items there are (or why there is no English edition), how many fetches and searches you used, and which sources failed.

## digest.json schema

```jsonc
{
  "schema_version": 1,
  "date": "2026-10-21",                        // the issue date, as in candidates.json
  "lang": "en",                                // "en" or "zh"; leave out for zh
  "mode": "full",                              // full: an edited issue
  "channel": "claude",                         // always "claude": the route validate knows for an agent editing by this skill; validate fails without it
  "generated_at": "2026-10-21T07:40:00+00:00", // from date -u
  "model": "your-model-id",                    // optional: your own model ID, shown as the issue's editor; leave out if unsure
  "highlights": ["First sentence.", "Second."], // 1-3 sentences, no links
  "items": [                                   // in section order, most important first within a section
    {
      "section": "headline",                   // headline | model | paper | tool | brief
      "title": "DeepSeek open-sources the DeepInfer inference engine",
      "summary": "What it is. What it means for developers.",
      "sources": [                             // the first is the main source; at least one is not a thread
        {"candidate_id": "c_1b6d7a5398"},                                                      // url defaults to the candidate's
        {"candidate_id": "c_1b6d7a5398", "url": "https://news.ycombinator.com/item?id=…"},    // another link of the candidate (a thread, also_from)
        {"url": "https://api-docs.deepseek.com/news/…", "title": "DeepSeek"}                  // not a candidate: must be fetched in research
      ],
      "evidence": [                            // verbatim; url must be one of this item's sources
        {"url": "https://github.com/deepseek-ai/DeepInfer", "quote": "…verbatim text…"}
      ],
      "tags": ["开源", "推理"],
      "backfill": "low_score"                  // only for a 4-point candidate of today filling up; validate dates the leftovers of earlier issues
    }
  ],
  "research": [                                // every fetch and search
    {"via": "webfetch", "url": "https://github.com/deepseek-ai/DeepInfer"},
    {"via": "websearch", "query": "Qwen3.8 release"}
  ]
}
```

`digest.en.json` has the same schema with `"lang": "en"`; its title and summary limits are the English ones of step 4.

A candidate is used by one item only. `validate --drop-invalid` fills in the omitted urls and adds `validation`; never write that field yourself.
