#!/usr/bin/env python3
"""Install the audit, report, and improve skills into a project for Claude Code and Codex."""

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAMES = ("audit", "report", "improve")
DISCOVERY_DIRS = (Path(".agents/skills"), Path(".claude/skills"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Path to the target project")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Update matching skill files already installed in the project",
    )
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if not project.is_dir():
        parser.error(f"project directory does not exist: {project}")

    destinations = [project / base / name for base in DISCOVERY_DIRS for name in SKILL_NAMES]
    conflicts = [path for path in destinations if path.exists()]
    if conflicts and not args.force:
        formatted = "\n".join(f"  {path}" for path in conflicts)
        parser.error(
            "skills already exist; review them or rerun with --force to update:\n" + formatted
        )

    for base in DISCOVERY_DIRS:
        for name in SKILL_NAMES:
            source = ROOT / "skills" / name
            target = project / base / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, target, dirs_exist_ok=True)
            print(f"Installed {name}: {target}")

    print("Claude Code: invoke /audit, /report, or /improve.")
    print("Codex: use $audit, $report, or $improve, or choose from /skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
