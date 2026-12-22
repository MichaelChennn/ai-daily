"""`deploy render`: digest.json -> digest.md, the issue as it reads on GitHub (the site is web/)."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlsplit

from daily.dedup import url_key
from daily.digest import SECTIONS, backfill_label
from daily.digest import by_id as candidates_by_id

# What digest.md says around the items, by the digest's "lang": zh for the main issue, en for the
# English edition and the ai-daily-digest skill's English issues.
STRINGS = {
    "zh": {
        "name": "AI 晨报",
        "fallback": "降级版：今天的编辑环节没有完成，以下是按热度挑选的候选标题和原始链接，未经编辑。",
        "highlights": "今日要点",
        "sections": SECTIONS,
        "sources": "来源：",
        "space": "　",
        "mark": "（{}）",
        "hosts": {},
    },
    "en": {
        "name": "AI Daily",
        "fallback": "Fallback: today's editing did not finish. These are the top candidates' titles and "
        "links, not edited.",
        "highlights": "Highlights",
        "sections": {
            "headline": "🔥 Headlines",
            "model": "🧠 Models",
            "paper": "📄 Papers",
            "tool": "🛠 Open source & tools",
            "brief": "⚡ In brief",
        },
        "sources": "Sources: ",
        "space": "  ",
        "mark": " ({})",
        "hosts": {"HN 讨论": "HN discussion", "Reddit 讨论": "Reddit discussion"},
    },
}
HOST_LABELS = {
    "news.ycombinator.com": "HN 讨论",
    "www.reddit.com": "Reddit 讨论",
    "reddit.com": "Reddit 讨论",
    "github.com": "GitHub",
    "huggingface.co": "Hugging Face",
    "arxiv.org": "arXiv",
}


def to_markdown(digest: dict[str, Any], candidates: dict[str, Any] | None = None) -> str:
    lang = "en" if digest.get("lang", "zh") == "en" else "zh"
    s = STRINGS[lang]
    by_id = candidates_by_id(candidates)
    lines = [f"# {digest['date']} · {s['name']}", ""]
    if digest.get("mode") == "fallback":
        lines += [f"> {s['fallback']}", ""]
    if digest.get("highlights"):
        lines += [f"## {s['highlights']}", ""] + [f"- {h}" for h in digest["highlights"]] + [""]

    for section, heading in s["sections"].items():
        items = [item for item in digest.get("items", []) if item.get("section") == section]
        if not items:
            continue
        lines += [f"## {heading}", ""]
        for item in items:
            links = " · ".join(
                f"[{s['hosts'].get(label, label)}]({source['url']})"
                for source, label in source_labels(item["sources"], by_id)
            )
            if mark := backfill_label(item, lang):
                links += s["mark"].format(mark)
            if section == "brief" or not item.get("summary"):
                lines.append(f"- **{item['title']}** {item.get('summary', '')} {links}".replace("  ", " "))
                continue
            lines += [f"### {item['title']}", "", item["summary"], "", f"{s['sources']}{links}"]
            if item.get("tags"):
                lines[-1] += s["space"] + " ".join(f"`{t}`" for t in item["tags"])
            lines.append("")
        if lines[-1] != "":
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def source_labels(
    sources: list[dict[str, Any]], by_id: dict[str, dict[str, Any]]
) -> list[tuple[dict[str, Any], str]]:
    labels = [_label(s, by_id) for s in sources]
    # Several links from one source (three weight repos, two releases) read better by their own titles.
    return [
        (
            s,
            by_id[s["candidate_id"]]["title"]
            if labels.count(label) > 1 and s.get("candidate_id") in by_id
            else label,
        )
        for s, label in zip(sources, labels, strict=True)
    ]


def _label(source: dict[str, Any], by_id: dict[str, dict[str, Any]]) -> str:
    if source.get("title"):
        return source["title"]
    url = source["url"]
    c = by_id.get(source.get("candidate_id", ""))
    host = urlsplit(url).hostname or url
    if c is not None and url_key(url) == url_key(c["url"]) and c.get("kind") != "discussion":
        return c["source_name"]
    return HOST_LABELS.get(host, host.removeprefix("www."))
