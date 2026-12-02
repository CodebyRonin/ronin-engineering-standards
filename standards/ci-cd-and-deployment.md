# CI/CD, releases and deployment

Use this file when preparing or delivering a release. CI runs automated checks; deployment delivers software to an environment. A release gate is a required check or approval.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## REL-001 — MUST — Release gates

Define the tests, reviews, security checks and acceptance needed for release, and who can authorize it. Enforce those checks or record their results before deployment. Do not silently bypass failures.

**Evidence:** CI configuration and release checklist.

## REL-002 — MUST — Environment isolation

Separate development, staging and production settings, credentials and data as appropriate. Before changing an environment, verify it is the intended target.

**Evidence:** Environment inventory and target verification.

## REL-003 — MUST — Production authorization

Production writes, deployments, billing changes and destructive operations require explicit authorization or a documented approved automated policy within scope. An AI cannot infer approval.

**Evidence:** Approval or approved release policy and action log.

## REL-004 — MUST — Release integrity

Deploy the reviewed revision or a build whose equivalence to it can be demonstrated. Record the version, commit and environment. Do not silently replace a verified build with another one.

**Evidence:** Build source, reviewed revision and deployment record.

## REL-005 — MUST — Rollback or recovery

Before consequential changes, identify how to undo them or safely repair them through a further change. Record effects on data, when to recover, and who is responsible. Verify recovery capability to a depth that fits the risk.

**Evidence:** Release checklist and recovery evidence.

## REL-006 — MUST — Post-release checks

Check relevant health and critical behavior after release; stop or recover when defined criteria fail; report incomplete verification.

**Evidence:** Smoke tests and health results.

## REL-007 — SHOULD — Efficient CI

Choose automated test environments that represent production and jobs that cover the risks. Use caching or change-based job selection only when they cannot accidentally skip required checks.

**Evidence:** CI timing, job rationale and skip-path tests.

## REL-008 — MUST — Failure safety

Prevent conflicting deployments or data migrations from running at the same time, or coordinate them safely. Do not give untrusted code privileged production credentials.

**Evidence:** Workflow concurrency and permission checks.

## REL-009 — MUST — Verify automatic release effects

Before a push, merge or workflow run that could affect a shared environment:

1. Inspect what triggers it, which branch or revision it uses, where it runs, and what operations it performs.
2. Confirm existing authorization covers those effects, including automatic staging or production deployments. Repository write access and passing tests do not grant release authority.
3. If effects or permission are unclear, pause that action. Continue safe independent work where possible.

**Evidence:** Branch/workflow trigger map, selected candidate and target, and scoped release authority.
