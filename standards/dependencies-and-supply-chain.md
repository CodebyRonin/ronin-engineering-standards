# Dependencies and supply chain

Use this file when adding or maintaining packages, runtimes and build tools. These outside components form the software supply chain.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## SUP-001 — MUST — Dependency review

Before adding a dependency, review why it is needed, whether its license fits the project, who maintains it, its security and trustworthiness, and its running and maintenance costs.

**Evidence:** Dependency decision and lockfile diff.

## SUP-002 — MUST — Reproducible inputs

Where supported, pin or lock dependency and build-tool versions so builds use known inputs. Check input integrity and use approved package sources.

**Evidence:** Manifest, lockfile and reproducibility evidence.

## SUP-003 — MUST — Vulnerability checks

Run suitable dependency vulnerability checks for the supported tools and languages. Assess findings by whether they can be exploited, where the dependency runs and the severity. Distinguish production exposure from development-only exposure without ignoring either.

**Evidence:** Audit output and triage.

## SUP-004 — SHOULD — Reduce footprint

Remove unused dependencies and unsupported runtime versions deliberately; prioritize deployed or explicitly supported environments.

**Evidence:** Inventory, usage search and compatibility evidence.

## SUP-005 — MUST — CI supply chain

Use trusted dependencies in automation. Where feasible, identify exact versions with references that cannot change. Give workflows only the permissions they need and safely handle contributions from untrusted sources.

**Evidence:** Workflow and runner review.
