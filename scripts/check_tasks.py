"""List tasks and their report status.

Usage: python3 scripts/check_tasks.py  (run from the repository root)

Prints one line per task file in tasks/*.md, sorted by filename:
    <编号> <状态>
编号 is the part of the filename stem before the first '-'.
状态 is 'reported' when reports/<编号>.md exists, otherwise 'pending'.

Exit code 0 on success. If tasks/ does not exist, prints an error to
stderr and exits with code 1.
"""

import sys
from pathlib import Path


def main() -> int:
    root = Path.cwd()
    tasks_dir = root / "tasks"
    if not tasks_dir.is_dir():
        print(f"error: tasks/ directory not found in {root}", file=sys.stderr)
        return 1

    reports_dir = root / "reports"
    for task_file in sorted(tasks_dir.glob("*.md"), key=lambda p: p.name):
        task_id = task_file.stem.split("-")[0]
        status = "reported" if (reports_dir / f"{task_id}.md").is_file() else "pending"
        print(f"{task_id} {status}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
