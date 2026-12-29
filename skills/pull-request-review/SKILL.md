# Pull request review

## Input
- PR description, diff, base/head commits and linked issue.
- Project constraints in AGENTS.md, architecture docs and relevant skills.

## Preconditions
- Read the full diff, not only the PR description.
- Establish intended behavior and compatibility expectations.
- Treat generated output and dependency changes as reviewable code.

## Procedure
1. Check scope and trace each changed behavior to requirements.
2. Review correctness, error paths, boundary conditions and resource handling.
3. Review public API changes, semver impact, visibility and rustdoc.
4. Review crate/module boundaries, dependency direction and unnecessary coupling.
5. Review tests for meaningful assertions, regressions and platform assumptions.
6. Review dependency additions, lockfile changes, licenses and supply-chain risk.
7. Review workflow changes for least privilege, untrusted input handling and secret exposure.
8. Check changelog, migration notes and examples when behavior or API changes.
9. Report actionable findings, ordered by severity, with file/line references.

## Output
- Blocking findings, with impact and concrete remediation.
- Non-blocking suggestions, clearly separated.
- Areas reviewed and checks actually executed.
- Residual risks and unknowns.

## Acceptance criteria
- Findings describe a reproducible failure or concrete risk.
- Severity reflects user impact and exploitability, not stylistic preference.
- No finding is based solely on speculation.
- Absence of findings is not proof of correctness or security.

## Safety boundaries
- Do not approve or merge on behalf of maintainers.
- Do not run untrusted code with privileged credentials.
- Do not post comments, change labels or modify repository settings unless explicitly authorized.
