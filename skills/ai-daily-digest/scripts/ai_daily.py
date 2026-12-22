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

import local_site  # noqa: E402
from daily import commands, issue, render, site  # noqa: E402
from daily.config import load_sources  # noqa: E402
from daily.issue import IssueDir  # noqa: E402
from daily.window import Window  # noqa: E402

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
        "render", help="digest → digest.md, and every issue in the data folder → its website (needs Node)"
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
    return commands.validate(_issue(args), args.en, args.check_links, args.drop_invalid)


def _render(args: argparse.Namespace) -> int:
    folder = _issue(args)
    candidates = issue.read_if_exists(folder.candidates)
    # digest.json is English unless the user asked for Chinese; digest.en.json goes with a Chinese one
    editions = [path for path in (folder.digest, folder.digest_en) if path.exists()]
    if not editions:
        print(f"missing {folder.digest}", file=sys.stderr)
        return 1
    for path in editions:
        md = path.with_suffix(".md")
        md.write_text(render.to_markdown(issue.read(path), candidates), encoding="utf-8")
        print(md)
    # The pages show only issues that pass validate, as the website does.
    if folder.date not in {i.slug for i in site.load_issues(args.data_dir)}:
        print(f"no pages for {folder.date}: it does not pass validate (see above)", file=sys.stderr)
        return 1
    sources = load_sources(args.sources)
    node = local_site.find_node()
    if node is None:
        print(local_site.NO_NODE.format(version=local_site.min_node()), file=sys.stderr)
        return 0
    try:
        local_site.build(args.data_dir, sources, node)
    except local_site.BuildError as exc:
        print(f"no pages: {exc}", file=sys.stderr)
        return 1
    pages = [Path("index.html")]
    for base in (Path(), Path("en")):
        pages += [base / folder.date / "index.html", base / folder.date / "process" / "index.html"]
    for page in pages:
        if (args.data_dir / page).exists():
            print(args.data_dir / page)
    return 0


if __name__ == "__main__":
    sys.exit(main())
