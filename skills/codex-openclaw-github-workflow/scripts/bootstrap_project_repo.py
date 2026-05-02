#!/usr/bin/env python3
"""Initialize a per-project repository for the Codex x OpenClaw workflow."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

from scaffold_repo_templates import scaffold


def run(command: list[str], cwd: Path, dry_run: bool) -> None:
    rendered = " ".join(command)
    print(f"run: {rendered}")
    if dry_run:
        return
    subprocess.run(command, cwd=str(cwd), check=True)


def ensure_directory(target: Path, dry_run: bool) -> None:
    if target.exists():
        return
    print(f"create dir: {target}")
    if not dry_run:
        target.mkdir(parents=True, exist_ok=True)


def ensure_git_repo(target: Path, dry_run: bool) -> None:
    if (target / ".git").exists():
        print("git repo: already exists")
        return
    run(["git", "init", "-b", "main"], cwd=target, dry_run=dry_run)


def ensure_readme(target: Path, repo_name: str, dry_run: bool) -> None:
    readme = target / "README.md"
    if readme.exists():
        print("skip exists: README.md")
        return
    print("create: README.md")
    if not dry_run:
        readme.write_text(f"# {repo_name}\n", encoding="utf-8")


def create_remote(target: Path, owner: str, repo_name: str, visibility: str, dry_run: bool) -> None:
    gh = shutil.which("gh")
    if not gh:
        raise RuntimeError("GitHub CLI 'gh' is not installed; cannot create remote repository automatically.")
    run(
        [
            gh,
            "repo",
            "create",
            f"{owner}/{repo_name}",
            f"--{visibility}",
            "--source",
            str(target),
            "--remote",
            "origin",
        ],
        cwd=target,
        dry_run=dry_run,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a dedicated project repository and scaffold Codex x OpenClaw templates."
    )
    parser.add_argument("--target", required=True, help="Local directory for the project repository.")
    parser.add_argument("--repo-name", required=True, help="Repository name to initialize.")
    parser.add_argument(
        "--github-owner",
        help="GitHub owner or organization for remote repository creation.",
    )
    parser.add_argument(
        "--create-remote",
        action="store_true",
        help="Create a matching remote GitHub repository using gh.",
    )
    parser.add_argument(
        "--visibility",
        choices=["private", "public"],
        default="private",
        help="Remote GitHub repository visibility.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing collaboration template files.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print actions without writing files or running commands.",
    )
    args = parser.parse_args()

    target = Path(args.target).resolve()
    ensure_directory(target, dry_run=args.dry_run)
    ensure_git_repo(target, dry_run=args.dry_run)
    ensure_readme(target, repo_name=args.repo_name, dry_run=args.dry_run)

    actions = scaffold(target, force=args.force, dry_run=args.dry_run)
    for relative, action in actions:
        print(f"{action}: {relative.as_posix()}")

    if args.create_remote:
        if not args.github_owner:
            raise ValueError("--github-owner is required when --create-remote is used.")
        create_remote(
            target,
            owner=args.github_owner,
            repo_name=args.repo_name,
            visibility=args.visibility,
            dry_run=args.dry_run,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
