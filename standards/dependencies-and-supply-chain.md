# Dependencies and supply chain

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## SUP-001 — MUST — Dependency review

Before introducing a dependency, review necessity, license compatibility, maintenance, security, trust and operational cost.

**Evidence:** Dependency decision and lockfile diff.

## SUP-002 — MUST — Reproducible inputs

Pin or lock dependencies and build tool versions where supported; protect integrity and use approved registries or sources.

**Evidence:** Manifest, lockfile and reproducibility evidence.

## SUP-003 — MUST — Vulnerability checks

Use appropriate dependency vulnerability checks for supported ecosystems; triage findings by exploitability, environment and severity. Distinguish runtime from development-only exposure without ignoring either.

**Evidence:** Audit output and triage.

## SUP-004 — SHOULD — Reduce footprint

Remove unused dependencies and unsupported runtime versions deliberately; prioritize deployed or explicitly supported environments.

**Evidence:** Inventory, usage search and compatibility evidence.

## SUP-005 — MUST — CI supply chain

Use trusted automation dependencies with immutable references where feasible, minimal workflow permissions, and protected handling of untrusted contributions.

**Evidence:** Workflow and runner review.
