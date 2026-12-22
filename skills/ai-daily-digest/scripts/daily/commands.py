"""The commands the skill's scripts/ai_daily.py and the repo's `python -m deploy` share (#88): one
fetch, list, page, trace and validate, so the repo's daily run builds and checks an issue the way
the skill does. Each prints what the editor reads and returns the command's exit code.
"""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

from daily import backfill, dedup, digest, health, issue, pipeline, routes, trace
from daily.config import SourceConfig
from daily.issue import IssueDir
from daily.window import Window


def fetch(
    sources: list[SourceConfig],
    data_dir: Path,
    window: Window,
    only: list[str] | None = None,
    history_days: int = 7,
    reported_days: int = dedup.REPORTED_DAYS,
) -> int:
    """Fetch, dedupe against earlier issues → <data_dir>/<date>/candidates.json, with the leftovers
    of earlier issues to fill up with (backfill). A source that keeps failing is paused
    (health.to_pause), unless it is asked for by name in `only`."""
    if only:
        unknown = set(only) - {s.id for s in sources}
        if unknown:
            print(f"unknown source id(s): {', '.join(sorted(unknown))}", file=sys.stderr)
            return 2
        for source in sources:
            source.enabled = source.id in only

    paused = {} if only else health.to_pause(data_dir, window.issue_date)
    raw, reports = asyncio.run(pipeline.fetch_all(sources, window, paused=paused))
    history = dedup.load_history(data_dir, window.issue_date, history_days, reported_days)
    data = pipeline.build_candidates(raw, sources, window, reports, history)
    data["backfill"] = backfill.leftovers(data_dir, window.issue_date, data["candidates"], history)
    path = pipeline.write_candidates(data, data_dir)

    _print_report(data, path)
    # Single-source failures are recorded in candidates.json and do not fail the run.
    if not data["candidates"]:
        print("no candidates at all: check the network; a failed run", file=sys.stderr)
        return 1
    return 0


def _print_report(data: dict, path: Path) -> None:
    window = data["window"]
    print(f"issue {data['date']}  window {window['start']} .. {window['end']}", file=sys.stderr)
    for report in data["sources"]:
        if report["status"] == "disabled":
            continue
        detail = (
            f"{report['count']:>4} items"
            if report["status"] == "ok"
            else f"{report['status'].upper()} {report['error']}"
        )
        print(f"  {report['id']:<24} {detail}  ({report['seconds']:.1f}s)", file=sys.stderr)
    stats = data["stats"]
    print(
        f"{stats['filtered']} filtered by the fetchers; raw {stats['raw']} "
        f"-> url-merged {stats['after_url_merge']} -> candidates {stats['candidates']} "
        f"({stats['dropped_already_published']} already published, {stats['seen_before']} seen before, "
        f"{stats['reported_before']} reported before, "
        f"{stats['clusters']} clusters); {len(data['backfill'])} leftovers to fill up with",
        file=sys.stderr,
    )
    print(path)


def listing(folder: IssueDir, kinds: list[str] | None, summary_chars: int, leftovers: bool) -> int:
    """One line per candidate, or with `leftovers` per leftover of earlier issues (backfill)."""
    data = folder.read_candidates()
    if leftovers:
        print(backfill.listing(data, summary_chars))
    else:
        print(pipeline.candidate_listing(data, kinds, summary_chars))
    return 0


def page(url: str, grep: list[str], context: int) -> int:
    """The page text around keywords, from the same fetch and text extraction as `validate
    --check-links`, so a quote copied from it verifies."""

    async def get() -> digest.Page:
        async with pipeline.make_client() as client:
            return (await digest.check_links([url], client))[url]

    found = asyncio.run(get())
    if found.text is None:
        print(f"no page text ({found.error or found.status})", file=sys.stderr)
        return 1
    print(digest.grep_page(found.text, grep, context))
    return 0


def record(folder: IssueDir, what: str, channel: str, stdin: str) -> int:
    """What an editor working by a SKILL.md records itself, JSON on stdin: its scores (`scores`,
    which start the trace of a new run) or the items its self-check dropped (`self-check`)."""
    candidates = folder.read_candidates()
    try:
        value = json.loads(stdin)
    except json.JSONDecodeError as exc:
        print(f"ERROR stdin is not JSON: {exc}", file=sys.stderr)
        return 1
    if what == "scores":
        scored, missing = trace.record_scores(folder, channel, candidates, value)
        why = len((trace.load(folder.route_trace(channel)) or {}).get("why") or {})
        print(
            f"{scored} candidates scored, {missing} without a score, {scored - why} without a reason",
            file=sys.stderr,
        )
        return 0
    try:
        dropped = trace.record_self_check(folder, channel, candidates, value)
    except ValueError as exc:
        print(f"ERROR {exc}", file=sys.stderr)
        return 1
    print(f"{dropped} items dropped in the self-check recorded", file=sys.stderr)
    return 0


def validate(
    folder: IssueDir,
    en: bool = False,
    check_links: bool = False,
    drop_invalid: bool = False,
    floor: bool = True,
) -> int:
    """Check digest.json (digest.en.json with `en`) against the candidates and, with check_links,
    the pages; record the step in the trace. With drop_invalid, write it back without the failing
    items. `floor` warns when a full issue has fewer than digest.FLOOR items."""
    candidates = folder.read_candidates()
    path = folder.edition(en)
    data = issue.read(path)
    if en and data.get("lang") != "en":
        print('ERROR digest.en.json needs "lang": "en"', file=sys.stderr)
        return 1
    report = digest.validate(data, candidates)  # also fills in candidate urls the editor left out
    checked_links = check_links and not report.errors
    if checked_links:

        async def check() -> dict[str, digest.Page]:
            async with pipeline.make_client() as client:
                return await digest.check_links(digest.digest_urls(data), client)

        report = digest.validate(data, candidates, asyncio.run(check()))
    if not en and trace.needs_self_check(folder, data):
        report.warnings.append(f"no self_check in {routes.trace_name(data)}: run `trace self-check`")
    kept = len(data["items"]) - len(report.item_errors) if not report.errors else 0
    if (
        floor
        and not en
        and trace.skill_route(data)
        and data.get("mode") == "full"
        and 0 < kept < digest.FLOOR
    ):
        report.warnings.append(
            f"{kept} items, below the floor of {digest.FLOOR}: fill up from `list --backfill` and "
            "today's candidates with 4 points"
        )
    step = "en" if en else "final" if drop_invalid else "precheck" if check_links else "check"
    trace.record_validate(folder, data, trace.validate_step(step, data, report, checked_links))

    for error in report.errors:
        print(f"ERROR {error}", file=sys.stderr)
    for index, errors in sorted(report.item_errors.items()):
        title = data["items"][index].get("title") if isinstance(data["items"][index], dict) else None
        print(f"DROP  item {index + 1} {title!r}: {'; '.join(errors)}", file=sys.stderr)
    for warning in report.warnings:
        print(f"WARN  {warning}", file=sys.stderr)
    if report.errors:
        return 1
    if drop_invalid:
        issue.write(path, digest.apply_report(data, report, check_links))
        kept = len(data["items"]) - len(report.item_errors)
        print(f"ok: {kept} items kept, {len(report.item_errors)} dropped", file=sys.stderr)
        return 0
    print("ok" if report.ok else f"{len(report.item_errors)} invalid items", file=sys.stderr)
    return 0 if report.ok else 1
