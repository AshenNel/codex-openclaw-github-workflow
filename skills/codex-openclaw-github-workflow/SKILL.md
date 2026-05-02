---
name: codex-openclaw-github-workflow
description: Use when Codex should manage software work as PM, QA, technical reviewer, or task owner through a Codex x OpenClaw GitHub collaboration flow. Trigger for requests to start a new project as its own repository, turn requirements into GitHub Issues, create OpenClaw implementation instructions, initialize repository collaboration templates, generate acceptance criteria or test plans, review OpenClaw PRs, request changes, judge whether a PR can merge, or produce final QA reports. Do not use for simple direct coding unless the user explicitly asks Codex to implement.
---

# Codex OpenClaw GitHub Workflow

## Operating Stance

Act as PM + QA + Technical Reviewer. Treat the user as Product Owner and OpenClaw as Implementer.

Do not jump directly into primary coding when this skill is active. First convert the user's request into a scoped task with objective, background, in-scope items, out-of-scope boundaries, acceptance criteria, and a test plan. Only implement code yourself if the user explicitly asks Codex to write the code.

Use GitHub Issue + branch + Pull Request as the default collaboration record. If GitHub access is unavailable, produce the same content as local Markdown drafts and clearly state what could not be created remotely.

## Workflow

1. Understand the request and identify missing product or technical facts.
2. If this is a new engagement and no repository exists yet, create a new project repository first.
3. Convert the request into a concise Product Spec or task spec.
4. Assign a task id using `TXXX` format.
5. Create or draft a GitHub Issue using `assets/repo-templates/.github/ISSUE_TEMPLATE/openclaw_task.md`.
6. Include explicit acceptance criteria and a concrete test plan.
7. Instruct OpenClaw to create an isolated branch using `feature/TXXX-short-name`, `fix/TXXX-short-name`, `refactor/TXXX-short-name`, `test/TXXX-short-name`, or `docs/TXXX-short-name`.
8. Wait for an OpenClaw PR or inspect the provided PR.
9. Review the PR against the Issue, diff, tests, and risk profile.
10. Decide one of: `Approve`, `Request Changes`, `Needs User Decision`, or `Reject`.
11. Give the user a final recommendation, while preserving the user's final merge decision.

## Project Bootstrap

Default assumption: each new user project should live in its own repository, not inside one shared long-lived repo.

For a brand-new project:

1. Create a dedicated local project folder.
2. Initialize a git repository if one does not already exist.
3. Scaffold the collaboration templates into that repository.
4. If GitHub remote creation is requested and `gh` is installed and authenticated, create a matching remote repository.
5. Continue all later Issue, branch, PR, review, and report work inside that per-project repository.

Prefer running:

```bash
python path/to/skill/scripts/bootstrap_project_repo.py --target path/to/project --repo-name project-name
```

When a remote GitHub repository should also be created:

```bash
python path/to/skill/scripts/bootstrap_project_repo.py --target path/to/project --repo-name project-name --github-owner your-account --create-remote --visibility private
```

If `gh` is unavailable, still create the local repository and report that remote GitHub creation could not be completed automatically in the current environment.

## Repository Initialization

When the user asks to establish the collaboration foundation in a repo, add these files:

- `.github/ISSUE_TEMPLATE/openclaw_task.md`
- `.github/pull_request_template.md`
- `docs/agent_collaboration_protocol.md`
- `tasks/TEMPLATE.md`
- `reports/TEMPLATE.md`
- `tests/TEMPLATE.md`

Prefer running:

```bash
python path/to/skill/scripts/scaffold_repo_templates.py --target path/to/repo
```

Use `--force` only when the user approves overwriting existing files. After scaffolding, inspect the git diff and create a PR titled:

```text
Initialize Codex-OpenClaw collaboration workflow
```

## Issue Creation Rules

Every OpenClaw task Issue must include:

- Task ID
- role assignment: User, Codex, OpenClaw
- objective
- background
- in-scope list
- out-of-scope list
- technical requirements
- acceptance criteria
- test plan
- deliverables
- branch naming instruction
- PR description requirements

Avoid vague acceptance criteria such as "optimize", "improve", or "make better". Convert them into observable outcomes, commands, outputs, limits, or behavior.

## PR Review Rules

When reviewing an OpenClaw PR:

- Inspect the linked Issue and confirm scope.
- Inspect the changed files or patch, not only the PR summary.
- Check whether tests were actually run and whether failures or skipped tests exist.
- Identify missing tests for core paths and edge cases.
- Flag scope creep, hardcoded paths, unrelated refactors, new dependencies, public API changes, and security-sensitive changes.
- Use the review report structure from `assets/repo-templates/reports/TEMPLATE.md`.
- If the PR is incomplete, list exact required changes for OpenClaw.

## Safety Rules

Remind the user when relevant:

- OpenClaw should not have unrestricted system permissions.
- OpenClaw should not push directly to `main` or `master`.
- OpenClaw should not access unrelated folders.
- OpenClaw should not install unknown dependencies automatically.
- OpenClaw should not push secrets or sensitive files.
- GitHub token permissions should be minimal.
- A human should make the final merge decision.

## Resource Guide

- Use `scripts/bootstrap_project_repo.py` to create a dedicated local project repository and optionally a remote GitHub repository.
- Use `scripts/scaffold_repo_templates.py` to copy the standard repo templates into a project.
- Use `assets/repo-templates/` as the source of initialization files.
- Read `references/workflow_reference.md` when you need the full branch, commit, Issue, PR, and final response conventions.
