# Testing and verification

Use this file when checking a change. Verification means gathering evidence that the intended behavior works and important failure cases are handled.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## TEST-001 — MUST — Acceptance evidence

Run actual checks against the conditions for accepting the changed behavior. If a required check cannot run, report NOT VERIFIED and keep the affected gate blocked unless a valid exception applies.

**Evidence:** Commands, environment, revision, results and limitations.

## TEST-002 — MUST — Regression protection

For significant behavior changes and bug fixes, add or update automated tests that catch regressions when automation is suitable. Otherwise document a repeatable manual test and explain why automation is unsuitable.

**Evidence:** New tests or manual procedure with result.

## TEST-003 — MUST — Meaningful assertions

Check observable outcomes and relevant failure cases, limits and permission checks. Do not change expected results, simulated dependencies, test data or exclusions merely to hide defects.

**Evidence:** Test diff and execution.

## TEST-004 — SHOULD — Layered tests

Use fast focused tests for logic, integration tests where components meet, and selected end-to-end tests for critical user journeys. Avoid duplicate suites that add little confidence.

**Evidence:** Test strategy and coverage rationale.

## TEST-005 — MUST — Representative environment

For T2 or T3 releases, check important runtime, database and integration behavior in a nonproduction environment that represents the real system, or in an approved equivalent.

**Evidence:** Environment parity inventory and acceptance evidence.

## TEST-006 — MUST — Safe test execution

Do not test against production, real payment methods or sensitive live data without explicitly approved scoped procedures and safeguards.

**Evidence:** Test environment configuration.

## TEST-007 — SHOULD — Deterministic tests

Control time, randomness and outside dependencies where appropriate so tests give repeatable results. Investigate intermittent failures instead of retrying until a run passes.

**Evidence:** Failure analysis and test design.

## TEST-008 — MUST — Traceable evidence reuse

Before using an earlier check result instead of running it again:

1. Confirm project policy allows reuse and the result covers the candidate's relevant code, dependencies, tests, configuration and environment. Check that it is recent enough under that policy.
2. Record the original revision or build, check, environment, time, outcome, evidence link and why the result applies to this candidate.
3. Rerun affected checks when inputs change, findings invalidate the result or coverage is uncertain. If those checks are not run, report NOT VERIFIED.

Required checks for the final candidate and release still apply unless approved policy explicitly accepts evidence shown to be equivalent. A cached result or skipped job alone is not a pass.

**Evidence:** Verification plan and candidate-to-evidence comparison with invalidation decisions.
