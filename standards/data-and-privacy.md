# Data and privacy

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## DATA-001 � MUST � Data minimization

Identify sensitive and personal data, purpose and access; collect only necessary information and keep test data synthetic or appropriately sanitized.

**Evidence:** Data inventory and test data provenance.

## DATA-002 � MUST � Disclosure boundaries

Prevent unauthorized data exposure through APIs, exports, search indexes, logs, caches, metadata, backups and public projections; test private-field exclusions.

**Evidence:** Field allowlists and privacy regression tests.

## DATA-003 � MUST � Lifecycle

Define retention, deletion, correction and export obligations for stored personal or customer data; implement applicable requirements and document backup limitations.

**Evidence:** Data lifecycle policy and verification.

## DATA-004 � MUST � Protect persistence

Use appropriate access restrictions and encryption for sensitive stored data, including backups, with controlled key access.

**Evidence:** Storage and key management review.

## DATA-005 � MUST � State integrity

Use appropriate transactional or concurrency controls, uniqueness constraints, safe retries and idempotency for operations whose duplication or partial failure could corrupt important state.

**Evidence:** Concurrency, retry and failure tests.

## DATA-006 � MUST � Schema evolution

Version material schema changes; test upgrades against representative data; plan for compatibility, backup, rollback or safe forward recovery; prohibit unapproved destructive migration.

**Evidence:** Migration test and recovery plan.

## DATA-007 � SHOULD � Efficient storage

Choose explicit data types, indexes and query patterns based on measured access patterns; avoid unbounded scans or unjustified persistence duplication.

**Evidence:** Query plan or performance evidence.

## DATA-008 � MUST � Recovery

For durable data with meaningful loss impact, define recovery objectives, backup responsibility and restore verification appropriate to risk; T3 recovery must be exercised before relevant release.

**Evidence:** Backup status and restore evidence.
