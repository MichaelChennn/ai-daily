"""Build the standalone ai-daily-digest skill (issue #75).

The skill is skill/ai-daily-digest/ plus the part of the `daily` package it runs and sources.yaml.
Those two stay here and are copied in, so there is one copy of the code to change:

    uv run python skill/build.py                                   # → dist/ai-daily-digest/
    uv run python skill/build.py --zip dist/ai-daily-digest.zip    # also the zip a marketplace takes

dist/ is gitignored. Rebuild after changing the package, sources.yaml or anything under
skill/ai-daily-digest/.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "ai-daily-digest"
SKILL_SRC = ROOT / "skill" / NAME
DEFAULT_OUT = ROOT / "dist" / NAME
# fetch, list, page, trace, validate and render, and what they import (render_doc lays items out
# with export, which brings in site, publish and process). Not the API route or ingest.
MODULES = (
    "__init__", "config", "dedup", "digest", "export", "issue", "models", "pipeline", "process",
    "publish", "render", "routes", "site", "text", "throttle", "trace", "window",
)  # fmt: skip
# The website's issue page styles and scripts, which the skill's HTML inlines.
WEB = ROOT / "web" / "src"
WEB_FILES = {"press.css": WEB / "styles" / "press.css", "controls.js": WEB / "scripts" / "controls.js",
             "press.js": WEB / "scripts" / "press.js", "process.js": WEB / "scripts" / "process.js",
             "section-rail.js": WEB / "scripts" / "section-rail.js"}  # fmt: skip
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def build(out: Path) -> Path:
    if out.exists():
        skill_md = out / "SKILL.md"
        if not skill_md.exists() or f"name: {NAME}\n" not in skill_md.read_text(encoding="utf-8"):
            raise SystemExit(f"{out} exists and is not a build of {NAME}: not replacing it")
        shutil.rmtree(out)
    shutil.copytree(SKILL_SRC, out, ignore=IGNORE)
    package = out / "scripts" / "daily"
    package.mkdir()
    for module in MODULES:
        shutil.copy2(ROOT / "daily" / f"{module}.py", package / f"{module}.py")
    shutil.copytree(ROOT / "daily" / "fetchers", package / "fetchers", ignore=IGNORE)
    shutil.copy2(ROOT / "sources.yaml", out / "sources.yaml")
    shutil.copy2(ROOT / "LICENSE", out / "LICENSE")
    web = out / "assets" / "web"
    web.mkdir(parents=True)
    for name, source in WEB_FILES.items():
        text = source.read_text(encoding="utf-8")
        (web / name).write_text(web_css(text) if name.endswith(".css") else text, encoding="utf-8")
    return out


def web_css(text: str) -> str:
    """press.css without its self-hosted font imports (npm packages): the page loads the same
    families from Google Fonts, whose names lack fontsource's " Variable"."""
    lines = [line for line in text.splitlines() if not line.startswith(("@import ", "/* Self-hosted fonts"))]
    return (
        "\n".join(lines)
        .replace('"Inter Variable"', '"Inter Variable","Inter"')
        .replace('"JetBrains Mono Variable"', '"JetBrains Mono Variable","JetBrains Mono"')
        + "\n"
    )


def make_zip(skill: Path, path: Path) -> Path:
    """One top-level folder with SKILL.md at its root, as marketplaces such as Agensi expect."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(skill.rglob("*")):
            if file.is_file() and "__pycache__" not in file.parts:
                archive.write(file, Path(NAME) / file.relative_to(skill))
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help=f"skill folder (default {DEFAULT_OUT})")
    parser.add_argument("--zip", type=Path, help="also write the skill as a zip here")
    args = parser.parse_args(argv)
    skill = build(args.out.expanduser())
    print(skill)
    if args.zip:
        print(make_zip(skill, args.zip.expanduser()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
