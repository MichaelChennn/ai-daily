"""The skill's render: finding Node, installing once, and putting the built pages in the data folder."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest

import local_site
from daily import export
from tests.test_digest import CANDIDATES, DATE, _digest

LOCAL_MJS = Path("web/local.mjs").resolve()


@pytest.fixture
def commands(monkeypatch):
    """Pretend these commands are installed, with these `node --version` answers."""

    def install(node=None, uv=None, npm=True):
        found = {"node": node, "npm": node and npm, "uv": uv}
        monkeypatch.setattr(local_site.shutil, "which", lambda name: name if found.get(name) else None)

        def fake_run(command, **_):
            version = uv if command[0] == "uv" else node
            return subprocess.CompletedProcess(command, 0, stdout=f"{version}\n")

        monkeypatch.setattr(local_site.subprocess, "run", fake_run)

    return install


def test_a_new_enough_system_node_comes_first(commands):
    commands(node="v24.1.0", uv="v24.19.0")
    assert local_site.find_node() == local_site.Node(("node",), ("npm",))


@pytest.mark.parametrize("system", [{}, {"node": "v20.9.0"}, {"node": "v24.1.0", "npm": False}])
def test_uv_fetches_node_when_the_system_has_none_that_works(commands, system):
    commands(**system, uv="v24.19.0")
    found = local_site.find_node()
    assert found.npm == ("uv", "tool", "run", "--from", local_site.NODE_WHEEL, "npm")
    assert found.node[-1] == "node"


def test_no_node_and_no_uv(commands):
    commands(node="v20.9.0")
    assert local_site.find_node() is None


def test_install_runs_npm_once_per_lockfile(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path))
    calls = []

    def npm(command, cwd, what, env=None):
        calls.append(what)
        (cwd / "node_modules").mkdir()

    monkeypatch.setattr(local_site, "_run", npm)
    old = tmp_path / "ai-daily-digest" / "web-0123456789ab"
    old.mkdir(parents=True)
    first = local_site.install(local_site.Node(("node",), ("npm",)))
    assert local_site.install(local_site.Node(("node",), ("npm",))) == first
    assert calls == ["npm ci"] and (first / "node_modules").is_dir()
    assert not old.exists()  # an earlier version's packages


def test_a_failed_install_is_not_kept(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path))

    def fail(*_args, **_kwargs):
        raise local_site.BuildError("npm ci failed")

    monkeypatch.setattr(local_site, "_run", fail)
    with pytest.raises(local_site.BuildError):
        local_site.install(local_site.Node(("node",), ("npm",)))
    assert list((tmp_path / "ai-daily-digest").iterdir()) == []


def _built(folder, *names):
    shutil.rmtree(folder, ignore_errors=True)
    for name in names:
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text("page")
    return folder


def test_publish_deletes_only_what_an_earlier_build_wrote(tmp_path):
    data = tmp_path / "ai-daily"
    issue = data / DATE
    issue.mkdir(parents=True)
    (issue / "digest.json").write_text("{}")
    (issue / "digest.html").write_text("an older version's page")
    local_site.publish(_built(tmp_path / "dist", "index.html", f"{DATE}/index.html", "_astro/a.css"), data)
    local_site.publish(_built(tmp_path / "dist", "index.html", "_astro/b.css"), data)

    assert sorted(p.name for p in issue.iterdir()) == ["digest.html", "digest.json"]
    assert [p.name for p in (data / "_astro").iterdir()] == ["b.css"]


def test_publish_never_deletes_outside_the_data_folder(tmp_path):
    data = tmp_path / "ai-daily"
    data.mkdir()
    (tmp_path / "mine.txt").write_text("keep")
    (data / local_site.MANIFEST).write_text(json.dumps(["../mine.txt"]))
    local_site.publish(_built(tmp_path / "dist", "index.html"), data)
    assert (tmp_path / "mine.txt").exists()


@pytest.mark.parametrize(
    ("lang", "with_en", "expected"),
    [("en", False, {"en"}), ("zh", False, {"zh"}), ("zh", True, {"zh", "en"})],
)
def test_export_local_keeps_to_the_languages_written(tmp_path, lang, with_en, expected):
    folder = tmp_path / "ai-daily" / DATE
    folder.mkdir(parents=True)
    (folder / "candidates.json").write_text(json.dumps(CANDIDATES))
    (folder / "digest.json").write_text(json.dumps(_digest(lang=lang)))
    if with_en:
        (folder / "digest.en.json").write_text(json.dumps(_digest(lang="en")))
    out = tmp_path / "web-data"
    export.export_local(out, tmp_path / "ai-daily", [])

    files = {"zh": out / "issues" / f"{DATE}.json", "en": out / "en" / "issues" / f"{DATE}.json"}
    assert {name for name, path in files.items() if path.exists()} == expected
    for name in expected:
        page = json.loads(files[name].read_text())
        assert page["notice"] is None and page["sections"][0]["items"][0]["summary"]
    assert (out / "process" / f"{DATE}.json").exists()


@pytest.mark.skipif(not shutil.which("node"), reason="needs node")
def test_links_become_relative_and_name_their_file():
    script = f"""
    import {{ relativeHtml, relativeCss }} from {json.dumps(LOCAL_MJS.as_uri())}
    const html = '<a href="/"></a><a href="/en/2026-12-07/#x"></a><a href="//cdn/x"></a><a href="#mx"></a><link href="/_astro/a.css"><html data-other-href="/2026-12-07/process/">'
    console.log(JSON.stringify([relativeHtml(html, "2026-12-07/process/index.html"), relativeCss("a{{src:url(/_astro/f.woff2)}}b{{src:url(data:x)}}", "_astro/a.css")]))
    """
    result = subprocess.run(
        ["node", "--input-type=module", "-e", script], capture_output=True, text=True, check=True
    )
    html, css = json.loads(result.stdout)
    assert html == (
        '<a href="../../index.html"></a><a href="../../en/2026-12-07/index.html#x"></a><a href="//cdn/x"></a>'
        '<a href="#mx"></a><link href="../../_astro/a.css"><html data-other-href="index.html">'
    )
    assert css == "a{src:url(f.woff2)}b{src:url(data:x)}"
