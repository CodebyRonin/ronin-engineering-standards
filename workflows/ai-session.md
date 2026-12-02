# Efficient AI sessions and shared project memory

Use this routine when a person or coding agent starts, resumes or hands off project work. It applies `AI-001`, `AI-006` through `AI-011`, `DOC-004`, `TEST-008` and `REL-009`; it does not replace the [canonical controls](../standards/README.md).

## Start with a short, accurate orientation

1. Read project instructions and the contract. Identify the authorized task, workspace, branch, stop points and relevant standards. Check the current diff so existing work is not mistaken for your changes.
2. Read the current checkpoint or newest handoff. Open linked decisions and relevant code as needed. Use targeted searches; avoid loading long transcripts, all historical handoffs or every module by default.
3. Verify facts needed for the task. Before consequential actions, refresh branch/revision, checks, deployment target and authority from actual sources. Do not query every service or production environment for a routine local edit.
4. Follow the project's [RES update policy](res-updates.md), if configured. Off disables automatic checks, including at session start. Run a due check only when an enabled session-start mechanism is selected; do not duplicate an existing background job. Check metadata before loading changes and leave active governance unchanged pending an approved upgrade.
5. State a short plan and completion criteria when warranted. Reuse established commands and solved environment notes after checking that they still apply.

## Keep three kinds of information distinct

| Information | Where it belongs |
|---|---|
| Stable rules, architecture and significant decisions | Project instructions, handbook or decision record; link rather than duplicate |
| Current task, blockers and next step | A short [PROJECT_STATE.md](../templates/PROJECT_STATE.md) or existing handoff |
| Detailed test output, CI logs and release evidence | Existing evidence system; link from the checkpoint |

A useful checkpoint is often a few hundred words. That is a working target, not a reason to omit material risk. Keep the current summary at the top; link or archive older detail without destroying required records. Update after meaningful progress or a handoff, not every tool call. Use relative paths and dates/revisions for observations. Do not store credentials, personal records or raw private production logs.

## Work in bounded steps

- Inspect relevant implementation before proposing a second system. Expand inspection when evidence requires it.
- Prefer concise tool results and relevant log excerpts. Record a finding once with its source rather than copying it into multiple files and reports.
- Use focused tests while iterating. Run broader checks required by the project's verification plan at the appropriate gate.
- Before expensive scans or repeated retries, identify the uncertainty they resolve. Repeated failure without new evidence calls for a changed approach or a blocker report.
- If delegation is authorized and useful, assign bounded independent work with relevant context; avoid duplicate investigations and concurrent edits to the same worktree.
- Do not rerequest permission already clearly granted for an unchanged action and target. Recheck when scope, risk, candidate or authorization conditions change.

## Reuse evidence carefully

Follow the [verification plan](../templates/verification-plan.md). A prior result is useful only when relevant code, dependencies, configuration, environment and required freshness still match, and the project permits reuse. Link the original result and explain coverage. Uncertainty means the affected check runs or remains NOT VERIFIED.

A docs-only follow-up may reuse application test evidence if approved policy permits it and the diff cannot affect tested behavior. Applicable documentation checks still run. An authentication change does not inherit a pass because a previous commit was green. Deployment approvals, environment checks and post-release health checks have their own conditions; a generic “tests passed” note cannot replace them.

## Finish and make resuming easy

1. Compare outcomes with the request and gates. Once satisfied, finish; do not invent unrelated refactors, extra reports or repeated full-suite runs.
2. Update the current-state record with material facts, checked revision, evidence links, open risks, decisions and next step. Distinguish implemented, tested, released and proposed status.
3. Record already-authorized actions and remaining approval boundaries with source and scope. Notes do not grant or extend authority.
4. Give a concise outcome, verification, limitations and required next action. Later sessions read this record and reverify volatile facts before relying on them.

Evaluate efficiency using task time, repeated tool calls, CI reruns and available token usage across comparable work. Record measurement limits; a memory file alone does not prove savings.
