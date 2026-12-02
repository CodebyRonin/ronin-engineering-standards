# Error handling and observability

Use this file when handling failures or running a service. Observability means being able to understand its behavior through logs, measurements and health checks.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## OPS-001 — MUST — Explicit failures

Handle expected errors in the part of the system responsible for them. Do not hide important failures, report success when an operation failed, or approve a check whose result is uncertain.

**Evidence:** Negative-path tests and review.

## OPS-002 — MUST — Safe diagnostics

Keep user-facing errors actionable and free of secrets, sensitive data and inappropriate internals; log enough sanitized context to diagnose failures.

**Evidence:** Error output and log inspection.

## OPS-003 — SHOULD — Actionable telemetry

Use logs in a consistent machine-readable format, identifiers that connect related events, measurements and health checks. Choose the amount of monitoring that the service needs.

**Evidence:** Sample diagnostics and monitoring configuration.

## OPS-004 — MUST — Operational ownership

For T2 or T3 services, identify who receives alerts that require action and how incidents are handled. Monitor critical workflows and health after releases.

**Evidence:** Runbook, ownership and signal checks.

## OPS-005 — SHOULD — Resilience

Where failure analysis supports it, limit queues, retries and resource use. Use safe defaults and let unaffected functions keep working when a dependency fails.

**Evidence:** Failure simulations or design rationale.
