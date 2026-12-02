# CI/CD, releases and deployment

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## REL-001 — MUST — Release gates

Define required tests, reviews, security checks, acceptance and release authority; enforce or record them before deployment. Do not silently bypass failures.

**Evidence:** CI configuration and release checklist.

## REL-002 — MUST — Environment isolation

Separate development, staging and production configuration, credentials and data as appropriate; verify the deployment target before changes.

**Evidence:** Environment inventory and target verification.

## REL-003 — MUST — Production authorization

Production writes, deployments, billing changes and destructive operations require explicit authorization or a documented approved automated policy within scope. An AI cannot infer approval.

**Evidence:** Approval or approved release policy and action log.

## REL-004 — MUST — Release integrity

Deploy the reviewed revision or a traceably equivalent artifact; record version, commit and environment; do not replace artifacts silently after verification.

**Evidence:** Release provenance and deployment record.

## REL-005 — MUST — Rollback or recovery

Before consequential changes, identify rollback or forward-recovery steps, data implications, triggers and responsibility; verify capability appropriate to risk.

**Evidence:** Release checklist and recovery evidence.

## REL-006 — MUST — Post-release checks

Check relevant health and critical behavior after release; stop or recover when defined criteria fail; report incomplete verification.

**Evidence:** Smoke tests and health results.

## REL-007 — SHOULD — Efficient CI

Choose production-parity matrices and risk-based jobs; use safe caching and change detection only when required gates cannot be accidentally skipped.

**Evidence:** CI timing, job rationale and skip-path tests.

## REL-008 — MUST — Failure safety

Serialize conflicting deployments/migrations or use appropriate coordination; prevent untrusted code from receiving privileged production credentials.

**Evidence:** Workflow concurrency and permission checks.

## REL-009 — MUST — Verify automatic release effects

Before a push, merge or workflow invocation that may affect a shared environment, inspect the applicable triggers, selected branch or revision, destination and resulting operations. Confirm authority covers those effects, including automatic staging or production deployment; repository write access and passing CI do not supply release authority. If effects or authorization are unclear, pause that action while continuing safe independent work.

**Evidence:** Branch/workflow trigger map, selected candidate and target, and scoped release authority.
