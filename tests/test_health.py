"""Failing sources are paused and tried again; the report and what counts as a new alert."""

import json
from datetime import date, timedelta

from daily import health, pipeline, trace
from tests.conftest import mock_client, source
from tests.test_fetchers import RSS

DAY = date(2026, 10, 20)


def _issue(data_dir, day, statuses, items=12, api_failure=None):
    folder = data_dir / day.isoformat()
    folder.mkdir()
    sources = [
        {"id": k, "status": v, "count": 0, "error": None if v == "ok" else "404"} for k, v in statuses.items()
    ]
    (folder / "candidates.json").write_text(
        json.dumps({"date": str(day), "candidates": [], "sources": sources})
    )
    main = {"date": str(day), "mode": "full", "channel": "claude", "items": [{"title": "x"}] * items}
    (folder / "digest.json").write_text(json.dumps(main))
    record = trace.new(str(day), "api", "nvidia:minimaxai/minimax-m3.1-flash")
    record["failure"] = api_failure
    trace.save(folder / "trace.api.minimax.json", record)


def _run(data_dir, statuses, last=DAY):
    """One issue a day up to `last`, the source `s` with these statuses, oldest first."""
    for i, status in enumerate(reversed(statuses)):
        _issue(data_dir, last - timedelta(days=i), {"s": status, "fine": "ok"})


def test_a_source_is_paused_after_seven_failures_in_a_row(tmp_path):
    _run(tmp_path, ["ok"] + ["error"] * 6)
    assert health.to_pause(tmp_path, DAY + timedelta(days=1)) == {}
    _issue(tmp_path, DAY + timedelta(days=1), {"s": "error", "fine": "ok"})
    paused = health.to_pause(tmp_path, DAY + timedelta(days=2))
    assert list(paused) == ["s"] and "404" in paused["s"]


def test_a_success_ends_the_streak(tmp_path):
    _run(tmp_path, ["error"] * 6 + ["ok"] + ["error"] * 6)
    assert health.to_pause(tmp_path, DAY + timedelta(days=1)) == {}


def test_a_paused_source_is_tried_every_seven_days(tmp_path):
    _run(tmp_path, ["error"] * 7 + ["paused"] * 5)
    assert list(health.to_pause(tmp_path, DAY + timedelta(days=1))) == ["s"]
    _issue(tmp_path, DAY + timedelta(days=1), {"s": "paused"})
    assert health.to_pause(tmp_path, DAY + timedelta(days=2)) == {}  # seven days after the last try
    _issue(tmp_path, DAY + timedelta(days=2), {"s": "error"})
    assert list(health.to_pause(tmp_path, DAY + timedelta(days=3))) == ["s"]  # failed again: at once


async def test_a_paused_source_is_reported_but_not_fetched(window):
    sources = [
        source("rss", id_="openai-news", url="https://openai.com/news/rss.xml"),
        source("rss", id_="dead", url="https://dead.example/feed"),
    ]
    async with mock_client({"openai.com/news/rss.xml": RSS}) as client:
        _, reports = await pipeline.fetch_all(sources, window, client, {"dead": "paused: 404"})
    assert {r.id: r.status for r in reports} == {"openai-news": "ok", "dead": "paused"}


def test_only_new_problems_are_alerts(tmp_path):
    _run(tmp_path, ["ok", "error", "error", "error"])
    assert [m for m in health.new_alerts(tmp_path, DAY) if "`s`" in m]  # the third failure
    _issue(tmp_path, DAY + timedelta(days=1), {"s": "error"})
    assert health.new_alerts(tmp_path, DAY + timedelta(days=1)) == []  # still failing, already said
    _issue(tmp_path, DAY + timedelta(days=2), {"s": "paused"}, items=6)
    new = health.new_alerts(tmp_path, DAY + timedelta(days=2))
    assert len(new) == 2 and "只有 6 条" in new[0] and "自动停抓" in new[1]


def test_the_api_route_failing_for_three_days_is_an_alert(tmp_path):
    for i in range(3):
        failure = {"step": "pick", "error": "HTTP 504"}
        _issue(tmp_path, DAY - timedelta(days=i), {"s": "ok"}, api_failure=failure)
    (message,) = health.new_alerts(tmp_path, DAY)
    assert "连续失败 3 期" in message and "504" in message


def test_the_report_covers_a_day_without_an_issue(tmp_path):
    assert "没有日报" in health.report(tmp_path, DAY)
    _run(tmp_path, ["ok"])
    text = health.report(tmp_path, DAY)
    assert "没有需要处理的问题" in text and f"| {DAY} | 0 | 0 | 12 | 0 |" in text
