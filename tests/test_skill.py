"""skills/build.py: the standalone ai-daily-digest skill, with the files it copies in."""

import ast
import json
import re
import subprocess
import sys
import zipfile

import pytest
import yaml

from daily.digest import validate
from tests.test_digest import CANDIDATES, DATE, _digest

sys.path.insert(0, "skills")
import build  # noqa: E402


@pytest.fixture(scope="module")
def skill(tmp_path_factory):
    return build.build(tmp_path_factory.mktemp("out") / build.NAME)


def run(skill, *args, cwd, env=None):
    # -I: no PYTHONPATH and no cwd on sys.path, so a module the build forgot fails to import here
    return subprocess.run(
        [sys.executable, "-I", str(skill / "scripts" / "ai_daily.py"), *args],
        cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip


def test_every_command_imports(skill, tmp_path):
    for command in ("fetch", "list", "page", "trace", "validate", "render"):
        result = run(skill, command, "--help", cwd=tmp_path)
        assert result.returncode == 0, result.stderr


def write_issue(folder, digest):
    validate(digest, CANDIDATES)  # fills in the sources' urls, as the validate step does
    folder.mkdir(parents=True)
    (folder / "digest.json").write_text(json.dumps(digest), encoding="utf-8")
    (folder / "candidates.json").write_text(json.dumps({**CANDIDATES, "date": folder.name}), encoding="utf-8")


def test_render_without_node_writes_markdown_and_says_how_to_get_the_pages(skill, tmp_path):
    write_issue(tmp_path / "ai-daily" / DATE, _digest(lang="en"))

    result = run(skill, "render", "--date", DATE, cwd=tmp_path, env={"PATH": str(tmp_path)})

    assert result.returncode == 0, result.stderr
    assert "## 🔥 Headlines" in (tmp_path / "ai-daily" / DATE / "digest.md").read_text(encoding="utf-8")
    assert "Install Node.js" in result.stderr
    assert not (tmp_path / "ai-daily" / "index.html").exists()


def test_render_fails_for_an_issue_that_does_not_pass_validate(skill, tmp_path):
    write_issue(tmp_path / "ai-daily" / DATE, _digest(items=[]))

    result = run(skill, "render", "--date", DATE, cwd=tmp_path, env={"PATH": str(tmp_path)})

    assert result.returncode == 1
    assert "does not pass validate" in result.stderr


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
    # the site's source, without what working in web/ leaves there
    assert (
        f"{build.NAME}/web/src/pages/index.astro" in names and f"{build.NAME}/web/package-lock.json" in names
    )
    assert not any("node_modules" in n or "/web/data/" in n or "feed.xml" in n for n in names)
