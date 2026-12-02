# Code quality

Use this file when writing or changing code. The aim is clear, focused changes that preserve working behavior.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## CODE-001 — MUST — Scope discipline

Inspect related implementation and tests; preserve unrelated behavior and user changes; do not mix unrelated formatting, refactors or features into the change without approval.

**Evidence:** Focused diff and stated scope.

## CODE-002 — SHOULD — Readability

Use meaningful names, functions with clear responsibilities and predictable control flow. Use comments to explain reasons that the code does not make obvious.

**Evidence:** Code review.

## CODE-003 — MUST — Conventions

Follow documented project formatting, linting and language conventions; resolve new violations or record a valid exception.

**Evidence:** Configured formatter/linter or review evidence.

## CODE-004 — SHOULD — Duplication

Reuse existing behavior when it serves the same responsibility. Avoid duplicating business rules, but do not create shared abstractions before there is a real need.

**Evidence:** Inspection of analogous components.

## CODE-005 — MUST — Configuration

Keep settings that differ between deployments outside business logic, and keep secrets outside source code. Check required configuration at startup or at the point where it is needed.

**Evidence:** Config schema or startup check.

## CODE-006 — MUST — No concealed incompleteness

Do not present stubs, placeholders, disabled paths or fabricated results as functional behavior; track intentionally deferred work.

**Evidence:** Diff, acceptance tests and follow-up records.

## CODE-007 — SHOULD — Root cause

Reproduce defects where feasible, determine the cause and repair the responsible layer rather than adding brittle symptom-specific patches.

**Evidence:** Reproduction and regression test or documented alternative.
