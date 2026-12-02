# Error handling and observability

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## OPS-001 � MUST � Explicit failures

Handle expected errors at an appropriate layer; do not silently swallow important failures, return misleading success, or silently approve uncertain verification.

**Evidence:** Negative-path tests and review.

## OPS-002 � MUST � Safe diagnostics

Keep user-facing errors actionable and free of secrets, sensitive data and inappropriate internals; log enough sanitized context to diagnose failures.

**Evidence:** Error output and log inspection.

## OPS-003 � SHOULD � Actionable telemetry

Use structured logs, correlation identifiers, metrics and health signals proportionate to operational needs.

**Evidence:** Sample diagnostics and monitoring configuration.

## OPS-004 � MUST � Operational ownership

For T2/T3 services, define who receives actionable alerts and how incidents are handled; monitor critical workflows and post-release health.

**Evidence:** Runbook, ownership and signal checks.

## OPS-005 � SHOULD � Resilience

Apply bounded queues, retries, resource limits, graceful degradation and safe defaults where failure analysis supports them.

**Evidence:** Failure simulations or design rationale.
