#!/usr/bin/env python3
"""Copy Codex x OpenClaw collaboration templates into a repository."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = SKILL_DIR / "assets" / "repo-templates"


def iter_template_files() -> list[Path]:
    return sorted(path for path in TEMPLATE_ROOT.rglob("*") if path.is_file())


def scaffold(target: Path, force: bool, dry_run: bool) -> list[tuple[Path, str]]:
    if not TEMPLATE_ROOT.exists():
        raise FileNotFoundError(f"Template root not found: {TEMPLATE_ROOT}")

    target = target.resolve()
    actions: list[tuple[Path, str]] = []

    for source in iter_template_files():
        relative = source.relative_to(TEMPLATE_ROOT)
        destination = target / relative

        if destination.exists() and not force:
            actions.append((relative, "skip exists"))
            continue

        action = "overwrite" if destination.exists() else "create"
        actions.append((relative, action))

        if dry_run:
            continue

        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)

    return actions


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install Codex x OpenClaw collaboration templates into a repository."
    )
    parser.add_argument(
        "--target",
        default=".",
        help="Repository root to receive templates. Defaults to current directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing template files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print planned actions without writing files.",
    )
    args = parser.parse_args()

    target = Path(args.target)
    actions = scaffold(target, force=args.force, dry_run=args.dry_run)
    for relative, action in actions:
        print(f"{action}: {relative.as_posix()}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
