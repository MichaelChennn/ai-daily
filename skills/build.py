"""Build the standalone ai-daily-digest skill (issues #75, #79).

skills/ai-daily-digest/ is the skill as `npx skills add MichaelChennn/ai-daily` copies it out of
the repo. Its SKILL.md, scripts/ (with the `daily` package, which the repo runs from there too, #88)
and sources.yaml are the only copy. What lives elsewhere in the repo (GENERATED) is copied in: the
LICENSE and the website's source (web/), which the skill's render builds from the user's issues (#95).

    uv run python skills/build.py                                  # refresh the copied files
    uv run python skills/build.py --check                          # are they up to date?
    uv run python skills/build.py --zip dist/ai-daily-digest.zip   # also the zip a marketplace takes

Don't edit the copied files by hand: the pre-commit hook rebuilds them and tests/test_skill.py
fails when they are out of date.
"""

from __future__ import annotations

import argparse
import filecmp
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "ai-daily-digest"
SKILL = ROOT / "skills" / NAME
# Paths inside the skill that build() writes; everything else in it is the source.
GENERATED = ("LICENSE", "web")
WEB = ROOT / "web"
# What building the site takes; not what installing, exporting and building leave in web/.
WEB_FILES = (
    "src",
    "public",
    "astro.config.mjs",
    "local.mjs",
    "package.json",
    "package-lock.json",
    "tsconfig.json",
)
WEB_IGNORE = shutil.ignore_patterns("feed*.xml", ".nojekyll", ".DS_Store")
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def build(out: Path = SKILL) -> Path:
    """Write the copied files into `out`. Any other `out` first gets the hand-written files too."""
    if out.resolve() != SKILL.resolve():
        if out.exists():
            skill_md = out / "SKILL.md"
            if not skill_md.exists() or f"name: {NAME}\n" not in skill_md.read_text(encoding="utf-8"):
                raise SystemExit(f"{out} exists and is not a build of {NAME}: not replacing it")
            shutil.rmtree(out)
        shutil.copytree(SKILL, out, ignore=IGNORE)
    for rel in GENERATED:
        path = out / rel
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    shutil.copy2(ROOT / "LICENSE", out / "LICENSE")
    for name in WEB_FILES:
        source, target = WEB / name, out / "web" / name
        if source.is_dir():
            shutil.copytree(source, target, ignore=WEB_IGNORE)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    return out


def stale(out: Path = SKILL) -> list[str]:
    """Files that differ between `out` and a fresh build, as paths relative to the skill."""
    with tempfile.TemporaryDirectory() as tmp:
        fresh = build(Path(tmp) / NAME)
        new, old = _files(fresh), _files(out)
        changed = {name for name in new & old if not filecmp.cmp(fresh / name, out / name, shallow=False)}
        return sorted((new ^ old) | changed)


def _files(root: Path) -> set[str]:
    if not root.is_dir():
        return set()
    files = (path for path in root.rglob("*") if path.is_file() and "__pycache__" not in path.parts)
    return {path.relative_to(root).as_posix() for path in files}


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
    parser.add_argument("--out", type=Path, default=SKILL, help=f"skill folder (default {SKILL})")
    parser.add_argument("--zip", type=Path, help="also write the skill as a zip here")
    parser.add_argument("--check", action="store_true", help="only report whether --out is up to date")
    args = parser.parse_args(argv)
    if args.check:
        files = stale(args.out.expanduser())
        for name in files:
            print(f"out of date: {name}")
        if files:
            print("run: uv run python skills/build.py")
        return 1 if files else 0
    skill = build(args.out.expanduser())
    print(skill)
    if args.zip:
        print(make_zip(skill, args.zip.expanduser()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
