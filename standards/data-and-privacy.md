# Data and privacy

Use this file when collecting, storing, changing or sharing data. Protect both its privacy and its correctness.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## DATA-001 — MUST — Data minimization

Identify personal and sensitive data, why it is needed and who can access it. Collect only what is necessary. Use invented or appropriately cleaned test data.

**Evidence:** Data inventory and where test data came from.

## DATA-002 — MUST — Disclosure boundaries

Prevent unauthorized disclosure through APIs, exports, search indexes, logs, caches, metadata, backups and public views. Test that private fields are excluded where required.

**Evidence:** Field allowlists and privacy regression tests.

## DATA-003 — MUST — Lifecycle

Define retention, deletion, correction and export obligations for stored personal or customer data; implement applicable requirements and document backup limitations.

**Evidence:** Data lifecycle policy and verification.

## DATA-004 — MUST — Protect persistence

Restrict access to sensitive stored data and backups. Use encryption appropriate to the risk and control who can access its keys.

**Evidence:** Storage and key management review.

## DATA-005 — MUST — State integrity

For operations where duplicates or partial failure could corrupt important data, use appropriate transactions, coordination between simultaneous operations, uniqueness constraints and safe retries. Make repeat attempts safe through idempotency where needed: repeating the same operation must not create an extra effect.

**Evidence:** Concurrency, retry and failure tests.

## DATA-006 — MUST — Schema evolution

Version significant changes to the data structure. Test upgrades with representative data. Plan compatibility, backups, and either rollback or safe forward recovery. Do not make destructive migrations without approval.

**Evidence:** Migration test and recovery plan.

## DATA-007 — SHOULD — Efficient storage

Choose data types, indexes and queries based on measured usage. Avoid scans with no useful limit and copies of stored data without a justified purpose.

**Evidence:** Query plan or performance evidence.

## DATA-008 — MUST — Recovery

For stored data whose loss would matter, define acceptable recovery time and data loss, who owns backups, and how restoration is checked. Match verification to risk. For T3, exercise recovery before the relevant release.

**Evidence:** Backup status and restore evidence.
