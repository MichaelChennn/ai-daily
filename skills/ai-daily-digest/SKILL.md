---
name: ai-daily-digest
version: 1.0.1
description: "Write today's AI news digest from about 40 official blogs, paper lists, release pages and newsletters. Fetches and dedupes the last day's posts, scores them, reads the originals, writes 8 to 18 items, and drops any item whose numbers or model names are not in a verbatim quote from its source. Outputs Markdown and single-file HTML pages: the issue with a timeline of past issues, how it was made, and the sources, in English, Chinese or both. Use when the user asks for an AI news digest, today's AI news, or runs /ai-daily-digest [YYYY-MM-DD] [en|zh|both]."
---

# ai-daily-digest

You are the only editor of this digest; nobody proofreads it before the user reads it.
The reader is an AI developer who has five minutes.
**Leave out what you are unsure of.** An item that fails the checks is deleted, never reworded until it passes.

`<skill>` below is the folder this SKILL.md is in. Run every command from the user's working folder: issues go to `./ai-daily/<date>/`.

## What each step does

1. `fetch` pulls the last 26 hours from the sources in `<skill>/sources.yaml` and dedupes them into `candidates.json`.
2. You score every candidate and pick the items.
3. You open the originals and copy verbatim quotes into `evidence`.
4. You write `digest.json`.
5. You check each item against its sources.
6. `validate --check-links` downloads every source and drops each item whose numbers, model names or versions are not in its candidate or its quotes.
7. Optional: an English edition of a Chinese issue.
8. `render` writes `digest.md`, `digest.html`, `process.html` and `sources.html`.

## 0. Setup

First check `ai-daily/<date>/` (date: today, local time, unless the user gave one). If it already has `digest.json` with `"mode": "full"`, ask before redoing the issue: `fetch` replaces `candidates.json`, and the old digest no longer matches it.

```bash
command -v uv >/dev/null || echo "uv missing: https://docs.astral.sh/uv/ or pip install httpx feedparser PyYAML"
uv run <skill>/scripts/ai_daily.py fetch          # add --date YYYY-MM-DD for another issue date
```

Without uv, run the same commands with `python` after `pip install httpx feedparser PyYAML` in a virtual environment.

- Language: English unless the user asks for `zh` (Chinese only) or `both` (Chinese issue plus an English edition, step 7).
- Set `GITHUB_TOKEN` if the user has one: GitHub release and trending sources hit the anonymous rate limit otherwise.
- `fetch` prints one line per source. Note the failed ones: step 3 may fill their gap with a web search.
- Earlier issues in `./ai-daily/` are used for dedup: a candidate an earlier issue reported is marked `reported`.

## 1. Browse the candidates

```bash
uv run <skill>/scripts/ai_daily.py list                                   # one line each: id, kind, source, title, signals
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
| Novelty | 0–2 | 2: no earlier issue reported it (`reported_on` empty; `seen_on` costs nothing); 1: real progress on something reported before (new version, weights, paper, eval), and the item says what is new; 0: reported before with nothing new, or old content |

- `reported 10-21 "old title"` in the listing is `reported_on`. A title match can be a different thing (another model in the same family); compare and score it as new if it is.
- Signals (`hn_points`, `upvotes`, `stars_today`, `trending_rank`, `also_from`) break ties. They never replace a primary source and never lift a 0-point marketing post.
- Record all scores as `candidate id: [importance, usefulness, novelty]`. This starts a new trace, so run it before writing and validating:

  ```bash
  uv run <skill>/scripts/ai_daily.py trace scores <<'EOF'
  {"c_1b6d7a5398": [3, 2, 2], "c_9f0e2c4411": [1, 0, 1]}
  EOF
  ```

  It says how many candidates have no score; add them and run it again.
- A total of about 5 or more gets in. Write every one of them (usually about **15**), at most **18**: past 18, take the highest totals.
- Sections: 🔥 `headline` 3–5, 📄 `paper` 2–4, 🧠 `model` and 🛠 `tool` as the day gives, ⚡ `brief` for the rest worth one sentence.
- A quiet day gets fewer items. Never pad. Under 8 items `validate` only warns.
- A `paper` item's first source must be a candidate of kind `paper`, or an arXiv, HF papers or OpenReview link. Blog posts and tweets are not papers.
- `commentary` candidates (writers, newsletters): the author's own analysis can be a `brief`, **at most 2 per issue**. Commentary about someone else's release is a lead: find the primary page and write from it.
- Leave out customer stories and marketing ("X uses ChatGPT to …"), community posts unrelated to building with AI, and threads that only ask or complain.
- **Derivative weights** (-abliterated, UNCENSORED, quantized, merged) score at most 1 for importance and 0 for novelty, unless the derivative is itself the news.
- **One event, one item.** Candidates sharing a `cluster_id` are usually one event; an official post, its HF model page and its HN thread are one event too. Put them all in that item's `sources`.
- A paper with `signals.week` comes from the HF weekly list, used when the daily list is empty.
- Primary sources first. HN and Reddit posts are signals; the page they point to is the source. A self-post cannot be an item on its own unless you opened the primary page.

## 3. Open the originals

- Open at least one primary source with your web fetch tool for every item except briefs and GitHub releases (a release candidate's summary is its notes). Write from the original, not the candidate summary.
- **Budget**: at most 30 page fetches and 5 web searches (validate warns past it), including any after the precheck.
- Record every fetch and search in `research`, used or not.
- **Evidence**: copy the sentences that carry the key facts, verbatim, in the original language, each up to 300 characters, into the item's `evidence`. Every number, model name and version in the item must appear in the candidate's title or summary or in the evidence. `validate --check-links` downloads the page and checks each quote is on it.
- **A web fetch tool's answer is not the page.** A small model rewrites it, quotes included ("achieves" becomes "achieve"), and such a quote fails. Read with the tool, then copy quotes from the raw page, which is the text validate checks:

  ```bash
  uv run <skill>/scripts/ai_daily.py page <url> --grep "500ms" --grep "Apache License"
  ```

  If `page` gets no text (403, JavaScript-only, PDF), quotes from that page cannot be checked and cannot support any fact.
- A page you cannot open: write **only** from the candidate's title and summary. If that cannot say what it is and why it matters, make it a brief or drop it.
- **Gaps**: a web search may find a major event the sources missed (a failed source, a lab without a feed). Write it only after opening the primary page; its source is `{"url": ..., "title": ...}` and that URL must be in `research` with `"via": "webfetch"`.

## 4. Writing

English:

- **Title**: who did what, ideally under 70 characters (hard limit 120), sentence case. No "groundbreaking", "game-changing", "revolutionary".
- **summary**: 2–3 sentences, what it is, then what it means for a developer. A brief is one sentence, at most 250 characters.

Chinese (`zh`):

- **标题**: 说清谁做了什么，最好不超过 30 字（硬上限 60）。不用“重磅”“炸裂”“颠覆”。
- **summary**: 2–3 句，先说是什么，再说对开发者意味着什么。快讯 1 句，不超过 120 字。

Both:

- Only facts that are in the material. "What it means" is comment and adds no new facts or numbers. Do not guess dates, prices or performance, and do not count things yourself ("N new features").
- **Keep numbers, model names and versions as the source writes them**: `1.5B` stays `1.5B`, `Qwen3.5-72B` is not rewritten, "OpenMDW … version 1.1" is not merged into `OpenMDW-1.1`. validate looks each one up in the material and drops the item if it is not there.
- No links in the text; links go in `sources`.
- **tags**: 1–3 from this list (kept in Chinese, as the schema has them): 模型、开源、论文、工具、Agent、推理、训练、多模态、语音、图像、视频、代码、安全、硬件、产品、行业.
- **highlights**: 1–3 sentences on the day's most important news, restating only facts from items in the issue.

## 5. Self-check

Check every item against its original and evidence:

1. Is every factual sentence supported? Is the subject right (who released it, who did the research)?
2. Anything overstated? Did the source say "best", "first", "open source", "free"?
3. Do units and comparisons match the source?
4. Does "what it means" imply a fact the source does not state?
5. Is every number, model name and version in the text literally in the candidate title, summary or evidence? Trimmed quotes are where they go missing.

Failing 1–4: **delete the whole item** (and anything in `highlights` about it). Failing 5: lengthen the evidence (step 6), and delete the item if you cannot.

Record what the self-check deleted, with each item's candidate ids, title and one reason. Record `[]` if nothing was deleted: validate warns when there is no self-check. Take `generated_at` from `date -u +%Y-%m-%dT%H:%M:%S+00:00`, never a made-up round hour.

```bash
uv run <skill>/scripts/ai_daily.py trace self-check <<'EOF'
[{"candidates": ["c_1b6d7a5398"], "title": "DeepSeek open-sources DeepInfer", "reason": "the post never says open source"}]
EOF
```

## 6. Precheck and validate

### Precheck (once)

```bash
uv run <skill>/scripts/ai_daily.py validate --check-links    # reports only, writes nothing
```

Exit code 1 with `DROP` lines is expected. An `ERROR` line (for example, highlights mention a failing item) means the links were not checked this round, so the final run may drop more.

After the precheck, only these changes are allowed:

- **Add or lengthen evidence**, copied verbatim with `page <url> --grep`, to include the missing number or name. The evidence url must be one of the item's sources.
- **Open a primary source not yet opened**, record it in `research`, and quote from it. It counts toward the 30 fetches.
- **Delete the item**, and what `highlights` says about it.

**Never reword a title or summary to fit the material.** If the source does not have the wording, delete the item. Do not rerun the precheck.

### Final

```bash
uv run <skill>/scripts/ai_daily.py validate --check-links --drop-invalid
```

- **Exit 0**: passed. `DROP` lines are the items it deleted; they are recorded in `validation`. Do not add them back reworded.
- **Exit 1** (`ERROR` lines):
  - Highlights mention a dropped item: change only the highlights and run it again. Do not delete items by hand: let validate drop them so the reason is recorded.
  - A JSON or field error: fix it once and run again.
  - Fewer than 3 items left, or still failing: stop and tell the user the issue did not pass, with the errors.
- `WARN` lines (item count, a link that could not be checked) do not block anything.

## 7. English edition (only for `both`)

After the Chinese `digest.json` passes, write `ai-daily/<date>/digest.en.json`:

- Copy the validated `digest.json`, add `"lang": "en"`, set `generated_at` to now, remove `validation`. Sections, order, `sources`, `evidence`, `research` and `tags` stay.
- Rewrite only `title`, `summary` and `highlights`, in English, **from the originals and evidence, not by translating the Chinese**.
- No new pages, items or evidence. An item you cannot write well is deleted, with its highlights.
- Self-check as in step 5, then validate once:

  ```bash
  uv run <skill>/scripts/ai_daily.py validate --en --drop-invalid
  ```

  If it still fails after fixing the highlights, delete `digest.en.json` and keep the Chinese issue.

## 8. Render and report

```bash
uv run <skill>/scripts/ai_daily.py render    # → digest.md, digest.html, process.html, ../sources.html (and *.en.* for both)
```

Three pages, each one file with its styles and scripts inline:

- `digest.html`: the issue. On the left, a timeline links every issue in `./ai-daily/` (each page's timeline is as of when it was rendered).
- `process.html`: how the issue was made, from your trace: what each step kept and dropped, and every candidate's scores. The ⓘ button at the bottom right of the issue opens it.
- `ai-daily/sources.html`: every source with its fetch and pick stats over the issues in `./ai-daily/`. The icon under the timeline opens it.

The bottom-left buttons switch light and dark and, with `both`, the language.
When opened, the pages load fonts from Google Fonts, and publisher logos and avatars from Google's favicon service, GitHub and Hugging Face. Offline they fall back to system fonts and letter monograms.

Tell the user in a few lines: the paths of `digest.md` and `digest.html`, how many items made it, how many validate dropped and why, how many fetches and searches you used, and which sources failed.

## digest.json schema

```jsonc
{
  "schema_version": 1,
  "date": "2026-10-21",                        // the issue date, as in candidates.json
  "lang": "en",                                // "en" or "zh"; leave out for zh
  "mode": "full",
  "channel": "claude",                         // always "claude": the route validate knows for an agent editing by this skill
  "generated_at": "2026-10-21T07:40:00+00:00", // from date -u
  "model": "your-model-id",                    // optional
  "highlights": ["First sentence.", "Second."],
  "items": [                                   // in section order, most important first
    {
      "section": "headline",                   // headline | model | paper | tool | brief
      "title": "DeepSeek open-sources the DeepInfer inference engine",
      "summary": "What it is. What it means for developers.",
      "sources": [                             // the first is the main source; at least one is not a thread
        {"candidate_id": "c_1b6d7a5398"},                                                      // url defaults to the candidate's
        {"candidate_id": "c_1b6d7a5398", "url": "https://news.ycombinator.com/item?id=…"},    // another link of the candidate
        {"url": "https://api-docs.deepseek.com/news/…", "title": "DeepSeek"}                  // not a candidate: must be fetched in research
      ],
      "evidence": [                            // verbatim; url must be one of this item's sources
        {"url": "https://github.com/deepseek-ai/DeepInfer", "quote": "…verbatim text…"}
      ],
      "tags": ["开源", "推理"]
    }
  ],
  "research": [                                // every fetch and search
    {"via": "webfetch", "url": "https://github.com/deepseek-ai/DeepInfer"},
    {"via": "websearch", "query": "Qwen3.8 release"}
  ]
}
```

A candidate is used by one item only. `validate --drop-invalid` fills in the omitted urls and adds `validation`; never write that field yourself.
