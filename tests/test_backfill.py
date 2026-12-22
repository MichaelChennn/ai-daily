"""补位: the leftovers fetch finds, and how an item written from one is marked."""

import copy
import json
from datetime import date

from daily import backfill, dedup, digest, process, render, trace
from daily.export import _item
from deploy import cli
from tests.test_digest import CANDIDATES, DATE, _candidate, _digest

TODAY = date(2026, 10, 20)


def _issue(data_dir, day, candidates, scores=None, items=()):
    folder = data_dir / day
    folder.mkdir()
    (folder / "candidates.json").write_text(json.dumps({"date": day, "candidates": candidates}))
    if scores is not None:
        record = trace.new(day, "claude")
        record["scores"], record["why"] = scores, {"c_old": "值得一写"}
        trace.save(folder / "trace.claude.json", record)
    if items:
        (folder / "digest.json").write_text(json.dumps({"date": day, "mode": "full", "items": list(items)}))


def _old(id_, title, url):
    return _candidate(id_, "blog", title, url)


def _leftovers(data_dir, today=()):
    return backfill.leftovers(data_dir, TODAY, list(today), dedup.load_history(data_dir, TODAY))


def test_leftovers_are_high_scoring_and_never_published_or_reported(tmp_path):
    candidates = [
        _old("c_old", "Orbit agents framework", "https://a.example/orbit"),
        _old("c_best", "Quasar database engine", "https://a.example/quasar"),
        _old("c_low", "Minor patch notes", "https://a.example/patch"),
        _old("c_out", "Published thing", "https://a.example/published"),
        _old("c_same", "Acme Falcon 7 weights", "https://a.example/falcon-weights"),
        _old("c_today", "Seen again today", "https://a.example/today"),
    ]
    scores = {"c_old": [2, 1, 2], "c_best": [3, 3, 2], "c_low": [1, 1, 2], "c_out": [3, 3, 2]}
    scores |= {"c_same": [2, 2, 2], "c_today": [2, 2, 2]}
    _issue(tmp_path, "2026-10-15", candidates, scores)
    items = [
        {"title": "已发布", "sources": [{"url": "https://a.example/published"}]},
        {"title": "Acme 发布 Falcon 7", "sources": [{"url": "https://acme.example/falcon"}]},
    ]
    _issue(tmp_path, "2026-10-18", [], items=items)
    found = _leftovers(tmp_path, [candidates[-1]])
    assert [c["id"] for c in found] == ["c_best", "c_old"]
    assert found[1]["backfill"] == {"date": "2026-10-15", "score": [2, 1, 2], "why": "值得一写"}


def test_leftovers_go_back_seven_days_and_need_scores(tmp_path):
    _issue(tmp_path, "2026-10-12", [_old("c_a", "Too old", "https://a.example/a")], {"c_a": [3, 3, 2]})
    _issue(tmp_path, "2026-10-13", [_old("c_b", "Just inside", "https://a.example/b")], {"c_b": [3, 3, 2]})
    _issue(tmp_path, "2026-10-14", [_old("c_c", "Never scored", "https://a.example/c")])
    assert [c["id"] for c in _leftovers(tmp_path)] == ["c_b"]


def _with_leftover():
    candidates = copy.deepcopy(CANDIDATES)
    old = _candidate("c_old", "blog", "Orbit framework", "https://a.example/orbit", "Orbit runs agents.")
    candidates["backfill"] = [
        {**old, "backfill": {"date": "2026-10-16", "score": [2, 1, 2], "why": "新框架"}}
    ]
    data = _digest()
    data["items"].append(
        {"section": "brief", "title": "Orbit 框架", "summary": "Orbit 可以运行 agent。", "tags": [],
         "sources": [{"candidate_id": "c_old"}]}
    )  # fmt: skip
    return data, candidates


def test_validate_dates_a_leftover_and_only_keeps_the_low_score_mark():
    data, candidates = _with_leftover()
    data["items"][0]["backfill"] = "nonsense"
    data["items"][1]["backfill"] = digest.LOW_SCORE
    assert digest.validate(data, candidates).ok
    assert [i.get("backfill") for i in data["items"]] == [None, "low_score", None, None, "2026-10-16"]
    by_id = digest.by_id(candidates)
    assert _item(data["items"][4], "brief", by_id)["backfill"] == "补充 · 10-16"
    assert _item(data["items"][4], "brief", by_id, "en")["backfill"] == "Extra · 10-16"
    assert _item(data["items"][1], "tool", by_id)["backfill"] == "补充"
    assert _item(data["items"][0], "headline", by_id)["backfill"] is None
    assert "（补充 · 10-16）" in render.to_markdown(data, candidates)


def test_the_process_page_shows_the_leftovers_that_were_used(tmp_path):
    data, candidates = _with_leftover()
    unused = {**candidates["backfill"][0], "id": "c_unused", "url": "https://a.example/unused"}
    candidates["backfill"].append(unused)
    folder = tmp_path / DATE
    folder.mkdir()
    (folder / "digest.json").write_text(json.dumps(data))
    rows = {r["id"]: r for r in process.issue_process(folder, candidates, {})["rows"]}
    assert "c_unused" not in rows and rows["c_gpt"]["backfill"] is None
    assert rows["c_old"]["backfill"] == "2026-10-16"
    assert not rows["c_old"]["high_unpicked"]
    cell = rows["c_old"]["cells"]["claude"]
    assert (cell["state"], cell["total"], cell["why"]) == ("published", 5, "新框架")


def test_list_backfill(tmp_path, capsys):
    _, candidates = _with_leftover()
    (tmp_path / DATE).mkdir()
    (tmp_path / DATE / "candidates.json").write_text(json.dumps(candidates))
    assert cli.main(["list", "--backfill", "--date", DATE, "--data-dir", str(tmp_path)]) == 0
    out = capsys.readouterr().out
    assert "1 leftovers" in out and "2026-10-16 score 5" in out and "c_gpt" not in out
