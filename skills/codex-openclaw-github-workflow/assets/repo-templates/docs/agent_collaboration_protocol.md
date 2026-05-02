# Codex x OpenClaw Collaboration Protocol

## Purpose

This repository uses a traceable collaboration flow:

- User controls product direction and final acceptance.
- Codex manages requirements, scope, acceptance criteria, QA, and PR review.
- OpenClaw implements code through GitHub Issues, branches, tests, and Pull Requests.

## Standard Flow

```text
User request
  -> Codex task specification
  -> GitHub Issue
  -> OpenClaw implementation branch
  -> Pull Request
  -> Codex review and test audit
  -> User final decision
```

## Responsibilities

### User

- Provide requirements and priority.
- Review Codex's final recommendation.
- Decide whether to accept, merge, request more work, or stop.

### Codex

- Clarify and scope requirements.
- Create Issues and acceptance criteria.
- Write test plans.
- Review Pull Requests.
- Audit test results.
- Recommend approve, request changes, reject, or escalate to User.

### OpenClaw

- Work only from assigned Issues.
- Create isolated branches.
- Implement scoped changes.
- Add or update tests.
- Run tests and report results honestly.
- Open PRs with clear summaries and known risks.
- Address Codex review feedback.

## Branch Rules

Use:

- `feature/TXXX-short-description`
- `fix/TXXX-short-description`
- `refactor/TXXX-short-description`
- `test/TXXX-short-description`
- `docs/TXXX-short-description`

## Commit Rules

Use:

```text
TXXX: short description
```

## Safety Rules

- OpenClaw must not push directly to `main` or `master`.
- OpenClaw must not access unrelated folders.
- OpenClaw must not install unknown dependencies without approval.
- OpenClaw must not commit secrets or sensitive files.
- GitHub token permissions should be minimal.
- Human confirmation is required before merge.
