# Compatibility review

## Input
- Proposed source/API changes and target release.
- Current and previous released API, MSRV, supported platforms and dependency policy.

## Preconditions
- Determine whether the crate is a library, binary, workspace or mixed project.
- Identify declared semver policy and whether a released baseline exists.
- Do not treat an unavailable baseline as a successful compatibility check.

## Procedure
1. Inventory public items, visibility, signatures, traits, generics and feature gates.
2. Identify removed/renamed items, tightened bounds, changed behavior and altered error contracts.
3. Check serialization formats, CLI flags, configuration and persisted data where applicable.
4. Check MSRV, target support, feature combinations and dependency minimum versions.
5. Use cargo-semver-checks against a valid release baseline when configured.
6. Classify changes as compatible, potentially breaking or breaking; explain uncertainty.
7. Recommend migration notes and a version bump consistent with project policy.

## Output
- Baseline and tool version used.
- API/behavior changes and compatibility classification.
- Exact checks run and outcomes.
- Required migration and release notes.

## Acceptance criteria
- Every identified public-surface change is classified.
- Missing baseline or unsupported project shape is NOT APPLICABLE or BLOCKED, never passed.
- Versioning recommendation follows documented policy.

## Safety boundaries
- Do not rewrite history or alter published tags.
- Do not claim semver compatibility from compilation/tests alone.
- Do not change release versions or publish artifacts without approval.
