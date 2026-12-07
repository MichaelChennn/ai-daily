# ruff: noqa: E501  (the page is HTML markup in strings, kept one element per line where it fits)
"""The sources page as one HTML file, laid out like the website's (web/src/pages/sources/index.astro
with SectionRail.astro): the source list by group, each card with its fetch and pick stats over the
last runs in the data folder. The data is daily/export.py's sources_data, as the website's."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from render_doc import LABELS, PRESS, RET_ARROW, _e, edition_file, footer, icons, lang_switch, page, wordmark

from daily import export, issue, site
from daily.config import SourceConfig

STRINGS = {
    "zh": {"title": "信息源", "groups": "按分组跳转", "runs": "统计最近 {n} 期", "disabled": "已停用",
           "ok": "抓取成功", "candidates": "平均候选", "picked": "入选条目", "never": "还没有抓取记录",
           "not": "暂不抓取", "repos": lambda n: f"{n} 个仓库",
           "description": "抓取的信息源，和每个源的抓取与入选统计。"},
    "en": {"title": "Sources", "groups": "Jump to a group", "runs": "Stats over the last {n} issues",
           "disabled": "Paused", "ok": "Fetched", "candidates": "Avg. candidates", "picked": "Picked",
           "never": "Not fetched yet", "not": "Not fetched", "repos": lambda n: f"{n} {'repo' if n == 1 else 'repos'}",
           "description": "The sources fetched, with fetch and pick stats for each."},
}  # fmt: skip


def _avatar(repo: str) -> str:
    return f"https://github.com/{repo.split('/')[0]}.png?size=40"


def _kind_in(group: dict[str, Any]) -> Any:
    """sources.ts kindIn: "官方博客 · RSS" is just "RSS" when the whole group is 官方博客."""
    heads = {s["kind"].split(" · ")[0] for s in group["sources"]}
    if len(heads) == 1:
        return lambda kind: " · ".join(kind.split(" · ")[1:]) or kind
    return lambda kind: kind


def _card(src: dict[str, Any], kind: str, s: dict[str, Any]) -> str:
    logo = (
        f'<img data-logo src="{_e(src["icon"])}" alt="" loading="lazy" referrerpolicy="no-referrer" />'
        if src["icon"]
        else ""
    )
    if src["homepage"]:
        name = (f'<a href="{_e(src["homepage"])}" target="_blank" rel="noopener" title="{_e(src["name"])}">{_e(src["name"])}</a>'
                '<span class="arr" aria-hidden="true">↗</span>')  # fmt: skip
    else:
        name = f'<span class="nm" title="{_e(src["name"])}">{_e(src["name"])}</span>'
    off = "" if src["enabled"] else f'<span class="off-tag">{_e(s["disabled"])}</span>'
    repos = ""
    if src["repos"]:
        rs = src["repos"]
        label = _e(s["repos"](len(rs)))
        dots = "".join(
            f'<span class="dot"><img src="{_e(_avatar(r))}" alt="" loading="lazy" /></span>' for r in rs[:3]
        )
        more = f'<span class="more">+{len(rs) - 3}</span>' if len(rs) > 3 else ""
        rows = "".join(
            f'<a href="https://github.com/{_e(r)}" target="_blank" rel="noopener" role="menuitem">'
            f'<img src="{_e(_avatar(r))}" alt="" loading="lazy" /><span class="nm">{_e(r)}</span><span class="k">↗</span></a>'
            for r in rs
        )
        repos = (
            f'<div class="srcs"><button type="button" aria-label="{label}" aria-expanded="false">{dots}{more}</button>'
            f'<span class="pop" role="menu"><span class="by">{label}</span>{rows}</span></div>'
        )
    st = src["stats"]
    if st:
        pairs = [(s["ok"], f"{st['ok']}/{st['runs']}"), (s["candidates"], f"{st['candidates']:.1f}"),
                 (s["picked"], str(st["picked"]))]  # fmt: skip
        stats = (
            '<dl class="stats">'
            + "".join(f"<div><dt>{_e(a)}</dt><dd>{_e(b)}</dd></div>" for a, b in pairs)
            + "</dl>"
        )
    else:
        stats = f'<p class="nostats">{_e(s["never"] if src["enabled"] else s["not"])}</p>'
    return (
        f'<article class="src drop{"" if src["enabled"] else " paused"}"><div class="face"><div class="head">'
        f'<span class="logo16">{_e(src["name"][:1])}{logo}</span><div class="who"><h3>{name}{off}</h3>'
        f'<p class="kind">{_e(kind)}</p></div>{repos}</div>{stats}</div></article>'
    )


def sources_view(sources: list[SourceConfig], data_dir: Path, lang: str) -> dict[str, Any]:
    """export.sources_data over the runs in data_dir, and how many runs that was."""
    runs = sorted(data_dir.glob(f"*/{issue.CANDIDATES}"))[-site.RECENT_DAYS :]
    stats = export.source_stats(sources, data_dir, site.load_issues(data_dir))
    return {**export.sources_data(sources, stats, lang), "runs": len(runs)}


def to_sources_html(
    data: dict[str, Any], lang: str, key: str = "", *, latest: str, issues: list[str], other: str | None
) -> str:
    """The sources page, in the data folder. data: sources_view(); latest: the newest issue's page
    from the data folder, where the arrow above the rail goes; issues: every issue's date."""
    s = STRINGS[lang]
    t = PRESS[lang]
    groups = [
        {"id": f"g-{i}", "label": g["label"], "kind": _kind_in(g),
         "sources": sorted(g["sources"], key=lambda x: not x["enabled"])}  # the paused ones last
        for i, g in enumerate(data["groups"])
    ]  # fmt: skip
    title = f"{s['title']} · {LABELS[lang]['name']}"
    ticks = "".join(
        f'<a class="tick" href="#{g["id"]}" aria-label="{_e(g["label"])}"><div class="fill"></div>'
        f'<div class="label"><span class="t">{_e(g["label"])}</span></div></a>'
        for g in groups
    )
    # data-issues holds only the newest issue: section-rail.js would point the arrow at the issue
    # the reader came from by the website's URLs, which these files do not have
    rail = (
        f'<nav class="rail back" id="rail" aria-label="{_e(s["groups"])}" style="--W:{min(20, len(groups))}">'
        f'<a class="ret" id="ret" href="{_e(latest)}" data-issues="{_e(issues[0] if issues else "")}" aria-label="{_e(t["back"])}">'
        f'{RET_ARROW}<span class="il">{_e(t["back"])}</span></a>'
        f'<div class="ticks" id="ticks"><div class="ticks-inner" id="ticksInner">{ticks}</div></div>'
        f'{icons(lang, edition_file("sources", key), current=True)}</nav><div class="bubble" id="bubble" hidden></div>'
    )
    sections = "".join(
        f'<section class="group" id="{g["id"]}"><div class="sec-h drop"><h2>{_e(g["label"])}</h2></div><div class="grid">'
        + "".join(_card(src, g["kind"](src["kind"]), s) for src in g["sources"])
        + "</div></section>"
        for g in groups
    )
    html = f"""{wordmark(lang, latest)}
{rail}
<main id="main" class="wide"><h1 class="sr-only">{_e(title)}</h1>
{sections}
</main>
{footer(s["runs"].format(n=data["runs"]), wide=True)}
{lang_switch(lang, other)}"""
    return page(lang, title, s["description"], html, ("controls.js", "section-rail.js"))
