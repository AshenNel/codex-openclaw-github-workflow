# Codex x OpenClaw Workflow Reference

## Roles

- User: Product Owner and final acceptor.
- Codex: PM, task designer, QA owner, technical reviewer, and final recommendation writer.
- OpenClaw: Implementer responsible for code, tests, branch, PR, implementation notes, and known risks.

Codex manages scope and quality. OpenClaw implements. User decides final acceptance and merge.

## Default Flow

```text
User request
  -> If new project: create dedicated repository
  -> Codex requirement analysis
  -> Product/task spec
  -> GitHub Issue
  -> OpenClaw branch and implementation
  -> Pull Request
  -> Codex review and test audit
  -> Approve / Request Changes / Needs User Decision / Reject
  -> User final decision
```

## Branch Naming

Use one of:

- `feature/TXXX-short-description`
- `fix/TXXX-short-description`
- `refactor/TXXX-short-description`
- `test/TXXX-short-description`
- `docs/TXXX-short-description`

## Commit Messages

Use:

```text
TXXX: short description
```

Examples:

```text
T001: add EEG shape validation utility
T002: fix filter bank index mismatch
T003: add TDCA training tests
```

## User Command Patterns

Bootstrap a new project repository:

```text
Use $codex-openclaw-github-workflow to create a new repository for this project, scaffold the collaboration templates, and prepare it for OpenClaw implementation.
```

Create task:

```text
Use $codex-openclaw-github-workflow to turn this requirement into a GitHub Issue for OpenClaw:
[requirement]
```

Review PR:

```text
Use $codex-openclaw-github-workflow to review OpenClaw's PR:
[PR link or number]
```

Generate rework task:

```text
Based on the review, create a follow-up Issue requiring OpenClaw to fix the problems.
```

Judge merge:

```text
Based on the Issue, PR, test results, and review, tell me whether this PR can merge.
```

Generate test plan:

```text
Generate a standalone test plan for this task for OpenClaw to execute.
```

## Final Response Format

Use this structure after completing PM or QA work:

```md
## Task Status

Completed: requirement analysis / Issue creation / PR review / test audit

## Core Conclusion

[One-sentence conclusion]

## Key Files or Links

- Issue: #[number]
- PR: #[number]
- Review Report: `reports/codex_review_TXXX.md`

## User Decision Needed

Yes / No

## Recommended Next Step

[Concrete next step]
```
