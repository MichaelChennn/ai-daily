# /// script
# requires-python = ">=3.11"
# dependencies = ["httpx>=0.27", "feedparser>=6.0", "PyYAML>=6.0"]
# ///
"""ai-daily-digest: fetch AI news from primary sources, check a digest against them, render it.

Run with `uv run scripts/ai_daily.py <command>` (uv installs the three dependencies into its own
cache), or with plain `python` once httpx, feedparser and PyYAML are installed. Issues are written
under ./ai-daily/<date>/ in the current folder unless --data-dir says otherwise.

The `daily` package next to this file is also what the ai-daily repo's daily run (`python -m
deploy`) imports: both build and check an issue with the same daily.commands (#88).
"""

from __future__ import annotations

import argparse
import logging
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True  # the skill folder may be a symlink into a git repo

from daily import commands, digest, issue, process, render  # noqa: E402
from daily.config import load_sources  # noqa: E402
from daily.issue import IssueDir  # noqa: E402
from daily.window import Window  # noqa: E402
from render_doc import edition_file, to_html  # noqa: E402
from render_process import to_process_html  # noqa: E402
from render_sources import sources_view, to_sources_html  # noqa: E402

SOURCES_FILE = HERE.parent / "sources.yaml"
DATA_DIR = Path("ai-daily")
CHANNEL = "claude"  # the route ai-daily's validate knows for an agent editing by a SKILL.md
# The window ends now and starts this far back: a day, plus the two hours of overlap the repo's
# daily run uses, so a post that went up while yesterday's run was fetching is not missed.
WINDOW_HOURS = 26


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="ai_daily.py", description="AI news digest from primary sources")
    parser.add_argument("-v", "--verbose", action="store_true", help="debug logging")
    commands = parser.add_subparsers(dest="command", required=True)

    fetch = commands.add_parser("fetch", help="fetch and dedupe → <data-dir>/<date>/candidates.json")
    _issue_args(fetch)
    fetch.add_argument("--sources", type=Path, default=SOURCES_FILE, help="source list (YAML)")
    fetch.add_argument("--only", action="append", metavar="SOURCE_ID", help="fetch only these sources")
    fetch.add_argument("--hours", type=int, default=WINDOW_HOURS, help="how far back to look (default 26)")

    listing = commands.add_parser("list", help="one line per candidate, for browsing")
    _issue_args(listing)
    listing.add_argument("--kind", action="append", help="only this kind of candidate (repeatable)")
    listing.add_argument("--summary-chars", type=int, default=160, help="summary length shown, 0 for none")
    listing.add_argument(
        "--backfill", action="store_true", help="list instead the leftovers of earlier issues worth an item"
    )

    page = commands.add_parser("page", help="print the page text around keywords, to copy evidence verbatim")
    page.add_argument("url")
    page.add_argument("--grep", action="append", required=True, metavar="TEXT", help="keyword (repeatable)")
    page.add_argument("--context", type=int, default=200, help="characters shown on each side")

    record = commands.add_parser("trace", help="record the scores or the self-check (JSON on stdin)")
    record.add_argument("what", choices=["scores", "self-check"], help="scores starts a new trace")
    _issue_args(record)

    check = commands.add_parser("validate", help="check digest.json against the candidates and the pages")
    _issue_args(check)
    check.add_argument("--check-links", action="store_true", help="download sources, check quotes")
    check.add_argument("--drop-invalid", action="store_true", help="drop failing items, write back")
    check.add_argument("--en", action="store_true", help="check digest.en.json instead")

    render = commands.add_parser(
        "render", help="digest → digest.md, digest.html, process.html, and the data folder's sources.html"
    )
    _issue_args(render)
    render.add_argument("--sources", type=Path, default=SOURCES_FILE, help="source list (YAML)")

    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(name)s: %(message)s",
        stream=sys.stderr,
    )
    logging.getLogger("httpx").setLevel(logging.INFO if args.verbose else logging.WARNING)
    handlers = {
        "fetch": _fetch,
        "list": _list,
        "page": _page,
        "trace": _trace,
        "validate": _validate,
        "render": _render,
    }
    try:
        return handlers[args.command](args)
    except FileNotFoundError as exc:
        print(f"missing {exc.filename}", file=sys.stderr)
        return 1


def _issue_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--date", type=date.fromisoformat, help="issue date, default today (local time)")
    parser.add_argument("--data-dir", type=Path, default=DATA_DIR, help="default ./ai-daily")


def _issue(args: argparse.Namespace) -> IssueDir:
    return IssueDir.of(args.data_dir, args.date or date.today())


def _fetch(args: argparse.Namespace) -> int:
    end = datetime.now(timezone.utc)
    window = Window(issue_date=args.date or date.today(), start=end - timedelta(hours=args.hours), end=end)
    return commands.fetch(load_sources(args.sources), args.data_dir, window, args.only)


def _list(args: argparse.Namespace) -> int:
    return commands.listing(_issue(args), args.kind, args.summary_chars, args.backfill)


def _page(args: argparse.Namespace) -> int:
    return commands.page(args.url, args.grep, args.context)


def _trace(args: argparse.Namespace) -> int:
    return commands.record(_issue(args), args.what, CHANNEL, sys.stdin.read())


def _validate(args: argparse.Namespace) -> int:
    # The floor of items is a rule of the repo's issues; the skill's SKILL.md has none yet (#88 step 3).
    return commands.validate(_issue(args), args.en, args.check_links, args.drop_invalid, floor=False)


def _render(args: argparse.Namespace) -> int:
    folder = _issue(args)
    candidates = issue.read_if_exists(folder.candidates)
    # by key: "" for digest.json (English unless the user asked for Chinese), ".en" for digest.en.json
    editions = {key: path for key, path in (("", folder.digest), (".en", folder.digest_en)) if path.exists()}
    if not editions:
        print(f"missing {folder.digest}", file=sys.stderr)
        return 1
    sources = load_sources(args.sources)
    names = {s.id: s.name for s in sources}
    steps = process.issue_process(folder.path, candidates, names) if candidates else None
    datas = {key: issue.read(path) for key, path in editions.items()}
    langs = {key: "zh" if data.get("lang", "zh") == "zh" else "en" for key, data in datas.items()}
    counts = {key: (langs[key], len(data.get("items", []))) for key, data in datas.items()}
    written = []
    for key, data in datas.items():
        lang = langs[key]
        other = next((x for x in editions if x != key), None)
        pages = _pages(args.data_dir, key)
        made = {d for d in pages if (args.data_dir / d / edition_file("process", key)).exists()}
        sources_page = f"../{edition_file('sources', key)}"
        md = folder.path / f"digest{key}.md"
        md.write_text(render.to_markdown(data, candidates), encoding="utf-8")
        html = folder.path / edition_file("digest", key)
        html.write_text(
            to_html(
                data,
                candidates,
                pages=pages,
                other=edition_file("digest", other) if other is not None else None,
                sources=sources_page,
                process=edition_file("process", key) if steps else None,
                key=key,
            ),
            encoding="utf-8",
        )
        written += [md, html]
        if steps:
            page = folder.path / edition_file("process", key)
            page.write_text(
                to_process_html(
                    steps, lang, key, pages=pages, process_days=made | {folder.date}, editions=counts,
                    sources=sources_page,
                ),
                encoding="utf-8",
            )  # fmt: skip
            written.append(page)
        latest = max(pages) if pages else folder.date
        page = args.data_dir / edition_file("sources", key)
        page.write_text(
            to_sources_html(
                sources_view(sources, args.data_dir, lang),
                lang,
                key,
                latest=pages[latest][0] if latest in pages else f"{latest}/{edition_file('digest', key)}",
                issues=sorted(pages, reverse=True),
                other=edition_file("sources", other) if other is not None else None,
            ),
            encoding="utf-8",
        )
        written.append(page)
    for path in written:
        print(path)
    return 0


def _pages(data_dir: Path, key: str) -> dict[str, tuple[str, str]]:
    """Every issue in data_dir with this edition (render_doc.edition_file), for the timeline: its
    page from data_dir, and its first item's title."""
    name = f"digest{key}.json"
    pages = {}
    for path in data_dir.glob(f"*/{name}"):
        try:
            date.fromisoformat(path.parent.name)
            items = issue.read(path).get("items", [])
        except (ValueError, OSError):
            continue
        first = next((i for s in digest.SECTIONS for i in items if i.get("section") == s), None)
        pages[path.parent.name] = (
            f"{path.parent.name}/{edition_file('digest', key)}",
            first["title"] if first else "",
        )
    return pages


if __name__ == "__main__":
    sys.exit(main())
