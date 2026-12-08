# ruff: noqa: E501  (the page is HTML markup in strings, kept one element per line where it fits)
"""A digest as Markdown, and as one HTML file laid out like an issue page of the ai-daily website.

The page is web/src/components/IssuePage.astro and the press components it uses, written out here
in Python; its styles and scripts are the website's own (press.css, controls.js, press.js), which
skills/build.py copies into assets/web/ and this inlines. Fonts, publisher logos and favicons load
from the network; offline the page falls back to system fonts and monograms.

Labels follow the digest's "lang": zh for a Chinese issue, en otherwise.
"""

from __future__ import annotations

import re
from datetime import date, timedelta
from html import escape
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from daily import export, render, site

WEB = Path(__file__).resolve().parent.parent / "assets" / "web"
SECTION_ORDER = ("headline", "model", "paper", "tool", "brief")
LABELS = {
    "zh": {
        "name": "AI 晨报",
        "highlights": "今日要点",
        "sources": "来源",
        "fallback": "降级版：以下是候选标题和原始链接，未经编辑。",
        "sections": {"headline": "🔥 头条", "model": "🧠 模型", "paper": "📄 论文",
                     "tool": "🛠 开源与工具", "brief": "⚡ 快讯"},
        "hosts": {},
    },
    "en": {
        "name": "AI Daily",
        "highlights": "Highlights",
        "sources": "Sources",
        "fallback": "Fallback: candidate titles and their links, not edited.",
        "sections": {"headline": "🔥 Headlines", "model": "🧠 Models", "paper": "📄 Papers",
                     "tool": "🛠 Open source & tools", "brief": "⚡ In brief"},
        "hosts": {"HN 讨论": "HN discussion", "Reddit 讨论": "Reddit discussion"},
    },
}  # fmt: skip


def _labels(digest: dict[str, Any]) -> dict[str, Any]:
    return LABELS["zh" if digest.get("lang", "zh") == "zh" else "en"]


def _links(item: dict[str, Any], by_id: dict[str, Any], hosts: dict[str, str]) -> list[tuple[str, str]]:
    return [(s["url"], hosts.get(label, label)) for s, label in render.source_labels(item["sources"], by_id)]


def _sections(digest: dict[str, Any]) -> list[tuple[str, list[dict[str, Any]]]]:
    items = digest.get("items", [])
    return [(s, [i for i in items if i.get("section") == s]) for s in SECTION_ORDER]


def to_markdown(digest: dict[str, Any], candidates: dict[str, Any] | None = None) -> str:
    labels = _labels(digest)
    by_id = {c["id"]: c for c in (candidates or {}).get("candidates", [])}
    lines = [f"# {digest['date']} · {labels['name']}", ""]
    if digest.get("mode") == "fallback":
        lines += [f"> {labels['fallback']}", ""]
    if digest.get("highlights"):
        lines += [f"## {labels['highlights']}", ""] + [f"- {h}" for h in digest["highlights"]] + [""]
    for section, items in _sections(digest):
        if not items:
            continue
        lines += [f"## {labels['sections'][section]}", ""]
        for item in items:
            links = " · ".join(f"[{text}]({url})" for url, text in _links(item, by_id, labels["hosts"]))
            if section == "brief" or not item.get("summary"):
                lines.append(f"- **{item['title']}** {item.get('summary', '')} {links}".replace("  ", " "))
                continue
            lines += [f"### {item['title']}", "", item["summary"], "", f"{labels['sources']}: {links}", ""]
        if lines[-1] != "":
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# What the website's pages say around an issue (web/src/lib/i18n.ts, `press` and a few others).
PRESS = {
    "zh": {
        "html_lang": "zh-CN",
        "rail": "日报时间轴",
        "latest": "回到最新一期",
        "no_issue": "这天没有日报",
        "weekdays": "日一二三四五六",
        "all_sources": "全部 {n} 个来源",
        "original": "原文",
        "discussion": "讨论",
        "fallback": "降级版",
        "theme": "切换日间/夜间",
        "languages": "Switch to English",
        "credit": "本期由 {editor} 编辑",
        "fallback_credit": "本期降级版，未经编辑",
        "sources": "信源",
        "process": "生成过程",
        "info": "关于本期",
        "back": "回到日报",
        "back_issue": "回到本期日报",
    },
    "en": {
        "html_lang": "en",
        "rail": "Issue timeline",
        "latest": "Back to the latest issue",
        "no_issue": "No issue this day",
        "weekdays": ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"),
        "all_sources": "All {n} sources",
        "original": "Original",
        "discussion": "Discussion",
        "fallback": "Fallback",
        "theme": "Toggle light / dark",
        "languages": "切换到中文版",
        "credit": "Edited by {editor}",
        "fallback_credit": "Fallback edition, unedited",
        "sources": "Sources",
        "process": "How it was made",
        "info": "About this issue",
        "back": "Back to reading",
        "back_issue": "Back to this issue",
    },
}
MONTHS_EN = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
FONTS = (
    "https://fonts.googleapis.com/css2?family=Inter:wght@100..900&family=JetBrains+Mono:wght@100..800"
    "&family=Noto+Sans+SC:wght@400;500&family=Noto+Serif+SC:wght@700&display=swap"
)
# PressLayout.astro's head scripts: the theme before the first paint, and a publisher logo that
# fails to load leaves its monogram showing.
HEAD_SCRIPT = """(() => {
  let saved = null
  try { saved = localStorage.getItem("theme") } catch {}
  const dark = matchMedia("(prefers-color-scheme: dark)")
  document.documentElement.dataset.theme = saved || (dark.matches ? "dark" : "light")
})()
document.addEventListener("error", (event) => {
  const target = event.target
  if (target instanceof HTMLImageElement && target.dataset.logo !== undefined) target.remove()
}, true)"""
MARK = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3.5h10" /><path d="M5 7.5h14" />'
    '<rect x="3" y="11.5" width="18" height="9" rx="2" /><path d="M7 16h6" /></svg>'
)
RET_ARROW = (
    '<svg width="18" height="18" viewBox="0 0 19 20" fill="none"><path d="M9.11 .89v16.89" stroke-width="3" '
    'stroke-miterlimit="10"></path><path d="M1.06 9.83l8.05 8.05 8.04-8.05" stroke-width="3" '
    'stroke-miterlimit="10"></path></svg>'
)
_WEN = '<g class="g-wen"><path class="ko" d="{0}"></path><path d="{0}"></path></g>'.format(
    "m5 8 6 6m-7 0 6-6 2-3M2 5h12M7 2h1"
)
_A = '<g class="g-a"><path class="ko" d="{0}"></path><path d="{0}"></path></g>'.format(
    "m22 22-5-10-5 10M14 18h6"
)
THEME_ICONS = (
    '<svg class="moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 '
    '9.8 9.8z"></path></svg><svg class="sun" width="18" height="18" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"></circle>'
    '<path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 '
    '6.3l1.4-1.4"></path></svg>'
)


SOURCES_ICON = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M4.9 19.1C1 15.2 1 8.8 4.9 4.9"></path>'
    '<path d="M7.8 16.2c-2.3-2.3-2.3-6.1 0-8.5"></path><circle cx="12" cy="12" r="2"></circle>'
    '<path d="M16.2 7.8c2.3 2.3 2.3 6.1 0 8.5"></path><path d="M19.1 4.9C23 8.8 23 15.1 19.1 19"></path></svg>'
)
INFO_ICON = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"></circle>'
    '<path d="M12 16v-4"></path><path d="M12 8h.01"></path></svg>'
)
PROCESS_ICON = (
    '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="8" height="8" x="3" y="3" rx="2">'
    '</rect><path d="M7 11v4a2 2 0 0 0 2 2h4"></path><rect width="8" height="8" x="13" y="13" rx="2"></rect></svg>'
)


def edition_file(stem: str, key: str = "") -> str:
    """A page of an edition: key "" for digest.json's (in whichever language it is written), ".en"
    for digest.en.json's. digest.html / digest.en.html, process(.en).html, sources(.en).html."""
    return f"{stem}{key}.html"


def _e(value: object) -> str:
    return escape(str(value), quote=True)


def issue_date(day: str, lang: str) -> str:
    """The date under the wordmark: 2026年12月7日 / 7 Dec 2026."""
    y, m, d = (int(x) for x in day.split("-"))
    return f"{y}年{m}月{d}日" if lang == "zh" else f"{d} {MONTHS_EN[m - 1]} {y}"


def tick_day(day: str, lang: str) -> str:
    """A rail tick's label: 12.07 周一 / 12.07 Mon."""
    d = date.fromisoformat(day)
    weekday = PRESS[lang]["weekdays"][(d.weekday() + 1) % 7]
    return f"{d.month:02}.{d.day:02} " + (f"周{weekday}" if lang == "zh" else weekday)


BRANDS = {"minimax": "MiniMax", "openai": "OpenAI", "deepseek": "DeepSeek", "gpt": "GPT", "glm": "GLM",
          "xai": "xAI"}  # fmt: skip


def model_name(model_id: str) -> str:
    """web/src/lib/models.ts modelName: "claude-opus-5-5" → "Claude Opus 5.5"; not an id → as is."""
    name = model_id.split("/")[-1]
    if not re.fullmatch(r"[a-z0-9.-]+", name):
        return model_id
    words: list[str] = []
    for token in name.split("-"):
        if token.isdigit() and words and words[-1].isdigit():
            words[-1] = f"{words[-1]}.{token}"  # "5-5" is version 5.5
        else:
            words.append(token)
    return " ".join(
        BRANDS.get(w) or (w.upper() if re.match(r"[a-z]\d|\d", w) else w[:1].upper() + w[1:]) for w in words
    )


def _host(url: str) -> str:
    return (urlsplit(url).hostname or "").removeprefix("www.")


def _favicon(url: str) -> str:
    return f"https://www.google.com/s2/favicons?domain={_host(url)}&sz=64"


def _logo(publisher: dict[str, str], cls: str, lazy: bool = True) -> str:
    loading = ' loading="lazy"' if lazy else ""
    return (
        f'<span class="{cls}">{_e(publisher["name"][:1])}<img data-logo src="{_e(publisher["icon"])}" alt=""'
        f'{loading} referrerpolicy="no-referrer" /></span>'
    )


def _dot(url: str) -> str:
    return f'<span class="dot"><img src="{_e(_favicon(url))}" alt="" referrerpolicy="no-referrer" /></span>'


def _pop_list(sources: list[dict[str, Any]], t: dict[str, Any]) -> str:
    """PopList.astro: the rows of a source popover, under "Original" and "Discussion"."""
    out = []
    for label, group in ((t["original"], [s for s in sources if not s["discussion"]]),
                         (t["discussion"], [s for s in sources if s["discussion"]])):  # fmt: skip
        if not group:
            continue
        out.append(f'<div class="grp">{_e(label)}</div>')
        out += [
            f'<a href="{_e(s["url"])}" target="_blank" rel="noopener" role="menuitem">'
            f'<img src="{_e(_favicon(s["url"]))}" alt="" referrerpolicy="no-referrer" />'
            f'<span class="nm">{_e(s["label"])}</span><span class="k">{"💬" if s["discussion"] else "↗"}</span></a>'
            for s in group
        ]
    return "".join(out)


def _meta(item: dict[str, Any], t: dict[str, Any], compact: bool = False) -> str:
    """ItemMeta.astro: publisher and date; with more than one source, a stack opening all of them."""
    publisher, published, sources = item["publisher"], item["published"], item["sources"]
    rest = sources[1:]
    label = _e(t["all_sources"].format(n=len(sources)))
    if compact:
        when = (
            f' · <time datetime="{_e(published["iso"])}">{_e(published["label"])}</time>' if published else ""
        )
        more = f'<span class="more">+{len(rest) - 2}</span>' if len(rest) > 2 else ""
        dots = "".join(_dot(s["url"]) for s in rest[:2])
        pop = _pop_list(sources, t) if len(sources) > 1 else ""
        return (
            f'<div class="meta"><div class="srcs"><button type="button" aria-label="{label}" aria-expanded="false">'
            f"{_logo(publisher, 'dot mono', lazy=False)}{dots}{more}</button>"
            f'<span class="pop" role="menu"><div class="by"><span class="pub">{_e(publisher["name"])}</span>{when}'
            f"</div>{pop}</span></div></div>"
        )
    out = [f'<div class="meta">{_logo(publisher, "logo16")}<span class="pub">{_e(publisher["name"])}</span>']
    if published:
        out.append(
            f'<span>·</span><time class="date" datetime="{_e(published["iso"])}">{_e(published["label"])}</time>'
        )
    out.append('<span class="sp"></span>')
    if len(sources) > 1:
        more = f'<span class="more">+{len(rest) - 3}</span>' if len(rest) > 3 else ""
        out.append(
            f'<div class="srcs"><button type="button" aria-label="{label}" aria-expanded="false">'
            f"{''.join(_dot(s['url']) for s in rest[:3])}{more}</button>"
            f'<span class="pop" role="menu">{_pop_list(sources, t)}</span></div>'
        )
    out.append("</div>")
    return "".join(out)


def _card(item: dict[str, Any], t: dict[str, Any], index: int) -> str:
    """ItemCard.astro: a full item; scrolled up, it folds into a spine under the earlier cards."""
    url = _e(item["sources"][0]["url"])
    return (
        f'<article class="stack-card sticky" data-i="{index}" style="z-index:{index + 1}"><div class="face">'
        f'<div class="full">{_meta(item, t)}<h3><a href="{url}" target="_blank" rel="noopener">'
        f'{_e(item["title"])}<span class="arr">↗</span></a></h3><p class="summary">{_e(item["summary"])}</p></div>'
        f'<div class="strip" aria-hidden="true">{_logo(item["publisher"], "logo16")}'
        f'<span class="st">{_e(item["title"])}</span></div></div></article>'
    )


def _brief(item: dict[str, Any], t: dict[str, Any]) -> str:
    url = _e(item["sources"][0]["url"])
    summary = (
        f'<div class="bs"><div><p class="summary">{_e(item["summary"])}</p></div></div>'
        if item["summary"]
        else ""
    )
    return (
        f'<li class="drop"><span class="bt"><a href="{url}" target="_blank" rel="noopener">{_e(item["title"])}</a>'
        f"</span>{_meta(item, t, compact=True)}{summary}</li>"
    )


def icons(lang: str, sources: str | None, current: bool = False) -> str:
    """RailIcons.astro, without the archive: the sources page's link under the timeline."""
    if not sources:
        return '<div class="icons"></div>'
    label = _e(PRESS[lang]["sources"])
    here = ' aria-current="page"' if current else ""
    return (
        f'<div class="icons"><a class="icon-btn" href="{_e(sources)}" aria-label="{label}"{here}>'
        f'<span class="ic">{SOURCES_ICON}</span><span class="il">{label}</span></a></div>'
    )


def rail(
    day: str,
    lang: str,
    pages: dict[str, tuple[str, str]],
    *,
    root: str = "../",
    sources: str | None = None,
    process_days: frozenset[str] | set[str] = frozenset(),
    process: bool = False,
    key: str = "",
) -> str:
    """Rail.astro: one tick per calendar day from the newest issue down to the first. pages: every
    issue by date, (its page from the data folder, its headline); root: the data folder from this
    page. On a 生成过程 page the ticks go to each issue's 生成过程 where it has one, and the arrow
    back to this issue."""
    t = PRESS[lang]
    latest, first = max(pages), min(pages)
    days, d = [], date.fromisoformat(latest)
    while d >= date.fromisoformat(first):
        days.append(d.isoformat())
        d -= timedelta(days=1)

    def href(d: str) -> str:
        if process and d in process_days:
            return f"{root}{d}/{edition_file('process', key)}"
        return root + pages[d][0]

    ticks = []
    for d in days:
        label = f'<span class="d">{_e(tick_day(d, lang))}</span>'
        if d in pages:
            current = ' aria-current="page"' if d == day else ""
            ticks.append(
                f'<a class="tick{" active" if d == day else ""}" data-iso="{d}" href="{_e(href(d))}" aria-label="{d}"'
                f'{current}><div class="fill"></div><div class="label">{label}<span class="t">{_e(pages[d][1])}</span>'
                "</div></a>"
            )
        else:
            ticks.append(
                f'<span class="tick empty" data-iso="{d}" aria-disabled="true" aria-label="{d}"><div class="fill"></div>'
                f'<div class="label">{label}<span class="t none">{_e(t["no_issue"])}</span></div></span>'
            )
    cls = "rail" + (" off-latest" if day != latest else "") + (" back" if process else "")
    if process:
        ret, ret_label, tab = root + pages[day][0], t["back_issue"], ""
    else:
        ret, ret_label = root + pages[latest][0], t["latest"]
        tab = ' tabindex="-1"' if day == latest else ""
    return (
        f'<nav class="{cls}" id="rail" aria-label="{_e(t["rail"])}" style="--W:{min(20, len(days))}" '
        f'data-current="{day}" data-latest="{latest}">'
        f'<a class="ret" id="ret" href="{_e(ret)}" aria-label="{_e(ret_label)}"{tab}>{RET_ARROW}'
        f'<span class="il">{_e(ret_label)}</span></a>'
        f'<div class="ticks" id="ticks"><div class="ticks-inner" id="ticksInner">{"".join(ticks)}</div></div>'
        f'{icons(lang, sources)}</nav><div class="bubble" id="bubble" hidden></div>'
    )


def wordmark(lang: str, home: str, day: str | None = None, edition: str = "") -> str:
    """Wordmark.astro: the logo, and on an issue's pages its date."""
    name = LABELS[lang]["name"]
    out = f'<div class="brand"><a class="logo {lang}" href="{_e(home)}" id="logo">{MARK}<span>{_e(name)}</span></a>'
    if day:
        out += f'<p class="issue-date"><time datetime="{day}">{_e(issue_date(day, lang))}</time>{edition}</p>'
    return out + "</div>"


def footer(note: str, wide: bool = False) -> str:
    """PressFooter.astro's line, without the repo, feed and license links the website has."""
    cls = ' class="wide"' if wide else ""
    return f'<footer{cls}><p class="about"><span class="nw">{_e(note)}</span></p><span class="ext"></span></footer>'


def tools(lang: str, process: str | None, current: bool = False) -> str:
    """PressFooter.astro's ⓘ button and the toolbar it opens, with the issue's 生成过程."""
    if not process:
        return ""
    t = PRESS[lang]
    info, label = _e(t["info"]), _e(t["process"])
    here = ' aria-current="page"' if current else ""
    return (
        f'<button class="info" id="info" aria-label="{info}" title="{info}" aria-expanded="false" '
        f'aria-controls="tools">{INFO_ICON}</button><div class="tools" id="tools" role="toolbar" '
        f'aria-label="{info}"><a href="{_e(process)}" aria-label="{label}" data-label="{label}"{here}>'
        f"{PROCESS_ICON}</a></div>"
    )


def lang_switch(lang: str, other: str | None) -> str:
    """PressFooter.astro's language switch; hidden when the other language was not written."""
    t = PRESS[lang]
    glyphs = _A + _WEN if lang == "zh" else _WEN + _A
    href, style = (_e(other), "") if other else ("#", ' style="display:none"')
    to = "en" if lang == "zh" else "zh"
    return (
        f'<a class="lang" id="lang" href="{href}" hreflang="{to}" data-lang="{to}" aria-label="{_e(t["languages"])}" '
        f'title="{_e(t["languages"])}"{style}><svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        f"{glyphs}</svg></a>"
    )


def page(lang: str, title: str, description: str, body: str, scripts: tuple[str, ...]) -> str:
    """PressLayout.astro: the head, then the body, the theme toggle and the page's scripts."""
    t = PRESS[lang]
    script = "\n".join((WEB / name).read_text(encoding="utf-8") for name in scripts)
    return f"""<!doctype html>
<html lang="{t["html_lang"]}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<style>@view-transition {{ navigation: auto; }} @media (prefers-reduced-motion: reduce) {{ @view-transition {{ navigation: none; }} }}</style>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="{_e(FONTS)}" />
<style>{(WEB / "press.css").read_text(encoding="utf-8")}</style>
<link rel="expect" href="#content-end" blocking="render" />
<title>{_e(title)}</title>
<meta name="description" content="{_e(description)}" />
<script>{HEAD_SCRIPT}</script>
</head>
<body>
{body}
<button class="theme" id="theme" aria-label="{_e(t["theme"])}">{THEME_ICONS}</button>
<script>{script}</script>
<div id="content-end" hidden></div>
</body>
</html>
"""


def to_html(
    digest: dict[str, Any],
    candidates: dict[str, Any] | None = None,
    *,
    pages: dict[str, tuple[str, str]] | None = None,
    other: str | None = None,
    sources: str | None = None,
    process: str | None = None,
    key: str = "",
) -> str:
    """The issue page. pages: every issue in this language by date, (its page from the data folder,
    its headline), for the timeline; this issue is added if missing. other: this issue in the other
    language; sources: the sources page; process: this issue's 生成过程; all three from this page."""
    lang = "zh" if digest.get("lang", "zh") == "zh" else "en"
    t = PRESS[lang]
    day = digest["date"]
    by_id = {c["id"]: c for c in (candidates or {}).get("candidates", [])}
    sections = export._sections(digest.get("items", []), by_id, lang)
    headline = sections[0]["items"][0]["title"] if sections and sections[0]["items"] else ""
    pages = {**(pages or {}), day: (pages or {}).get(day, (f"{day}/{edition_file('digest', key)}", headline))}
    fallback = digest.get("mode") == "fallback"
    name = LABELS[lang]["name"]
    title = f"{day} · {name}" + (("（降级版）" if lang == "zh" else " (fallback)") if fallback else "")

    body = []
    if fallback:
        notice = site.FALLBACK_NOTICE if lang == "zh" else site.FALLBACK_NOTICE_EN
        body.append(f'<p class="notice drop">{_e(notice)}</p>')
    for k, section in enumerate(sections, 1):
        full = [i for i in section["items"] if not i["compact"]]
        briefs = [i for i in section["items"] if i["compact"]]
        body.append(
            f'<section data-sec="{section["id"]}" id="{section["id"]}"><div class="sec-h drop">'
            f'<span class="n">{k:02}</span><h2>{_e(section["label"])}</h2></div>'
            f'<div class="stack">{"".join(_card(item, t, i) for i, item in enumerate(full))}</div>'
            + (f'<ul class="briefs">{"".join(_brief(item, t) for item in briefs)}</ul>' if briefs else "")
            + "</section>"
        )
    edition = f"<span>{_e(t['fallback'])}</span>" if fallback else ""
    credit = (
        t["fallback_credit"] if fallback else t["credit"].format(editor=model_name(export.editor(digest)))
    )
    html = f"""{wordmark(lang, "../" + pages[max(pages)][0], day, edition)}
{rail(day, lang, pages, sources=sources)}
<main id="main"><h1 class="sr-only">{_e(title)}</h1>
{"".join(body)}
</main>
{footer(credit)}
{tools(lang, process)}
{lang_switch(lang, other)}"""
    return page(lang, title, " ".join(digest.get("highlights") or []), html, ("controls.js", "press.js"))
