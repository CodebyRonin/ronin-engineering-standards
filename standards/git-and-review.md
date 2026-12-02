# Version control and review

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## GIT-001 — MUST — Protect work

Inspect repository status and current revision; never discard another contributor’s uncommitted work, rewrite shared history or delete protected refs without explicit authorization.

**Evidence:** Status, branch and diff evidence.

## GIT-002 — MUST — Traceable change

Keep changes reviewable and attributable to scope; record material changes, test evidence, risks, and relevant issues in commits or change records.

**Evidence:** Commit/PR history.

## GIT-003 — MUST — Review before release

For T2/T3 changes, use a documented review process and protect release branches or use equivalent controls; T3 consequential changes require independent review.

**Evidence:** Review records and protection or equivalent evidence.

## GIT-004 — MUST — Resolve findings

Resolve blocking review findings and reassess evidence after material changes to the reviewed revision; no false reviewer approval.

**Evidence:** Resolved review and final revision checks.

## GIT-005 — SHOULD — Focused commits

Prefer small coherent changes and descriptive commit messages; avoid unrelated churn.

**Evidence:** Diff review.
