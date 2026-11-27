"""Fail when an agent's file changed but its version did not.

Eval results are recorded by agent version, so every change to an agent needs a new version.

Usage:
  python scripts/check_versions.py <base-commit>     # compare HEAD with a commit
  python scripts/check_versions.py                   # compare HEAD with origin/main
  python scripts/check_versions.py --fix <base>      # bump the patch version of each unbumped agent
"""
from __future__ import annotations

import re
import subprocess
import sys

from library import ROOT

VERSION = re.compile(r"^version: *(\S+) *$", re.M)


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def unbumped(base: str) -> list[tuple[str, str]]:
    """Agent files changed since `base` whose version is the same as at `base`."""
    changed = git("diff", "--name-only", base, "HEAD", "--", "agents/*/*/agent.md").split()
    out = []
    for path in changed:
        try:
            before = git("show", f"{base}:{path}")
        except subprocess.CalledProcessError:
            continue  # new or renamed agent: nothing to compare
        now_file = ROOT / path
        if not now_file.exists():
            continue  # deleted
        old_v, new_v = VERSION.search(before), VERSION.search(now_file.read_text(encoding="utf-8"))
        if old_v and new_v and old_v.group(1) == new_v.group(1):
            out.append((path, new_v.group(1)))
    return out


def bump(path: str) -> str:
    f = ROOT / path
    text = f.read_text(encoding="utf-8")
    m = VERSION.search(text)
    major, minor, patch = (int(x) for x in m.group(1).split("."))
    new = f"{major}.{minor}.{patch + 1}"
    f.write_text(text[:m.start()] + f"version: {new}" + text[m.end():], encoding="utf-8")
    return new


def main() -> int:
    args = sys.argv[1:]
    fix = "--fix" in args
    args = [a for a in args if a != "--fix"]
    base = args[0] if args else "origin/main"
    if not base or set(base) == {"0"}:
        print("No base commit to compare with; skipping version check.")
        return 0
    try:
        git("rev-parse", "--verify", base)
    except subprocess.CalledProcessError:
        print(f"Base commit {base} not found; skipping version check.")
        return 0
    missing = unbumped(base)
    if not missing:
        print("OK: every changed agent has a new version.")
        return 0
    for path, v in missing:
        if fix:
            print(f"bumped {path}: {v} -> {bump(path)}")
        else:
            print(f"error: {path} changed but its version is still {v}. Bump it (e.g. 0.1.0 -> 0.1.1).")
    if fix:
        return 0
    print("\nTip: python scripts/check_versions.py --fix <base> bumps them for you.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
