# Testing and verification

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## TEST-001 — MUST — Acceptance evidence

Verify changed behavior against acceptance criteria with actual executed checks; if required checks cannot run, report NOT VERIFIED and keep affected gates blocked unless a valid exception applies.

**Evidence:** Commands, environment, revision, results and limitations.

## TEST-002 — MUST — Regression protection

Add or update regression coverage for material behavior changes and bug fixes when automatable; otherwise document a reproducible manual test and why automation is unsuitable.

**Evidence:** New tests or manual procedure with result.

## TEST-003 — MUST — Meaningful assertions

Test observable outcomes and relevant failure, boundary and authorization paths; do not alter assertions, mocks, fixtures or exclusions merely to hide defects.

**Evidence:** Test diff and execution.

## TEST-004 — SHOULD — Layered tests

Use fast focused tests for logic, integration tests at real boundaries, and targeted end-to-end tests for critical journeys; avoid redundant suites with little extra confidence.

**Evidence:** Test strategy and coverage rationale.

## TEST-005 — MUST — Representative environment

For T2/T3 releases, verify material runtime, database and integration behavior in a representative nonproduction environment or an approved equivalent.

**Evidence:** Environment parity inventory and acceptance evidence.

## TEST-006 — MUST — Safe test execution

Do not test against production, real payment methods or sensitive live data without explicitly approved scoped procedures and safeguards.

**Evidence:** Test environment configuration.

## TEST-007 — SHOULD — Deterministic tests

Control time, randomness and external dependencies where appropriate; investigate flaky tests rather than retrying until green.

**Evidence:** Failure analysis and test design.

## TEST-008 — MUST — Traceable evidence reuse

When reusing verification evidence instead of executing a check again, establish that project policy permits reuse and that it covers the candidate's relevant code, dependencies, test logic, configuration, environment and required freshness. Record the original revision or artifact, check, environment, time, outcome, evidence source and applicability rationale. Rerun affected checks when inputs change, findings invalidate the result or coverage is uncertain; otherwise report NOT VERIFIED. Required candidate and release gates remain mandatory unless approved policy explicitly accepts traceably equivalent evidence. A cached result or skipped job alone is not a pass.

**Evidence:** Verification plan and candidate-to-evidence comparison with invalidation decisions.
