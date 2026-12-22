"""Is the daily run healthy? Two uses, both read from data/ alone, no state of their own:

- `deploy fetch` stops fetching a source that failed PAUSE_AFTER issues in a row (status "paused"
  in candidates.json) and tries it again every RETRY_DAYS, so one that recovers comes back by itself;
- `deploy health` (health.yml, every morning) reports on an issue: candidates, scores, items, sources
  and the API route, with the alerts that were not there the day before.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from daily import digest, issue, routes, trace
from daily.backfill import QUALIFIES

ALERT_AFTER = 3  # failures in a row, of a source or of the API route
PAUSE_AFTER = 7
RETRY_DAYS = 7
LOOKBACK = 30  # days
TREND_DAYS = 7


@dataclass
class Streak:
    """A source's failures up to a day, without a success in between."""

    errors: int = 0  # issues it was tried in and failed; the ones it was paused in do not count
    paused: bool = False  # it has been paused during the streak
    since: str = ""
    last_try: str = ""
    error: str = ""


def streaks(data_dir: Path, until: date) -> dict[str, Streak]:
    """The sources that are failing as of the issue `until` (inclusive)."""
    found: dict[str, Streak] = {}
    open_ids: set[str] | None = None  # sources whose streak may go further back
    for offset in range(LOOKBACK):
        day = until - timedelta(days=offset)
        data = issue.try_read(issue.IssueDir.of(data_dir, day).candidates)
        if data is None:
            continue
        reports = {r["id"]: r for r in data.get("sources") or []}
        if open_ids is None:
            open_ids = set(reports)
        for sid in list(open_ids):
            report = reports.get(sid) or {}
            if report.get("status") not in ("error", "paused"):
                open_ids.discard(sid)
                continue
            streak = found.setdefault(sid, Streak())
            streak.since = day.isoformat()
            if report["status"] == "paused":
                streak.paused = True
                continue
            streak.errors += 1
            streak.last_try = streak.last_try or day.isoformat()
            streak.error = streak.error or str(report.get("error") or "")
        if not open_ids:
            break
    return found


def to_pause(data_dir: Path, issue_date: date) -> dict[str, str]:
    """The sources not to fetch for this issue, with the reason."""
    result = {}
    for sid, s in streaks(data_dir, issue_date - timedelta(days=1)).items():
        if not s.paused and s.errors < PAUSE_AFTER:
            continue
        if s.last_try and issue_date - date.fromisoformat(s.last_try) >= timedelta(days=RETRY_DAYS):
            continue  # due for another try
        result[sid] = f"paused: failing since {s.since} or earlier, last tried {s.last_try}: {s.error}"
    return result


def alerts(data_dir: Path, day: date) -> dict[str, str]:
    """What needs a look on this day: key -> message. The key stays the same while the problem does."""
    found: dict[str, str] = {}
    folder = issue.IssueDir.of(data_dir, day)
    main = issue.try_read(folder.digest)
    if issue.try_read(folder.candidates) is None:
        found[f"candidates:{day}"] = "没有 candidates.json：抓取失败"
    if main is None:
        found[f"digest:{day}"] = "没有日报"
    elif main.get("mode") == "fallback":
        found[f"digest:{day}"] = "主版是降级版：没有编辑通道产出合格的日报"
    elif (count := len(main.get("items") or [])) < digest.FLOOR:
        found[f"items:{day}"] = f"只有 {count} 条，低于保底的 {digest.FLOOR} 条"
    for sid, s in sorted(streaks(data_dir, day).items()):
        if s.paused:
            found[f"source:{sid}:paused"] = (
                f"信源 `{sid}` 连续失败，已自动停抓，每 {RETRY_DAYS} 天重试一次（{s.error}）"
            )
        elif s.errors >= ALERT_AFTER:
            found[f"source:{sid}:failing"] = (
                f"信源 `{sid}` 连续失败 {s.errors} 期，满 {PAUSE_AFTER} 期会自动停抓（{s.error}）"
            )
    for key, (count, error) in _api_failures(data_dir, day).items():
        if count >= ALERT_AFTER:
            found[f"{key}:failing"] = f"API 通道 {routes.label(key)} 连续失败 {count} 期（{error}）"
    return found


def new_alerts(data_dir: Path, day: date) -> list[str]:
    """The alerts of this day that the day before did not have."""
    before = alerts(data_dir, day - timedelta(days=1))
    return [message for key, message in alerts(data_dir, day).items() if key not in before]


def _api_failures(data_dir: Path, until: date) -> dict[str, tuple[int, str]]:
    """Per API route model with a trace on `until`: how many issues in a row it failed, and the last error."""
    result = {}
    for key in routes.keyed_files(data_dir / until.isoformat(), "trace"):
        count, error = 0, ""
        for offset in range(LOOKBACK):
            folder = issue.IssueDir.of(data_dir, until - timedelta(days=offset))
            failure = (trace.load(folder.keyed("trace", key)) or {}).get("failure")
            if not failure:
                break
            count += 1
            error = error or f"{failure.get('step')}: {str(failure.get('error'))[:200]}"
        result[key] = (count, error)
    return result


def _day(data_dir: Path, day: date) -> dict[str, Any]:
    folder = issue.IssueDir.of(data_dir, day)
    data = issue.try_read(folder.candidates)
    main = issue.try_read(folder.digest)
    record = trace.load(folder.route_trace("claude")) or {}
    items = (main or {}).get("items") or []
    return {
        "candidates": len(data.get("candidates") or []) if data else None,
        "leftovers": len(data.get("backfill") or []) if data else 0,
        "sources": (data or {}).get("sources") or [],
        "totals": Counter(sum(s) for s in (record.get("scores") or {}).values()),
        "why": len(record.get("why") or {}),
        "main": routes.label(str(routes.key(main))) if main else None,
        "items": len(items) if main else None,
        "backfill": sum(1 for i in items if i.get("backfill")),
        "dropped": len(((main or {}).get("validation") or {}).get("dropped") or []),
    }


def report(data_dir: Path, day: date) -> str:
    """The health report of one issue, in Markdown."""
    d = _day(data_dir, day)
    known = alerts(data_dir, day)
    lines = [f"## 健康报告 {day}", ""]
    lines += [f"- ⚠️ {message}" for message in known.values()] or ["- ✅ 没有需要处理的问题"]
    totals: Counter[int] = d["totals"]
    good = sum(n for total, n in totals.items() if total >= QUALIFIES)
    lines += [
        "",
        f"- 主版：{_n(d['items'])} 条（{d['main'] or '无'}），"
        f"其中补位 {d['backfill']} 条，校验删掉 {d['dropped']} 条",
        f"- 候选：{_n(d['candidates'])} 条，另有前几天的补位候选 {d['leftovers']} 条",
        f"- 打分：≥{QUALIFIES} 分 {good} 条，写了理由的 {d['why']} / {sum(totals.values())} 条",
    ]
    if totals:
        lines.append(
            "- 分数分布：" + "，".join(f"{t} 分 × {totals[t]}" for t in sorted(totals, reverse=True))
        )
    status = Counter(s.get("status") for s in d["sources"])
    silent = sum(1 for s in d["sources"] if s.get("status") == "ok" and not s.get("count"))
    lines.append(
        f"- 信源：{status['ok']} 个正常（{silent} 个没有新内容），"
        f"{status['error']} 个失败，{status['paused']} 个停抓"
    )
    for s in d["sources"]:
        if s.get("status") in ("error", "paused"):
            lines.append(
                f"  - `{s['id']}`（{'失败' if s['status'] == 'error' else '停抓'}）：{s.get('error')}"
            )
    for key, (count, error) in _api_failures(data_dir, day).items():
        lines.append(
            f"- API 通道 {routes.label(key)}：" + (f"连续失败 {count} 期，{error}" if count else "正常")
        )
    lines += ["", f"| 期号 | 候选 | ≥{QUALIFIES} 分 | 条目 | 补位 |", "|---|---|---|---|---|"]
    for offset in range(TREND_DAYS):
        each = day - timedelta(days=offset)
        e = d if offset == 0 else _day(data_dir, each)
        good = sum(n for total, n in e["totals"].items() if total >= QUALIFIES)
        lines.append(f"| {each} | {_n(e['candidates'])} | {good} | {_n(e['items'])} | {e['backfill']} |")
    return "\n".join(lines) + "\n"


def _n(value: int | None) -> str:
    return "—" if value is None else str(value)
