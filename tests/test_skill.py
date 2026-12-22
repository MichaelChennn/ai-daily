"""skills/build.py: the standalone ai-daily-digest skill, with the files it copies in."""

import ast
import json
import re
import subprocess
import sys
import zipfile

import pytest
import yaml

sys.path.insert(0, "skills")
import build  # noqa: E402


@pytest.fixture(scope="module")
def skill(tmp_path_factory):
    return build.build(tmp_path_factory.mktemp("out") / build.NAME)


def run(skill, *args, cwd):
    # -I: no PYTHONPATH and no cwd on sys.path, so a module the build forgot fails to import here
    return subprocess.run(
        [sys.executable, "-I", str(skill / "scripts" / "ai_daily.py"), *args],
        cwd=cwd, capture_output=True, text=True,
    )  # fmt: skip


def test_every_command_imports(skill, tmp_path):
    for command in ("fetch", "list", "page", "trace", "validate", "render"):
        result = run(skill, command, "--help", cwd=tmp_path)
        assert result.returncode == 0, result.stderr


def test_render_writes_markdown_and_a_page_like_the_website(skill, tmp_path):
    item = {
        "section": "headline", "title": "Lab ships <Model-2>", "summary": "What it is.",
        "sources": [{"url": "https://example.com/post", "title": "Example"}],
    }  # fmt: skip
    for day in ("2026-12-05", "2026-12-07"):
        folder = tmp_path / "ai-daily" / day
        folder.mkdir(parents=True)
        digest = {"date": day, "lang": "en", "mode": "full", "highlights": ["One."], "items": [item]}
        (folder / "digest.json").write_text(json.dumps(digest), encoding="utf-8")
    candidates = {"date": "2026-12-07", "candidates": [], "sources": [], "stats": {"raw": 3, "candidates": 3}}
    (folder / "candidates.json").write_text(json.dumps(candidates), encoding="utf-8")

    result = run(skill, "render", "--date", "2026-12-07", cwd=tmp_path)

    assert result.returncode == 0, result.stderr
    folder = tmp_path / "ai-daily" / "2026-12-07"
    assert "## 🔥 Headlines" in (folder / "digest.md").read_text(encoding="utf-8")
    page = (folder / "digest.html").read_text(encoding="utf-8")
    assert "Lab ships &lt;Model-2&gt;" in page
    assert '<article class="stack-card sticky"' in page and "<h2>Headlines</h2>" in page
    # the website's styles and scripts are inline, without the npm font imports
    assert "--f-title" in page and "#ticksInner" in page and "@fontsource" not in page
    # the timeline: the earlier issue is a link, the day between has no issue
    assert 'href="../2026-12-05/digest.html"' in page
    assert '<span class="tick empty" data-iso="2026-12-06"' in page
    # the other two views: the sources under the timeline, how it was made behind the ⓘ
    assert 'href="../sources.html"' in page and 'href="process.html"' in page
    process = (folder / "process.html").read_text(encoding="utf-8")
    assert '<div class="flow" id="flow"' in process and "How it was made" in process
    assert 'href="digest.html"' in process  # the edition it published
    sources = (tmp_path / "ai-daily" / "sources.html").read_text(encoding="utf-8")
    assert '<article class="src drop' in sources and 'href="2026-12-07/digest.html"' in sources


def test_list_backfill_shows_the_leftovers_fetch_wrote(skill, tmp_path):
    folder = tmp_path / "ai-daily" / "2026-12-07"
    folder.mkdir(parents=True)
    leftover = {
        "id": "c9", "kind": "blog", "tier": 1, "source": "lab", "title": "Lab ships Model-2",
        "summary": "What it is.", "backfill": {"date": "2026-12-05", "score": [2, 2, 1], "why": "new"},
    }  # fmt: skip
    candidates = {"date": "2026-12-07", "candidates": [], "backfill": [leftover]}
    (folder / "candidates.json").write_text(json.dumps(candidates), encoding="utf-8")

    result = run(skill, "list", "--date", "2026-12-07", "--backfill", cwd=tmp_path)

    assert result.returncode == 0, result.stderr
    assert "1 leftovers" in result.stdout and "Lab ships Model-2" in result.stdout
    assert "2026-12-05 score 5" in result.stdout


def test_the_skill_never_imports_the_repo_deploy_package():
    """deploy/ is the repo's daily run and is not in the zip: the skill imports nothing from it (#88)."""
    found = []
    for path in build.SKILL.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            names = [a.name for a in node.names] if isinstance(node, ast.Import) else []
            if isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module]
            found += [f"{path}: {n}" for n in names if n == "deploy" or n.startswith("deploy.")]
    assert not found


def test_skill_md_has_a_version_agensi_accepts():
    # skill-release reads it for the tag; Agensi takes numbers and dots only
    text = (build.SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert re.search(r"^version: \d+(\.\d+)+$", text.split("---")[1], re.M)


def test_committed_copy_is_up_to_date():
    # npx skills add copies skills/ai-daily-digest/ out of the repo as it is (#79)
    assert build.stale() == [], "skills/ai-daily-digest/ is out of date: run uv run python skills/build.py"


EDITOR = build.ROOT / ".claude" / "skills" / "daily-editor" / "SKILL.md"


def frontmatter(path):
    return yaml.safe_load(path.read_text(encoding="utf-8").split("---")[1])


@pytest.mark.parametrize("path", [build.SKILL / "SKILL.md", EDITOR])
def test_frontmatter_is_strict_yaml(path):
    # npx skills skips a SKILL.md whose frontmatter a strict parser rejects, e.g. an unquoted ": "
    meta = frontmatter(path)
    assert isinstance(meta["name"], str) and isinstance(meta["description"], str)


def test_only_ai_daily_digest_is_public():
    # daily-editor runs only in this repo: internal hides it from npx skills
    assert frontmatter(EDITOR)["metadata"]["internal"] is True


def test_build_refuses_to_replace_another_folder(tmp_path):
    (tmp_path / "SKILL.md").write_text("---\nname: something-else\n---\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        build.build(tmp_path)


def test_zip_has_one_top_folder_with_skill_md(skill, tmp_path):
    names = zipfile.ZipFile(build.make_zip(skill, tmp_path / "skill.zip")).namelist()
    assert f"{build.NAME}/SKILL.md" in names
    assert all(n.startswith(f"{build.NAME}/") for n in names)
    assert not any("__pycache__" in n for n in names)
