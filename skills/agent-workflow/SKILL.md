# Agent workflow

## Input
- User request and acceptance criteria.
- AGENTS.md, relevant project docs, skills, source files and tests.
- Current Git status, branch and recent history.

## Preconditions
- Read AGENTS.md and relevant skill files before changing code.
- Confirm repository root and working tree state.
- Identify constraints, supported platforms, MSRV and public interfaces.
- Ask before destructive operations, publishing, releases, permission changes or external side effects.

## Procedure
1. Restate the requested outcome as observable acceptance criteria.
2. Trace the existing design before proposing abstractions.
3. Identify affected modules/crates, contracts, public API and compatibility impact.
4. Prefer the smallest cohesive change; avoid unrelated cleanup.
5. Add or update tests, rustdoc, examples and changelog entries as appropriate.
6. Run focused checks, then the full required validation suite.
7. Inspect the complete diff for scope, secrets, generated files and accidental API exposure.
8. Record exact commands and outcomes. Mark unavailable checks SKIP, never passed.

## Output
- Summary of changes and rationale.
- Files changed.
- Commands run with pass/fail/skip status.
- Risks, limitations and follow-up work.
- Explicit statement of checks not run.

## Acceptance criteria
- Every acceptance criterion maps to implementation or test.
- No unrequested destructive or externally visible action was taken.
- No validation is claimed without command output.
- Diff is focused and free of secrets and unrelated changes.

## Safety boundaries
- Do not expose secrets in logs, commits or reports.
- Do not silently change licenses, MSRV, supported platforms, release policy or workflow permissions.
- Do not merge, publish, tag or release without explicit authorization.
