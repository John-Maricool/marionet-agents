"""Install marionet-agents into your AI tool.

Examples:
  python scripts/install.py --list
  python scripts/install.py --tool claude-code                       # all agents into this folder's project
  python scripts/install.py --tool claude-code --global              # all agents for every project (~/.claude)
  python scripts/install.py --tool cursor --team engineering,security --dest ~/code/my-app
  python scripts/install.py --tool gemini-cli --agent senior-mobile-engineer,senior-backend-engineer
  python scripts/install.py --tool prompts --dest ~/marionet-prompts  # plain system prompts for any chat app or API
  python scripts/install.py --tool codex --team engineering --dry-run
  python scripts/install.py --tool claude-code --team video --external   # also download the agents' tool skills

Install never deletes files. It adds or overwrites only the agent and skill files it writes.
With --external it also downloads the open-source projects listed in external-skills.yaml at their pinned
commits into ~/.marionet/external and links the needed skills into your tool. It never runs their setup.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import replace
from pathlib import Path

from convert import TARGETS
from library import load_library

GLOBAL_OK = {"claude-code", "cursor", "gemini-cli", "codex"}
SKILL_DIRS = {"claude-code": ".claude/skills", "cursor": ".agents/skills", "gemini-cli": ".agents/skills",
              "codex": ".agents/skills"}
EXTERNAL_HOME = Path(os.environ.get("MARIONET_EXTERNAL_HOME", Path.home() / ".marionet" / "external"))


def external_plan(lib, agents) -> dict[str, list[str]]:
    """Which external skills the chosen agents use, grouped by source: {source: [skill, ...]}."""
    reg = lib.external.get("skills") or {}
    plan: dict[str, list[str]] = {}
    for a in agents:
        for s in a.meta.get("external_skills") or []:
            src = reg[s]["source"]
            if s not in plan.setdefault(src, []):
                plan[src].append(s)
    return plan


def fetch_source(sid: str, src: dict, dry_run: bool) -> Path:
    """Clone the source once into EXTERNAL_HOME and check out the pinned commit."""
    where = EXTERNAL_HOME / sid
    if dry_run:
        print(f"would download {src['repo']} at {src['commit'][:12]} into {where}")
        return where
    git = shutil.which("git")
    if not git:
        sys.exit("git is needed for --external")
    if not (where / ".git").exists():
        where.parent.mkdir(parents=True, exist_ok=True)
        env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"} if src.get("private") else None  # no access: fail, do not ask for a password
        subprocess.run([git, "clone", "--quiet", src["repo"], str(where)], check=True, env=env)
    have = subprocess.run([git, "-C", str(where), "cat-file", "-e", src["commit"] + "^{commit}"], capture_output=True)
    if have.returncode != 0:
        subprocess.run([git, "-C", str(where), "fetch", "--quiet", "origin"], check=True)
    subprocess.run([git, "-C", str(where), "-c", "advice.detachedHead=false", "checkout", "--quiet", src["commit"]],
                   check=True)
    return where


def install_external(lib, agents, tool: str, dest: Path, dry_run: bool) -> list[str]:
    """Download the external skills the agents use and link them into the tool's skills folder."""
    notes: list[str] = []
    if tool not in SKILL_DIRS:
        return [f"--external skipped: {tool} has no skills folder (tool skills need Claude Code, Cursor, Gemini CLI or Codex)"]
    plan = external_plan(lib, agents)
    if not plan:
        return ["--external: the chosen agents use no external skills"]
    sources = lib.external["sources"]
    skills_dir = dest / SKILL_DIRS[tool]
    for sid, names in plan.items():
        src = sources[sid]
        try:
            root = fetch_source(sid, src, dry_run)
        except subprocess.CalledProcessError:
            if not src.get("private"):
                raise
            notes.append(f"{sid}: private project that this computer's git login cannot open; skipped {', '.join(names)}")
            continue
        reg = lib.external["skills"]
        for name in names:
            sub_dir = reg[name].get("dir")
            folder = (root / sub_dir) if sub_dir else (root / src["path"] / name)
            target = skills_dir / name
            if dry_run:
                print(f"would link {target} -> {folder}")
                continue
            if not (folder / "SKILL.md").exists():
                notes.append(f"{sid}: {name} not found at the pinned commit; skipped")
                continue
            if target.exists() and not target.is_symlink():
                notes.append(f"{target} already exists and is not a link; left as it is")
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.is_symlink():
                target.unlink()
            try:
                target.symlink_to(folder, target_is_directory=True)
            except OSError:  # e.g. Windows without symlink rights
                shutil.copytree(folder, target, dirs_exist_ok=True)
                notes.append(f"{name}: copied instead of linked; skills that need their project folder may not run")
        line = f"{sid} ({src['license']}): {', '.join(names)}. Needs {', '.join(src.get('needs') or ['nothing extra'])}."
        if src.get("setup"):
            line += f" One-time setup, run it yourself: cd {root} && {src['setup']}"
        notes.append(line)
    return notes


def pick(lib, teams: list[str], agents: list[str]):
    chosen = lib.agents
    if teams:
        unknown = sorted(set(teams) - set(lib.teams))
        if unknown:
            sys.exit(f"unknown team(s): {', '.join(unknown)}. Run with --list.")
        chosen = [a for a in chosen if a.team_dir in teams]
    if agents:
        names = {a.name for a in lib.agents}
        unknown = sorted(set(agents) - names)
        if unknown:
            sys.exit(f"unknown agent(s): {', '.join(unknown)}. Run with --list.")
        chosen = [a for a in lib.agents if a.name in agents] if not teams else [a for a in chosen if a.name in agents]
    used_skills = {s for a in chosen for s in (a.meta.get("skills") or [])}
    return replace(lib, agents=chosen, skills={k: v for k, v in lib.skills.items() if k in used_skills})


def print_list(lib) -> None:
    order = ["leadership"] + sorted(t for t in lib.teams if t != "leadership")
    for team in order:
        members = [a for a in lib.agents if a.team_dir == team]
        lead = lib.teams[team]["lead"]
        print(f"\n{team} ({len(members)})")
        for a in sorted(members, key=lambda a: (a.name != lead, a.name)):
            print(f"  {a.name}{'  (lead)' if a.name == lead else ''}")
    print(f"\n{len(lib.agents)} agents. Tools: {', '.join(TARGETS)}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--tool", choices=list(TARGETS), help="which tool to install for")
    p.add_argument("--team", default="", help="comma-separated teams (default: all)")
    p.add_argument("--agent", default="", help="comma-separated agent names (default: all in the chosen teams)")
    p.add_argument("--dest", default=".", help="project folder to install into (default: current folder)")
    p.add_argument("--global", dest="global_", action="store_true", help="install into your home folder for all projects")
    p.add_argument("--dry-run", action="store_true", help="show what would be written, write nothing")
    p.add_argument("--list", action="store_true", help="list teams and agents")
    p.add_argument("--external", action="store_true",
                   help="also download and link the open-source tool skills the agents use (see external-skills.yaml)")
    args = p.parse_args()

    lib = load_library()
    if lib.load_errors:
        print("\n".join(lib.load_errors))
        return 1
    if args.list:
        print_list(lib)
        return 0
    if not args.tool:
        p.error("--tool is required (or use --list)")

    if args.global_ and args.tool not in GLOBAL_OK:
        p.error(f"--global is not available for {args.tool}; use --dest")
    dest = Path.home() if args.global_ else Path(args.dest).expanduser().resolve()
    if not args.global_ and args.tool != "prompts" and not dest.is_dir():
        p.error(f"--dest folder does not exist: {dest}")

    split = lambda s: [x.strip() for x in s.split(",") if x.strip()]  # noqa: E731
    sub = pick(lib, split(args.team), split(args.agent))
    if not sub.agents:
        p.error("no agents selected")

    warnings: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        staged = Path(tmp)
        TARGETS[args.tool](sub, staged, warnings.append)
        files = sorted(f for f in staged.rglob("*") if f.is_file())
        for f in files:
            target = dest / f.relative_to(staged)
            if args.dry_run:
                print(f"would write {target}")
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(f.read_bytes())

    if args.external:
        warnings += install_external(lib, sub.agents, args.tool, dest, args.dry_run)

    verb = "Would install" if args.dry_run else "Installed"
    print(f"{verb} {len(sub.agents)} agents and {len(sub.skills)} skills for {args.tool} into {dest}")
    for w in warnings:
        print(f"note: {w}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
