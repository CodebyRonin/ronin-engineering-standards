# Version control and review

Use this file when saving, reviewing or publishing code changes. A revision is a particular saved version; a diff shows what changed.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## GIT-001 — MUST — Protect work

Check the repository's current revision and unsaved or uncommitted changes before editing. Do not discard another contributor's work, rewrite shared history, or delete protected branches or tags without explicit authorization.

**Evidence:** Status, branch and diff evidence.

## GIT-002 — MUST — Traceable change

Keep changes small enough to review and connected to their stated task. Record significant changes, test evidence, risks and relevant issues in commits or change records.

**Evidence:** Commit/PR history.

## GIT-003 — MUST — Review before release

For T2 or T3 changes, use a documented review process. Protect release branches or apply equivalent controls. Consequential T3 changes require a reviewer independent of the implementation.

**Evidence:** Review records and protection or equivalent evidence.

## GIT-004 — MUST — Resolve findings

Resolve review findings that block release. Recheck evidence after significant changes to the reviewed revision. Never claim a reviewer approved something they did not approve.

**Evidence:** Resolved review and final revision checks.

## GIT-005 — SHOULD — Focused commits

Prefer small coherent changes and descriptive commit messages; avoid unrelated churn.

**Evidence:** Diff review.
