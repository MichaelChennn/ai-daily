# ruff: noqa: E501  (the page is HTML markup in strings, kept one element per line where it fits)
"""An issue's 生成过程 (how it was made) as one HTML file, laid out like the website's.

The page is web/src/components/ProcessPage.astro, and its numbers and copy web/src/lib/flow.ts,
written out here in Python for the one route this skill has: the agent running SKILL.md (the
website's Claude route). The data is daily/process.py's, from candidates.json, the digests and the
trace. Where the website's copy is about its own routes (which edition became the main one, the
Beta pages), this page says what the skill does instead: the editions it wrote.
"""

from __future__ import annotations

import re
from datetime import datetime
from typing import Any

from render_doc import (
    LABELS,
    _e,
    edition_file,
    footer,
    lang_switch,
    model_name,
    page,
    rail,
    tools,
    wordmark,
)

SCORE_MAX = (3, 3, 2)  # 重要性, 实用性, 新颖性: daily-editor SKILL.md section 2
FULL = 5  # a cut's list shows this many rows in full; more scroll in a box (CutBox.astro)
ROUTE = "claude"  # daily.process's id for the route that edits by a SKILL.md
# The site whose favicon stands for the model that edited, by the model id's first word.
MODEL_HOSTS = {"claude": "claude.ai", "gpt": "openai.com", "o3": "openai.com", "o4": "openai.com",
               "gemini": "gemini.google.com", "deepseek": "deepseek.com", "qwen": "qwen.ai",
               "minimax": "minimax.io", "glm": "z.ai", "kimi": "kimi.com", "grok": "x.ai"}  # fmt: skip


def hm(iso: str | None) -> str:
    """HH:MM in the reader's local time."""
    if not iso:
        return ""
    try:
        return datetime.fromisoformat(iso).astimezone().strftime("%H:%M")
    except ValueError:
        return ""


# validate's messages (daily/digest.py) in Chinese: web/src/lib/process.ts REASONS.
REASONS: list[tuple[str, Any]] = [
    (r"^evidence quote must be 1-\d+ characters$", lambda: "缺少原文引文"),
    (r"^evidence quote not found on (\S+): (.*)$", lambda _url, quote: f"引文在原文里找不到：{quote}"),
    (
        r"^'(.+)' does not appear in the (?:cited material|published items)$",
        lambda tok: f"「{tok}」在原文里找不到",
    ),
    (
        r"^number (.+) does not appear in the (?:cited material|published items)$",
        lambda n: f"数字 {n} 在原文里找不到",
    ),
    (r"^summary longer than (\d+) characters$", lambda n: f"摘要超过 {n} 字"),
    (r"^title longer than (\d+) characters$", lambda n: f"标题超过 {n} 字"),
    (r"^summary is empty$", lambda: "摘要为空"),
    (r"^title is empty$", lambda: "标题为空"),
    (r"^unknown candidate_id (.+)$", lambda i: f"候选 {i} 不存在"),
    (r"^sources must be a non-empty list$", lambda: "没有来源"),
    (
        r"^the paper section needs a paper as its main source, not (\S+)$",
        lambda _k: "论文版块的主来源不是论文",
    ),
    (r"^a commentary item belongs in the brief section, not (\S+)$", lambda _s: "博主和周报文章只能放进快讯"),
    (r"^at most (\d+) commentary items per issue$", lambda n: f"博主和周报文章每期最多 {n} 条"),
    (r"^only (\d+) valid items \(minimum (\d+)\)$", lambda n, m: f"只有 {n} 条有效条目，至少要 {m} 条"),
    (r"^highlights must have 1-(\d+) sentences$", lambda n: f"日报简介的句数不对：只能写 1–{n} 句"),
    (r"^highlight: (.+)$", lambda rest: f"日报简介里：{reason_zh(rest)}"),
]


def reason_zh(reason: str) -> str:
    for pattern, say in REASONS:
        if m := re.match(pattern, reason):
            return say(*m.groups())
    return reason


# ---------------------------------------------------------------------------------------------
# The copy: flow.ts's, for one route. In English the counts name what they count: candidates
# before writing, items after.

MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
FILTER_EN = {"与 AI 无关": "Not about AI", "点赞不够": "Too few upvotes", "衍生权重": "Derived model weights",
             "模型发布太久": "Model released too long ago", "标题命中排除规则": "Title matches an exclude rule",
             "今日 star 不够": "Too few stars today"}  # fmt: skip
STEP_ZH = {"第一稿校验": "预检", "修改稿校验": "正式校验"}
STEP_EN = {"挑选": "Pick", "第一稿校验": "Precheck", "预检": "Precheck", "修改稿校验": "Final check",
           "正式校验": "Final check", "自检": "Self-check", "未发布": "Not published", "校验": "Check",
           "英文版校验": "English check"}  # fmt: skip


def _n_of(n: int, one: str, many: str | None = None) -> str:
    return f"{n} {one if n == 1 else many or one + 's'}"


def _fetch_code(error: str | None) -> re.Match[str] | None:
    return re.search(r"'(\d{3}) ([^']*)'", error or "")


def _count_zh(frm: int | None, n: int, _unit: str) -> str:
    return f"{frm} 条 → {n} 条" if frm is not None and frm != n else f"{n} 条"


def _count_en(frm: int | None, n: int, unit: str) -> str:
    noun = ("candidate" if n == 1 else "candidates") if unit == "c" else ("item" if n == 1 else "items")
    return f"{frm} → {n} {noun}" if frm is not None and frm != n else f"{n} {noun}"


def _fetch_error_zh(error: str | None) -> str:
    m = _fetch_code(error)
    return f"抓取出错（{m[1]} {m[2]}）" if m else "抓取出错"


def _fetch_error_en(error: str | None) -> str:
    m = _fetch_code(error)
    return f"Fetch failed ({m[1]} {m[2]})" if m else "Fetch failed"


ZH: dict[str, Any] = {
    "unrecorded": "当时未记录",
    "count": _count_zh,
    "points": lambda n: f"{n} 分",
    "sources": lambda n, fetched: f"{n} 个信源" + (f" · 共 {fetched} 条候选" if fetched is not None else ""),
    "sources_failed": lambda n: f"{n} 个信源出错",
    "fetch_error": _fetch_error_zh,
    "reasons": lambda rs: "；".join(reason_zh(r) for r in rs if r),
    "filter_reason": lambda r: r,
    "step_label": lambda s: STEP_ZH.get(s, s),
    "covered_on": lambda day: f"{day} 那期写过",
    "issue_chip": lambda day: f"{day[5:]} 期",
    "f1": {"name": "脚本抓取信息后过滤", "rule": "过滤掉：点赞、星数不够，太旧，或者和 AI 无关的。",
           "cut": lambda n: f"{n} 条被过滤", "groups": "原因",
           "note": "Hacker News 的分数门槛在服务器端过滤，没有记录，不在下面。",
           "unrecorded": "过滤掉的当时未记录"},
    "f2": {"name": "合并重复网址", "rule": "几个信源抓到同一个网址时，去掉重复的。", "cut": lambda n: f"{n} 条重复"},
    "f3": {"name": "去掉已发布", "rule": "去掉以前几期已经写过的。", "cut": lambda n: f"{n} 条以前几期写过",
           "groups": "期号"},
    "lane": {
        "unrecorded": "打分、挑选、写稿",
        "pick": {
            "name": "模型进行打分、挑选",
            "rule": '每条候选打分因素：<a class="dim" href="#mx">重要性、实用性、新颖性</a>。<br>按分数和当天的分量挑选。',
            "cut": lambda n: f"{n} 条没选",
        },
        "write": {"name": "参考原文写稿", "rule": "打开每条的原始网页，照原文写，同一件事的几个来源并成一条。"},
    },
    "check": {
        "passed": "全部通过",
        "self": {"name": "自检", "again": "再次自检", "rule": "逐条对照原文检查。", "cut": lambda n: f"{n} 条自检时删掉"},
        "pre": {"name": "预检", "rule": "程序查一遍：引文、数字和专有名词都要在原文里找得到，摘要不能太长。只报告，不删。",
                "cut": lambda n: f"{n} 条没过"},
        "fix": {"name": "预检修改", "rule": "按预检报告补上原文引用，或者整条删掉，不许改写正文。"},
        "final": {"name": "正式校验", "rule": "程序再查一次，仍不合格的整条删掉。", "cut": lambda n: f"{n} 条被删"},
        "highlights": "日报简介里有原文找不到的内容：改用条目标题写简介，又查了一次。",
        "en": {"name": "写英文版", "rule": "中文版通过后，照同一批原文另写英文版（不是翻译），再检查一次。<br>英文版删掉的不影响中文版。",
               "cut": lambda n: f"{n} 条英文版删掉"},
    },
    "publish": {
        "name": "写成日报",
        "rule": "通过校验的条目写成 digest.md 和 digest.html。",
        "none": "没有交出合格的稿子：本期是降级版，未经编辑。",
    },
    "ends": {"zh": "中文版", "en": "英文版", "initial": {"zh": "中", "en": "EN"},
             "sub": lambda n: f"本期日报 · 发布 {n} 条", "fallback": "降级版"},
    "matrix": {
        "dropped": "被删", "high": "高分没选", "all": "全部",
        "state": {"published": "发布", "dropped": "被删", "unpicked": "没选"},
        "head": lambda route, state, step, why: f"{route} · {state}" + (f" · {step}" if step else "") + (f"：{why}" if why else ""),
    },
    "page": {
        "title": "生成过程", "description": lambda d: f"{d} 这期日报从抓取到发布，每一步留下和去掉了什么。",
        "sources": "信息来源", "table": "每条候选的打分和去向", "filter_label": "筛选候选",
        "legend": ["发布", "被删", "没选", " · 数字是三项分数之和（0–8），点一行看每项分数和原因"],
        "dims": ["重要性", "实用性", "新颖性"], "unscored": "没有打分", "close": "关闭", "none": "没有符合的条目",
        "search": "搜索标题或信源", "search_label": "搜索", "expand": "展开", "expand_all": lambda n: f"展开全部 {n} 条",
        "collapse": "收起", "all": lambda n: f"全部 {n}", "group_by": lambda g: f"按{g}筛",
    },
}  # fmt: skip

EN: dict[str, Any] = {
    "unrecorded": "Not recorded at the time",
    "count": _count_en,
    "points": lambda n: _n_of(n, "point"),
    "sources": lambda n, fetched: _n_of(n, "source") + (f" · {_n_of(fetched, 'candidate')}" if fetched is not None else ""),
    "sources_failed": lambda n: f"{_n_of(n, 'source')} failed",
    "fetch_error": _fetch_error_en,
    "reasons": lambda rs: "; ".join(r for r in rs if r),
    "filter_reason": lambda r: FILTER_EN.get(r, r),
    "step_label": lambda s: STEP_EN.get(re.sub(r"[，,\s]", "", s), s),
    "covered_on": lambda day: f"Covered on {day}",
    "issue_chip": lambda day: f"{MONTHS[int(day[5:7]) - 1]} {int(day[8:])}",
    "f1": {"name": "Fetch and filter", "rule": "Filtered out: too few upvotes or stars, too old, or not about AI.",
           "cut": lambda n: f"{n} filtered out", "groups": "reason",
           "note": "Hacker News filters by score on its own server, so those aren't recorded or listed here.",
           "unrecorded": "What was filtered out wasn't recorded at the time"},
    "f2": {"name": "Merge duplicate links", "rule": "When several sources fetch the same link, the duplicates are dropped.",
           "cut": lambda n: _n_of(n, "duplicate")},
    "f3": {"name": "Drop what's been covered", "rule": "Drop what earlier issues already covered.",
           "cut": lambda n: f"{n} covered before", "groups": "issue"},
    "lane": {
        "unrecorded": "Score, pick and write",
        "pick": {
            "name": "Score and pick",
            "rule": 'Every candidate is scored on <a class="dim" href="#mx">importance, usefulness and novelty</a>.<br>Picked by score and by how much news the day has.',
            "cut": lambda n: f"{n} not picked",
        },
        "write": {"name": "Write from the originals",
                  "rule": "Opens each item's original pages and writes from them; several sources on one story become one item."},
    },
    "check": {
        "passed": "All passed",
        "self": {"name": "Self-check", "again": "Self-check again", "rule": "Each item checked against its original.",
                 "cut": lambda n: f"{n} removed in self-check"},
        "pre": {"name": "Precheck",
                "rule": "A program checks that quotes, numbers and names all appear in the original, and that summaries aren't too long. It only reports; nothing is removed.",
                "cut": lambda n: f"{n} didn't pass"},
        "fix": {"name": "Fix after precheck",
                "rule": "Add the quotes the precheck asked for, or remove the item. The text may not be rewritten."},
        "final": {"name": "Final check", "rule": "The program checks again and removes any item that still fails.",
                  "cut": lambda n: f"{n} removed"},
        "highlights": "The issue summary had something not in the originals, so it was rewritten from the item titles and checked again.",
        "en": {"name": "Write the English edition",
               "rule": "Once the Chinese edition passed, an English one was written from the same originals (not translated) and checked again.<br>What it removes doesn't change the Chinese edition.",
               "cut": lambda n: f"{n} removed from the English edition"},
    },
    "publish": {
        "name": "Write the issue",
        "rule": "The items that passed are written to digest.md and digest.html.",
        "none": "No draft passed its checks, so this issue is the fallback edition, unedited.",
    },
    "ends": {"zh": "Chinese edition", "en": "English edition", "initial": {"zh": "中", "en": "EN"},
             "sub": lambda n: f"This issue · {_n_of(n, 'item')}", "fallback": "Fallback"},
    "matrix": {
        "dropped": "Removed", "high": "High score, not picked", "all": "All",
        "state": {"published": "Published", "dropped": "Removed", "unpicked": "Not picked"},
        "head": lambda route, state, step, why: f"{route} · {state}" + (f" · {step}" if step else "") + (f": {why}" if why else ""),
    },
    "page": {
        "title": "How it was made",
        "description": lambda d: f"How the {d} issue went from fetching to publishing: what each step kept and what it removed.",
        "sources": "Sources", "table": "Every candidate: its scores and where it went", "filter_label": "Filter the candidates",
        "legend": ["Published", "Removed", "Not picked", " · The number is the three scores added up (0–8). Click a row for each score and the reasons."],
        "dims": ["Importance", "Usefulness", "Novelty"], "unscored": "Not scored", "close": "Close", "none": "Nothing matches",
        "search": "Search titles or sources", "search_label": "Search", "expand": "Expand", "expand_all": lambda n: f"Expand all {n}",
        "collapse": "Collapse", "all": lambda n: f"All {n}", "group_by": lambda g: f"Filter by {g}",
    },
}  # fmt: skip

COPY = {"zh": ZH, "en": EN}


# ---------------------------------------------------------------------------------------------
# flow.ts: the steps, every count and every line of copy.


def _node(id: str, name: str, *, at: str = "", num: str | None = None, rule: str | None = None,
          cuts: list[dict[str, Any]] | None = None, flat: str | None = None, unrecorded: bool = False) -> dict[str, Any]:  # fmt: skip
    return {"id": id, "name": name, "at": at, "num": num, "rule": rule, "cuts": cuts or [], "flat": flat,
            "unrecorded": unrecorded}  # fmt: skip


def _spine(
    p: dict[str, Any], t: dict[str, Any], issue_href: Any
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    f = p["funnel"]
    fetched = f["raw"] + f["filtered"] if f["raw"] is not None and f["filtered"] is not None else None
    failed = [s for s in p["sources"] if s["status"] and s["status"] != "ok"]
    source = {
        "num": t["sources"](len(p["sources"]), fetched),
        "cuts": [{"label": t["sources_failed"](len(failed)),
                  "items": [{"title": s["name"], "why": t["fetch_error"](s["error"])} for s in failed]}]
        if failed else [],
    }  # fmt: skip
    filtered = [
        {"title": it["title"], "why": t["filter_reason"](it["reason"]), "source": g["name"],
         "group": t["filter_reason"](it["reason"])}
        for g in p["filtered"] or [] for it in g["items"]
    ]  # fmt: skip
    old = [
        {"title": d["title"], "why": t["covered_on"](d["published_on"]), "href": issue_href(d["published_on"]),
         "group": t["issue_chip"](d["published_on"])}
        for d in sorted(p["already_published"], key=lambda d: d["published_on"] or "", reverse=True)
    ]  # fmt: skip
    merged = (
        f["raw"] - f["after_url_merge"] if f["raw"] is not None and f["after_url_merge"] is not None else 0
    )
    f1, f2, f3 = t["f1"], t["f2"], t["f3"]
    spine = [
        _node("f1", f1["name"], num=t["unrecorded"] if f["raw"] is None else t["count"](fetched, f["raw"], "c"),
              rule=f1["rule"],
              cuts=[{"label": f1["cut"](f["filtered"]), "items": filtered, "groups": f1["groups"], "note": f1["note"]}]
              if f["filtered"] else [],
              flat=f1["unrecorded"] if f["filtered"] is None else None, unrecorded=f["filtered"] is None),
        _node("f2", f2["name"],
              num=t["unrecorded"] if f["after_url_merge"] is None else t["count"](f["raw"], f["after_url_merge"], "c"),
              rule=f2["rule"], cuts=[{"label": f2["cut"](merged)}] if merged else []),
        _node("f3", f3["name"],
              num=t["unrecorded"] if f["candidates"] is None else t["count"](f["after_url_merge"], f["candidates"], "c"),
              rule=f3["rule"],
              cuts=[{"label": f3["cut"](f["already_published"]),
                     "items": old if len(old) == f["already_published"] else None, "groups": f3["groups"]}]
              if f["already_published"] else []),
    ]  # fmt: skip
    return source, spine


def _lane(c: dict[str, Any], p: dict[str, Any], t: dict[str, Any]) -> list[dict[str, Any]]:
    """flow.ts lane() for the Claude route: 打分、挑选 → 写稿 → 自检 → 预检 → 预检修改 → 正式校验 →
    写英文版. Each check round starts from the count its trace says it was handed."""
    nodes: list[dict[str, Any]] = []
    rows = {r["id"]: r for r in p["rows"]}
    steps = c["steps"]

    def nid() -> str:
        return f"{ROUTE}-{len(nodes) + 1}"

    def cell(cid: str) -> dict[str, Any] | None:
        return rows[cid]["cells"].get(c["id"]) if cid in rows else None

    if not c["recorded"]:
        nodes.append(_node(nid(), t["lane"]["unrecorded"], num=t["unrecorded"], unrecorded=True))
        _checks(c, steps, None, nodes, nid, t)
        return nodes

    pool = [r["id"] for r in p["rows"]]
    pick = next((s for s in steps if s["step"] == "pick"), None)
    rounds = [s for s in steps if s.get("fed") is not None]
    picked = [i for i in pool if (cell(i) or {}).get("state") != "unpicked"]
    unpicked = sorted(
        (i for i in pool if i not in picked), key=lambda i: -((cell(i) or {}).get("total") or 0)
    )
    k = t["lane"]["pick"]
    nodes.append(_node(
        nid(), k["name"], at=hm(c["started_at"] or (pick or {}).get("at")), num=t["count"](len(pool), len(picked), "c"),
        rule=k["rule"],
        cuts=[{"label": k["cut"](len(unpicked)),
               "items": [{"title": rows[i]["title"], "source": rows[i]["source"],
                          "why": t["points"](total) if (total := (cell(i) or {}).get("total")) is not None else None}
                         for i in unpicked]}] if unpicked else [],
    ))  # fmt: skip

    first = rounds[0] if rounds else None
    # what was written: the first check round's items, plus what a self-check took out before it
    before = [
        s for s in steps if s["step"] == "self_check" and (not first or steps.index(s) < steps.index(first))
    ]
    written = (first or {}).get("fed", 0) or 0
    written += sum(len(s.get("dropped") or []) for s in before)
    w = t["lane"]["write"]
    nodes.append(_node(nid(), w["name"], num=t["count"](len(picked), written, "i"), rule=w["rule"]))
    _checks(c, steps, written, nodes, nid, t)
    return nodes


def _checks(c: dict[str, Any], steps: list[dict[str, Any]], start: int | None, nodes: list[dict[str, Any]],
            nid: Any, t: dict[str, Any]) -> None:  # fmt: skip
    """flow.ts checks(): the rounds in the order they ran. 预检 only reports; 预检修改 shows only
    when it found something; 正式校验 deletes what still fails. English rounds keep the count."""
    k = t["check"]
    prev, pre, self_checks = start, None, 0
    for s in steps:
        d = [
            {"title": x["title"], "why": t["reasons"](x.get("reasons") or []) or None}
            for x in s.get("dropped") or []
        ]
        flat = None if d else k["passed"]
        at = hm(s.get("at"))
        step = s["step"]
        if step == "self_check":
            n = None if prev is None else prev - len(d)
            nodes.append(_node(nid(), k["self"]["again"] if self_checks else k["self"]["name"], at=at,
                               num=None if n is None else t["count"](prev, n, "i"), rule=k["self"]["rule"],
                               cuts=[{"label": k["self"]["cut"](len(d)), "items": d}] if d else [], flat=flat))  # fmt: skip
            self_checks += 1
            prev = n
        elif step == "precheck":
            pre = s
            nodes.append(_node(nid(), k["pre"]["name"], at=at, num=t["count"](None, s["fed"], "i"), rule=k["pre"]["rule"],
                               cuts=[{"label": k["pre"]["cut"](len(d)), "items": d}] if d else [], flat=flat))  # fmt: skip
            prev = s["fed"]
        elif step == "final":
            if pre and pre.get("dropped") and c["recorded"]:
                nodes.append(
                    _node(nid(), k["fix"]["name"], num=t["count"](prev, s["fed"], "i"), rule=k["fix"]["rule"])
                )
            kept = s["kept"] if s.get("kept") is not None else s["fed"] - len(d)
            nodes.append(_node(nid(), k["final"]["name"], at=at, num=t["count"](s["fed"], kept, "i"),
                               rule=k["final"]["rule"],
                               cuts=[{"label": k["final"]["cut"](len(d)), "items": d}] if d else [], flat=flat))  # fmt: skip
            prev = kept
        elif step in ("highlights", "en_highlights") and nodes:
            # the same draft checked again once its 日报简介 was rewritten from the titles
            last = nodes[-1]
            kept = s["kept"] if s.get("kept") is not None else s["fed"] - len(d)
            last["num"] = t["count"](s["fed"], kept, "i")
            last["rule"] = (last["rule"] or "") + f"<br>{k['highlights']}"
            cut = k["en"]["cut"] if step == "en_highlights" else k["final"]["cut"]
            last["cuts"] = [{"label": cut(len(d)), "items": d}] if d else []
            last["flat"] = flat
            if step == "highlights":
                prev = kept
        elif step == "en":
            kept = s["kept"] if s.get("kept") is not None else s["fed"] - len(d)
            nodes.append(_node(nid(), k["en"]["name"], at=at, num=t["count"](s["fed"], kept, "i"), rule=k["en"]["rule"],
                               cuts=[{"label": k["en"]["cut"](len(d)), "items": d}] if d else [], flat=flat))  # fmt: skip


def _matrix(p: dict[str, Any], c: dict[str, Any] | None, label: str, t: dict[str, Any]) -> dict[str, Any]:
    m = t["matrix"]
    tests = [("dropped", m["dropped"], lambda r: r["dropped"]), ("high", m["high"], lambda r: r["high_unpicked"]),
             ("all", m["all"], lambda r: True)]  # fmt: skip

    def sort_key(r: dict[str, Any]) -> tuple[int, int]:
        cs = list(r["cells"].values())
        return (-sum(x["state"] == "published" for x in cs), -max([0, *(x["total"] or 0 for x in cs)]))

    rows = []
    for r in sorted(p["rows"], key=sort_key):
        cell = r["cells"].get(c["id"]) if c else None
        details = []
        if cell:
            step = t["step_label"](cell["step"]) if cell["step"] else None
            head = m["head"](label, m["state"][cell["state"]], step, t["reasons"](cell["reasons"]))
            details.append({"head": head, "scores": cell["score"]})
        rows.append({
            "title": r["title"], "url": r["url"], "source": r["source"],
            "filters": [key for key, _, test in tests if test(r)],
            "mark": {"state": cell["state"], "total": cell["total"]} if cell else None,
            "details": details,
        })  # fmt: skip
    return {
        "filters": [{"key": key, "label": lab, "count": sum(1 for r in p["rows"] if test(r)), "on": key == tests[0][0]}
                    for key, lab, test in tests],
        "rows": rows,
    }  # fmt: skip


def model_logo(model: str | None) -> str | None:
    word = re.split(r"[-/:._\s]", (model or "").split("/")[-1].lower())[0]
    host = MODEL_HOSTS.get(word)
    return f"https://www.google.com/s2/favicons?domain={host}&sz=64" if host else None


# ---------------------------------------------------------------------------------------------
# ProcessPage.astro, FlowStep.astro and CutBox.astro.

EXPAND_ICON = '<svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M7 1h4v4M5 11H1V7M11 1 7.5 4.5M1 11l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" /></svg>'
COLLAPSE_ICON = '<svg viewBox="0 0 12 12" width="12" height="12" aria-hidden="true"><path d="M2.5 7.5 6 4l3.5 3.5" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" /></svg>'
PIP, PIP_ON = "<i></i>", '<i class="on"></i>'
CLOSE_ICON = '<svg viewBox="0 0 12 12" width="14" height="14" aria-hidden="true"><path d="M2 2l8 8M10 2l-8 8" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"></path></svg>'


def _logo16(initial: str, logo: str | None) -> str:
    img = f'<img data-logo src="{_e(logo)}" alt="" referrerpolicy="no-referrer" />' if logo else ""
    return f'<span class="logo16">{_e(initial)}{img}</span>'


def _cut_box(cut: dict[str, Any], pg: dict[str, Any]) -> str:
    items = cut.get("items") or []
    if not items:
        return f'<p class="cut flat">{_e(cut["label"])}</p>'
    scroll = len(items) > FULL
    head = ""
    if scroll:
        counts: dict[str, int] = {}
        for i in items:
            counts[i.get("group") or ""] = counts.get(i.get("group") or "", 0) + 1
        chips = ""
        if cut.get("groups"):
            chips = (
                f'<div class="chips" role="group" aria-label="{_e(pg["group_by"](cut["groups"]))}">'
                f'<button class="g" aria-pressed="true" data-g="">{_e(pg["all"](len(items)))}</button>'
                + "".join(
                    f'<button class="g" aria-pressed="false" data-g="{_e(g)}">{_e(g)} {n}</button>'
                    for g, n in sorted(counts.items(), key=lambda x: -x[1])
                )
                + "</div>"
            )
        head = (
            f'<button class="bx-x" aria-haspopup="dialog" aria-label="{_e(pg["expand_all"](len(items)))}">'
            f'<span>{_e(pg["expand"])}</span>{EXPAND_ICON}</button><div class="bx-h">'
            f'<input class="bx-q" type="search" placeholder="{_e(pg["search"])}" aria-label="{_e(pg["search_label"])}" />'
            f"{chips}</div>"
        )
    rows = []
    for i in items:
        src = f'<span class="s">{_e(i["source"])}</span>' if i.get("source") else ""
        why = ""
        if i.get("why"):
            why = (f'<a class="why" href="{_e(i["href"])}">{_e(i["why"])}</a>' if i.get("href")
                   else f'<span class="why">{_e(i["why"])}</span>')  # fmt: skip
        rows.append(
            f'<li data-g="{_e(i.get("group") or "")}">{src}<span class="t">{_e(i["title"])}</span>{why}</li>'
        )
    note = f'<p class="bx-n">{_e(cut["note"])}</p>' if cut.get("note") else ""
    none = f'<p class="bx-none" hidden>{_e(pg["none"])}</p>' if scroll else ""
    return (
        f'<button class="cut" aria-expanded="false"><span>{_e(cut["label"])}</span><span class="chev" aria-hidden="true">›</span></button>'
        f'<div class="fold"><div><div class="bx{" scroll" if scroll else ""}">{head}{note}<ul class="list">{"".join(rows)}</ul>'
        f'{none}<div class="bx-f"><button class="bx-up"><span>{_e(pg["collapse"])}</span>{COLLAPSE_ICON}</button></div>'
        "</div></div></div>"
    )


def _step(node: dict[str, Any], pg: dict[str, Any], lane: str | None = None) -> str:
    cls = "node" + (" unrec" if node["unrecorded"] else "")
    at = f'<span class="at">{_e(node["at"])}</span>' if node["at"] else ""
    num = f'<p class="num">{_e(node["num"])}</p>' if node["num"] else ""
    rule = f'<p class="rule">{node["rule"]}</p>' if node["rule"] else ""
    flat = f'<p class="cut flat">{_e(node["flat"])}</p>' if node["flat"] else ""
    data = f' data-lane="{lane}"' if lane else ""
    cuts = "".join(_cut_box(c, pg) for c in node["cuts"])
    return f'<div class="{cls}" id="{node["id"]}"{data}><p class="nm"><span>{_e(node["name"])}</span>{at}</p>{num}{rule}{cuts}{flat}</div>'


def to_process_html(
    p: dict[str, Any],
    lang: str,
    key: str = "",
    *,
    pages: dict[str, tuple[str, str]],
    process_days: set[str],
    editions: dict[str, tuple[str, int]],
    sources: str | None = None,
) -> str:
    """One issue's 生成过程 page. p: daily.process.issue_process(); pages and process_days: the
    issues of this edition for the timeline (render_doc.rail); editions: each edition's language
    and how many items it published, by key ("" or ".en", render_doc.edition_file); sources: the sources page from this page."""
    t = COPY[lang]
    pg = t["page"]
    day = p["date"]
    channel = next((c for c in p["channels"] if c["id"] == ROUTE), None)
    label = model_name(channel["model"]) if channel and channel["model"] else "Agent"
    initial = label[:1]
    logo = model_logo(channel["model"] if channel else None)

    def issue_href(d: str) -> str | None:
        return f"../{pages[d][0]}" if d in pages else None

    source, spine = _spine(p, t, issue_href)
    source_link = (
        f'<a class="tl" href="{_e(sources)}">{_e(pg["sources"])}<span class="arr">↗</span></a>'
        if sources
        else f"<span>{_e(pg['sources'])}</span>"
    )
    lanes = ""
    if channel:
        nodes = _lane(channel, p, t)
        lanes = (
            f'<div class="lanes"><div class="lane" data-lane="main"><div class="lane-h" id="h-{ROUTE}">'
            f'{_logo16(initial, logo)}<span class="mdl">{_e(label)}</span></div>'
            + "".join(_step(n, pg, "main") for n in nodes)
            + "</div></div>"
        )
    fallback = p["main"] == "fallback" or not channel
    pub = t["publish"]
    ends = "".join(
        f'<a class="node end" id="end-{ed}" href="{edition_file("digest", ek)}"{"" if ed == lang else f" hreflang={ed!r}"}>'
        f'<span class="face"><span class="et">{_logo16(t["ends"]["initial"][ed], None)}'
        f"{_e(t['ends']['fallback'] if fallback else t['ends'][ed])}</span>"
        f'<span class="es">{_e(t["ends"]["sub"](n))}</span></span></a>'
        for ek, (ed, n) in editions.items()
    )
    mx = _matrix(p, channel, label, t)
    first = next(f["key"] for f in mx["filters"] if f["on"])
    seg = "".join(
        f'<button data-f="{f["key"]}" aria-pressed="{"true" if f["on"] else "false"}">{_e(f["label"])} '
        f'<span class="c">{f["count"]}</span></button>'
        for f in mx["filters"]
    )
    body_rows = []
    for r in mx["rows"]:
        m = r["mark"]
        mark = (
            f'<td><span class="mk {m["state"]}" title="{_e(pg["legend"][["published", "dropped", "unpicked"].index(m["state"])])}">'
            f"{m['total'] if m['total'] is not None else '·'}</span></td>"
            if m
            else '<td class="na">—</td>'
        )
        details = ""
        for d in r["details"]:
            if d["scores"]:
                scs = "".join(
                    f'<span class="sc"><span>{_e(pg["dims"][i])}</span><span class="pips">'
                    + "".join(PIP_ON if j < v else PIP for j in range(SCORE_MAX[i]))
                    + "</span></span>"
                    for i, v in enumerate(d["scores"])
                )
            else:
                scs = f'<span class="note">{_e(pg["unscored"])}</span>'
            details += f'<div class="dc"><p class="dh">{_logo16(initial, logo)}{_e(d["head"])}</p><div class="scs">{scs}</div></div>'
        hidden = "" if first in r["filters"] else " hidden"
        body_rows.append(
            f'<tbody class="r" data-f="{" ".join(r["filters"])}"{hidden}><tr class="row" tabindex="0" aria-expanded="false">'
            f'<th><span class="t">{_e(r["title"])}</span><span class="s">{_e(r["source"])}</span></th>{mark}<td class="chev">›</td></tr>'
            f'<tr class="dt"><td colspan="3"><div class="fold"><div><a class="url" href="{_e(r["url"])}" target="_blank" rel="noopener">'
            f'{_e(r["url"])}</a><div class="dcs">{details}</div></div></div></td></tr></tbody>'
        )
    lg = pg["legend"]
    title = f"{day} · {pg['title']} · {LABELS[lang]['name']}"
    other = next((k for k in editions if k != key), None)
    html = f"""{wordmark(lang, "../" + pages[max(pages)][0], day)}
{rail(day, lang, pages, sources=sources, process_days=process_days, process=True, key=key)}
<main id="main" class="process wide"><h1 class="sr-only">{_e(day)} · {_e(pg["title"])}</h1>
<div class="sec-h drop"><h2>{_e(pg["title"])}</h2></div>
<div class="flow" id="flow" style="--n:1"><svg class="wires" id="wires" aria-hidden="true"></svg>
<div class="node source" id="src"><p class="nm">{source_link}</p><p class="num">{_e(source["num"])}</p>{"".join(_cut_box(c, pg) for c in source["cuts"])}</div>
{"".join(_step(n, pg) for n in spine)}
{lanes}
<div class="node" id="adopt"><p class="nm"><span>{_e(pub["name"])}</span></p><p class="rule">{_e(pub["none"] if fallback else pub["rule"])}</p></div>
<div class="ends" style="--n:{max(1, len(editions))}">{ends}</div>
</div>
<section class="mx" id="mx" style="--n:1"><div class="mx-h"><h3>{_e(pg["table"])}</h3>
<div class="seg" role="group" aria-label="{_e(pg["filter_label"])}">{seg}</div></div>
<p class="legend"><span class="mk published">7</span> {_e(lg[0])} <span class="mk dropped">7</span> {_e(lg[1])} <span class="mk unpicked">7</span> {_e(lg[2])}{_e(lg[3])}</p>
<table><thead><tr><th></th><th class="ch">{_logo16(initial, logo)}<span>{_e(label)}</span></th><th></th></tr></thead>
{"".join(body_rows)}</table></section>
<dialog class="dlg" id="dlg" aria-labelledby="dlg-t"><div class="bx dlg-bx"><div class="dlg-top"><p class="dlg-t" id="dlg-t"></p>
<button class="dlg-c" aria-label="{_e(pg["close"])}">{CLOSE_ICON}</button></div><div class="bx-h"></div><p class="bx-n" hidden></p>
<ul class="list"></ul><p class="bx-none" hidden>{_e(pg["none"])}</p></div></dialog>
</main>
{footer(pg["description"](day), wide=True)}
{tools(lang, edition_file("process", key), current=True)}
{lang_switch(lang, edition_file("process", other) if other is not None else None)}"""
    return page(lang, title, pg["description"](day), html, ("controls.js", "press.js", "process.js"))
