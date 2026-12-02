# Performance and cost

Use this file when work affects speed, resource use or spending. Check the real cost and behavior before adding complexity.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## PERF-001 — SHOULD — Measure first

Set practical performance targets for important journeys and measure realistic workloads before optimization.

**Evidence:** Baseline and comparison evidence.

## PERF-002 — MUST — Bound resource use

Limit user-controlled work, memory, simultaneous operations, batch sizes or request rates where unlimited use could cause significant cost or make the service unavailable.

**Evidence:** Load or boundary tests and resource configuration.

## PERF-003 — SHOULD — Cost awareness

Before introducing an expensive design, consider its full cost: automated checks, API calls, AI tokens, computing resources, storage and ongoing maintenance.

**Evidence:** Cost/risk rationale for significant changes.

## PERF-004 — SHOULD — Efficient defaults

Avoid repeated database queries for each item in a list (the N+1 problem), duplicate requests, oversized responses and unnecessary background work. Cache only when correctness, privacy and when to refresh or discard cached data are understood.

**Evidence:** Profiles, query counts or review.

## PERF-005 — MUST — Costly external actions

Do not incur material unapproved spend, enable paid services or increase recurring limits beyond documented authority.

**Evidence:** Budget/approval and configuration evidence.
