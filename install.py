#!/usr/bin/env python3
"""Install SEO, AEO and GEO agent skills for Claude Code and Codex.

Examples:
  python3 install.py --global              all skills, for every project
  python3 install.py ~/code/my-site        all skills, for one project
  python3 install.py . --skill audit       one skill, current project
  python3 install.py --list                show the available skills
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS_DIR = ROOT / "skills"
AGENT_DIRS = {
    "claude": Path(".claude/skills"),
    "codex": Path(".agents/skills"),
}
FRONTMATTER = re.compile(r"\A---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n")


def available_skills() -> dict[str, str]:
    """Return {skill name: description} for every skill folder in this repository."""
    skills = {}
    for folder in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        match = FRONTMATTER.match((folder / "SKILL.md").read_text(encoding="utf-8"))
        if match and match.group(1) == folder.name:
            skills[folder.name] = match.group(2)
    return skills


def remove(path: Path) -> None:
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def is_our_skill(path: Path, name: str) -> bool:
    """True when path holds a skill with this name, so uninstall leaves other folders alone."""
    skill_file = path / "SKILL.md"
    if not skill_file.is_file():
        return False
    match = FRONTMATTER.match(skill_file.read_text(encoding="utf-8"))
    return bool(match) and match.group(1) == name


def parse_args(skills: dict[str, str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("project", nargs="?", type=Path, help="project folder to install into")
    parser.add_argument(
        "-g", "--global", dest="global_", action="store_true",
        help="install for your user account (~/.claude/skills and ~/.agents/skills)",
    )
    parser.add_argument(
        "-a", "--agent", choices=("all", *AGENT_DIRS), default="all",
        help="agent to install for (default: all)",
    )
    parser.add_argument(
        "-s", "--skill", action="append", metavar="NAME",
        help="install only this skill; repeat for more (default: every skill)",
    )
    parser.add_argument("-l", "--list", action="store_true", help="list skills and exit")
    parser.add_argument("-f", "--force", action="store_true", help="replace skills already installed")
    parser.add_argument("--uninstall", action="store_true", help="remove the selected skills")
    args = parser.parse_args()

    if args.list:
        return args
    if bool(args.project) == args.global_:
        parser.error("give a project folder or --global (not both)")
    unknown = sorted(set(args.skill or ()) - set(skills))
    if unknown:
        parser.error(f"unknown skill: {', '.join(unknown)}. Run with --list to see names.")
    if args.project:
        args.project = args.project.expanduser().resolve()
        if not args.project.is_dir():
            parser.error(f"project folder does not exist: {args.project}")
        if args.project == ROOT:
            parser.error("that is this skills repository; give the project you want to use the skills in")
    return args


def main() -> int:
    skills = available_skills()
    args = parse_args(skills)

    if args.list:
        width = max(map(len, skills))
        for name, description in skills.items():
            print(f"{name:<{width}}  {description}")
        return 0

    base = Path.home() if args.global_ else args.project
    agents = list(AGENT_DIRS) if args.agent == "all" else [args.agent]
    names = args.skill or list(skills)
    targets = [(name, base / AGENT_DIRS[agent] / name) for agent in agents for name in names]

    if args.uninstall:
        removed = 0
        for name, target in targets:
            if is_our_skill(target, name):
                remove(target)
                removed += 1
                print(f"Removed {target}")
        print(f"Removed {removed} skill folder(s).")
        return 0

    existing = [target for _, target in targets if target.exists() or target.is_symlink()]
    if existing and not args.force:
        listed = "\n".join(f"  {path}" for path in existing)
        print(
            f"These skills are already installed:\n{listed}\n"
            "Review them, then rerun with --force to replace them.",
            file=sys.stderr,
        )
        return 1

    for name, target in targets:
        remove(target)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(SKILLS_DIR / name, target)

    where = "your user account" if args.global_ else str(base)
    tools = " and ".join({"claude": "Claude Code", "codex": "Codex"}[a] for a in agents)
    print(f"Installed {len(names)} skill(s) for {tools} in {where}.")
    if "claude" in agents:
        print("Claude Code: type /audit, /improve or /report, or ask in plain language.")
    if "codex" in agents:
        print("Codex: type $audit, $improve or $report, or pick one from /skills.")
    print("Restart the agent if the skills don't appear.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
