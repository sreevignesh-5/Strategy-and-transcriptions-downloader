"""Where is the repo, and whose is it? Worked out at run time, never typed in.

Every automation in Automations/ imports this, so nothing breaks when the repo is renamed,
moved to a new owner, or cloned to another computer or into GitHub Actions.

Order of truth:
  1. GitHub Actions variables (GITHUB_WORKSPACE, GITHUB_REPOSITORY, GITHUB_SERVER_URL).
  2. The local git clone (git rev-parse, git remote get-url origin).
  3. The folder this file sits in (Automations/_shared/ -> repo root two levels up).

Use in a script:
    import sys; from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "_shared"))
    from repo_context import repo_root, repo_info

Check from the command line:
    python Automations/_shared/repo_context.py
"""
from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _git(*args: str, cwd: Path | None = None) -> str | None:
    try:
        out = subprocess.run(["git", *args], cwd=str(cwd or _HERE), capture_output=True,
                             text=True, check=True, timeout=15)
        return out.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def repo_root() -> Path:
    """The repo's top folder."""
    ws = os.environ.get("GITHUB_WORKSPACE")
    if ws and (Path(ws) / ".git").exists():
        return Path(ws).resolve()
    top = _git("rev-parse", "--show-toplevel")
    if top:
        return Path(top).resolve()
    for parent in _HERE.parents:
        if (parent / ".git").exists():
            return parent
    return _HERE.parents[1]


def repo_slug() -> str | None:
    """'owner/name', or None when there is no GitHub remote."""
    env = os.environ.get("GITHUB_REPOSITORY")
    if env:
        return env
    url = _git("remote", "get-url", "origin", cwd=repo_root()) or ""
    m = re.search(r"[:/]([^/:]+)/([^/]+?)(?:\.git)?/?$", url)
    return f"{m.group(1)}/{m.group(2)}" if m else None


def default_branch() -> str:
    """The remote's main branch (falls back to the current branch, then 'main')."""
    head = _git("symbolic-ref", "--short", "refs/remotes/origin/HEAD", cwd=repo_root())
    if head and "/" in head:
        return head.split("/", 1)[1]
    return _git("rev-parse", "--abbrev-ref", "HEAD", cwd=repo_root()) or "main"


def repo_info() -> dict:
    slug = repo_slug()
    owner, name = (slug.split("/", 1) if slug else (None, None))
    server = os.environ.get("GITHUB_SERVER_URL", "https://github.com").rstrip("/")
    return {
        "root": str(repo_root()),
        "owner": owner,
        "name": name,
        "slug": slug,
        "url": f"{server}/{slug}" if slug else None,
        "branch": default_branch(),
    }


if __name__ == "__main__":
    print(json.dumps(repo_info(), indent=2))
