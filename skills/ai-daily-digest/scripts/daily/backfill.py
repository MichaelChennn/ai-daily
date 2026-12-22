"""补位: what an issue with too few items is filled up with, so that a thin day (Mondays cover a
Sunday) still has digest.FLOOR items.

`deploy fetch` puts the leftovers of earlier issues in candidates.json as `backfill`: candidates the
Claude route scored at least QUALIFIES in the last days, and that no main issue has published or
reported since. They are not candidates of this issue: they are listed apart (`deploy list
--backfill`), and an item written from one carries the date it was a candidate (digest.validate
fills it in). The rules for using them are in the daily-editor skill, section 2.
"""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
from typing import Any

from daily import issue, trace
from daily.dedup import History, same_story, url_key
from daily.digest import candidate_urls

QUALIFIES = 5  # SKILL.md section 2: a total of about 5 gets in
DAYS = 7  # how far back; not further than dedup.load_history looks for published links
LIMIT = 20


def leftovers(
    data_dir: Path, issue_date: date, candidates: list[dict[str, Any]], history: History, days: int = DAYS
) -> list[dict[str, Any]]:
    """The candidates of earlier issues worth an item now, best first. Each is as it was in its own
    candidates.json, plus backfill {date, score, why}."""
    known = {c["id"] for c in candidates}
    found: list[dict[str, Any]] = []
    for offset in range(1, days + 1):
        folder = issue.IssueDir.of(data_dir, issue_date - timedelta(days=offset))
        data = issue.try_read(folder.candidates)
        record = trace.load(folder.route_trace("claude"))
        if data is None or record is None:
            continue
        scores, why = record.get("scores") or {}, record.get("why") or {}
        for c in data.get("candidates") or []:
            score = scores.get(c["id"])
            if not score or sum(score) < QUALIFIES or c["id"] in known or _reported(c, history):
                continue
            known.add(c["id"])
            found.append({**c, "backfill": {"date": folder.date, "score": score, "why": why.get(c["id"])}})
    found.sort(key=lambda c: -sum(c["backfill"]["score"]))  # stable: the newest first among equals
    return found[:LIMIT]


def _reported(c: dict[str, Any], history: History) -> bool:
    keys = {url_key(url) for url in candidate_urls(c)}
    return bool(keys & history.published.keys()) or any(
        r.keys & keys or same_story(c["title"], r.title) for r in history.reported
    )


def listing(data: dict[str, Any], summary_chars: int = 160) -> str:
    """`deploy list --backfill`: one line per leftover, its summary below."""
    found = data.get("backfill") or []
    lines = [f"issue {data['date']}: {len(found)} leftovers of earlier issues"]
    for c in found:
        b = c["backfill"]
        lines.append(
            f"{c['id']} {c['kind']:<10} T{c['tier']} [{c['source']}] {c['title']}"
            f"  | {b['date']} score {sum(b['score'])} {b['score']}" + (f" {b['why']}" if b["why"] else "")
        )
        summary = " ".join((c.get("summary") or "").split())
        if summary_chars and summary:
            lines.append(f"    {summary[:summary_chars]}{'…' if len(summary) > summary_chars else ''}")
    return "\n".join(lines)
