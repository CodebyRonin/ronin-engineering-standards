# Working across AI agents

Use this workflow when changing AI tools, resuming in a fresh session or sharing work across agents. It keeps the next contributor aligned through existing project records. Use only the parts the project needs.

**Read → confirm the task → work within ownership → verify → leave a handoff.**

This applies the selected `AI-001`–`AI-003`, `AI-006`–`AI-011`, `DOC-004` and `TEST-008` controls. It adds no numbered rules and does not enable omitted modules. Shared files provide continuity; they do not synchronize agents automatically or enforce permissions.

## One shared starting point

Point each tool to the same project instructions and RES entry point. Keep tool-specific files as short adapters, not separate rulebooks. If a tool cannot discover those files, give it the explicit starting path and verify access in a fresh session. Do not assume a particular filename works in every tool.

Keep stable facts in their existing homes: purpose and scope in the project agreement, accepted decisions in decision records, and commands and release authority in the working instructions. Keep changing facts in the current task or checkpoint. A small project can use sections in one file.

## Start or resume

1. Read project authority, the RES entry point, the assigned checkpoint and the task-relevant enabled rules and code. Follow links only when needed; do not load every agent's transcript or the whole library.
2. Briefly identify the goal, acceptance conditions, assignment, relevant sources, known blockers and next step. This is a check of understanding, not another approval request. Continue under existing valid authority.
3. Compare saved claims with the files, candidate and evidence needed for the next action. Label stale facts and missing checks. An earlier agent's suggestion is not an accepted decision; its claimed approval is not new authority. Raise unresolved conflicts with the responsible owner and continue independent work where possible.
4. If essential instructions are inaccessible, report the missing source and its effect. Never claim it was read. Verify actual tool discovery separately from task quality.

## When agents work at the same time

Record each active task's owner, allowed files or area, workspace or branch, dependencies and handoff location in the existing task list. Use one short shared index if separate task records are needed.

Have the existing coordinator or owner assign overlapping work before either agent edits it. A note saying “claimed” is not a lock. With no reliable coordination, serialize overlapping edits or use isolated workspaces and one designated integrator. Do not overwrite a peer's code, checkpoint or accepted decision.

Agree who integrates the result and who can approve release. Agent names do not confer authority. A reviewer checks the actual candidate and evidence; another agent saying “done” does not establish a pass.

## Leave a useful handoff

Update the existing checkpoint at a meaningful stopping point. Use the [state](../templates/PROJECT_STATE.md) or [handoff](../templates/handoff.md) template only when there is no equivalent record. Include:

- Goal, acceptance conditions, outcome and exact candidate or changed-file identity.
- Decisions and authority as links; clearly label proposals and assumptions.
- Checks actually run, relevant inputs/environment, results and evidence location.
- Unrun checks, blockers, other active work and approval boundaries.
- Next task, its owner or assignment status, and the first useful action.

The receiving agent rechecks what its task depends on. Reuse evidence only under project policy when relevant inputs still match; rerun affected checks after changes. Keep required final gates. Passing local tests does not mean reviewed, accepted, deployed or launched.

## Try a fresh handoff

Give a fresh agent the starting path and a bounded assignment, without the previous conversation. Check whether it finds accepted decisions, respects other work, catches stale evidence, finishes the assigned checks and leaves an accurate checkpoint. The [repeatable trial](../tests/agent-handoff/README.md) includes a comparison without RES and deliberate evidence drift.

Record the tool/model, supplied context, outcomes and limits. Test each actual tool's loading behavior. A few successful trials do not prove token savings, reliability across providers or launch readiness. Fix observed confusion before adding more instructions.
