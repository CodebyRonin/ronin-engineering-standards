# Performance and cost

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## PERF-001 — SHOULD — Measure first

Set practical performance targets for important journeys and measure realistic workloads before optimization.

**Evidence:** Baseline and comparison evidence.

## PERF-002 — MUST — Bound resource use

Bound user-controlled work, memory, concurrency, batch sizes or request rates where unbounded use can cause material cost or availability harm.

**Evidence:** Load or boundary tests and resource configuration.

## PERF-003 — SHOULD — Cost awareness

Consider lifecycle cost, CI minutes, API calls, AI tokens, compute, storage and maintainability before introducing expensive designs.

**Evidence:** Cost/risk rationale for material changes.

## PERF-004 — SHOULD — Efficient defaults

Avoid obvious N+1 queries, redundant requests, excessive payloads and needless background work; cache only with understood correctness, privacy and invalidation.

**Evidence:** Profiles, query counts or review.

## PERF-005 — MUST — Costly external actions

Do not incur material unapproved spend, enable paid services or increase recurring limits beyond documented authority.

**Evidence:** Budget/approval and configuration evidence.
