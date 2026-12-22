"""`render`'s pages: the ai-daily website (web/, an Astro site) built from the user's own issues (#95).

The site's source ships with the skill, in web/. Building it takes Node: the system's, or a copy uv
downloads into its own cache. The site's npm packages are installed once per package-lock.json, under
the user's cache folder. The output goes into the data folder, beside the issues' own files, and opens
from disk: index.html (the newest issue), <date>/index.html, <date>/process/, archive/ and sources/,
with the English pages under en/.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from daily.config import SourceConfig
from daily.export import export_local

WEB = Path(__file__).resolve().parent.parent / "web"
# npm and node as a PyPI package (unofficial, so pinned). nodejs-wheel has the commands; the
# nodejs-wheel-binaries it depends on has none.
NODE_WHEEL = "nodejs-wheel==24.19.0"
MANIFEST = ".site-files.json"  # in the data folder: what the last build put there

NO_NODE = """No Node.js, so no HTML pages this time: digest.md is written.
Install Node.js {version} or newer (https://nodejs.org), or uv (https://docs.astral.sh/uv/), which
fetches a copy by itself, then run render again. Nothing before render needs redoing."""


class BuildError(Exception):
    """npm or astro failed; the message says which and ends with its output."""


@dataclass(frozen=True)
class Node:
    """How to run node and npm: the words before their arguments."""

    node: tuple[str, ...]
    npm: tuple[str, ...]


def min_node() -> str:
    """The oldest Node the site builds with, from its package.json ("22.23.4")."""
    engines = json.loads((WEB / "package.json").read_text(encoding="utf-8"))["engines"]
    return engines["node"].removeprefix(">=")


def find_node() -> Node | None:
    """The system's Node if it is new enough, else one through uv, else None."""
    node, npm = shutil.which("node"), shutil.which("npm")
    if node and npm and _runs((node,), min_node()):
        return Node((node,), (npm,))
    if uv := shutil.which("uv"):
        run = (uv, "tool", "run", "--from", NODE_WHEEL)
        if _runs((*run, "node"), min_node()):
            return Node((*run, "node"), (*run, "npm"))
    return None


def _runs(node: tuple[str, ...], oldest: str) -> bool:
    try:
        result = subprocess.run([*node, "--version"], capture_output=True, text=True)
    except OSError:
        return False
    return result.returncode == 0 and _version(result.stdout) >= _version(oldest)


def _version(text: str) -> tuple[int, ...]:
    return tuple(int(n) for n in re.findall(r"\d+", text)[:3])


def cache_dir() -> Path:
    if os.environ.get("XDG_CACHE_HOME"):
        base = Path(os.environ["XDG_CACHE_HOME"])
    elif sys.platform == "win32" and os.environ.get("LOCALAPPDATA"):
        base = Path(os.environ["LOCALAPPDATA"])
    else:
        base = Path.home() / ".cache"
    return base / "ai-daily-digest"


def install(node: Node) -> Path:
    """The folder with the site's node_modules, installed the first time a package-lock.json is seen.
    It gets its name only when the install is complete."""
    lock = (WEB / "package-lock.json").read_bytes()
    cache = cache_dir()
    done = cache / f"web-{hashlib.sha256(lock).hexdigest()[:12]}"
    if done.is_dir():
        return done
    cache.mkdir(parents=True, exist_ok=True)
    print("installing the site's npm packages (once, about 320 MB on disk) ...", file=sys.stderr)
    with tempfile.TemporaryDirectory(prefix="install-", dir=cache) as tmp:
        work = Path(tmp) / "web"
        work.mkdir()
        for name in ("package.json", "package-lock.json"):
            shutil.copyfile(WEB / name, work / name)
        # no install scripts: none of the site's packages needs one
        _run([*node.npm, "ci", "--omit=dev", "--ignore-scripts", "--no-audit", "--no-fund"], work, "npm ci")
        try:
            work.rename(done)
        except OSError:
            if not done.is_dir():  # else another render installed it meanwhile
                raise
    for old in cache.glob("web-*"):
        if old != done:
            shutil.rmtree(old, ignore_errors=True)
    return done


def build(data_dir: Path, sources: list[SourceConfig], node: Node) -> None:
    """Build every page from the issues in data_dir, and put them there."""
    modules = install(node)
    # Inside the installed folder, so that node finds node_modules one level up; a folder of its
    # own, so that two renders do not mix their issues.
    with tempfile.TemporaryDirectory(prefix="build-", dir=modules, ignore_cleanup_errors=True) as tmp:
        work = Path(tmp).resolve()
        shutil.copytree(WEB, work, dirs_exist_ok=True, copy_function=shutil.copyfile)
        export_local(work / "data", data_dir, sources)
        astro = modules.resolve() / "node_modules" / "astro" / "bin" / "astro.mjs"
        env = {**os.environ, "SITE_OUTPUT": "local", "ASTRO_TELEMETRY_DISABLED": "1"}
        _run([*node.node, str(astro), "build"], work, "astro build", env)
        publish(work / "dist", data_dir)


def publish(built: Path, data_dir: Path) -> None:
    """Copy the built files into data_dir, and delete the last build's that are not among them. Only
    files a build put there are ever deleted."""
    files = sorted(p.relative_to(built).as_posix() for p in built.rglob("*") if p.is_file())
    manifest = data_dir / MANIFEST
    try:
        before = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        before = []
    for name in files:
        target = data_dir / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(built / name, target)
    manifest.write_text(json.dumps(files, indent=0) + "\n", encoding="utf-8")
    root = data_dir.resolve()
    for name in set(before) - set(files):
        path = (root / name).resolve()
        if root not in path.parents:
            continue
        path.unlink(missing_ok=True)
        for folder in path.parents:
            if folder == root or any(folder.iterdir()):
                break
            folder.rmdir()


def _run(command: list[str], cwd: Path, what: str, env: dict[str, str] | None = None) -> None:
    result = subprocess.run(
        command, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        encoding="utf-8", errors="replace",
    )  # fmt: skip
    if result.returncode:
        raise BuildError(f"{what} failed (exit {result.returncode}):\n{result.stdout[-3000:]}")
