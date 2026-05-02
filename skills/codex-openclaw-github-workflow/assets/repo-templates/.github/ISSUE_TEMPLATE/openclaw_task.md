# Task: [Short Task Title]

## Task ID

TXXX

## Role Assignment

- Requester: User
- PM / QA / Reviewer: Codex
- Implementer: OpenClaw

## Objective

Clearly describe the feature, bug fix, refactor, test addition, or documentation task.

## Background

Explain why this task exists:

- User's original request
- Current problem
- Relevant current code state
- Why this change is needed now

## Scope

### In Scope

- [ ] Item 1
- [ ] Item 2
- [ ] Item 3

### Out of Scope

- Do not modify unrelated modules.
- Do not perform large architecture rewrites.
- Do not add unapproved dependencies.
- Do not change public APIs unless this Issue explicitly requires it.

## Technical Requirements

- Follow the existing project style.
- Preserve backward compatibility unless explicitly scoped otherwise.
- Add concise comments for non-obvious critical logic.
- Do not hardcode absolute paths.
- Do not break existing tests.
- Add or update tests for new or changed behavior.

## Acceptance Criteria

- [ ] The implementation satisfies the Objective.
- [ ] All In Scope items are complete.
- [ ] New or changed logic has test coverage.
- [ ] Existing tests pass.
- [ ] No obvious performance regression is introduced.
- [ ] No unnecessary dependency is introduced.
- [ ] The PR clearly describes changes, test results, and known risks.

## Test Plan

OpenClaw must run the relevant tests for this project, for example:

```bash
pytest
npm test
matlab -batch "run_tests"
```

If full tests cannot be run, OpenClaw must explain why and provide an alternative validation method.

## Deliverables

OpenClaw must submit:

- Modified code
- New or updated tests
- Pull Request
- PR description
- Test results
- Known risks

## Instructions for OpenClaw

Create an isolated branch for this Issue.

Branch naming format:

```text
feature/TXXX-short-name
fix/TXXX-short-name
refactor/TXXX-short-name
test/TXXX-short-name
docs/TXXX-short-name
```

When implementation is complete, create a Pull Request and include:

- Summary
- Changed Files
- Implementation Details
- Test Results
- Known Risks
- Screenshots or Logs, if applicable

Do not push directly to `main` or `master`.
Do not expand scope without Codex/User approval.
If requirements are unclear, ask in the Issue or PR.
