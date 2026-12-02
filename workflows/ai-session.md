# Efficient AI sessions

This workflow helps an AI start, resume and finish work without repeatedly reading the whole project. Use a short checkpoint to preserve useful progress for the next session.

**Read the checkpoint → load relevant instructions → work → verify → save progress → finish.**

This workflow explains `AI-001`, `AI-006`–`AI-011`, `DOC-004`, `TEST-008` and `REL-009` within the project's selected scope; reading it does not enable disabled modules. Efficiency changes how context and evidence are retrieved; it does not waive requirements.

## Routine startup

1. Read the project's governing instructions, its single RES entry point and current checkpoint. REMOVING/REMOVED stops RES-specific loading and automatic checks. Identify scope, branch, existing work, source revision and approval boundaries.
2. Read relevant project sections, enabled pinned controls and affected code. Do not fetch disabled modules. Report missing coverage/dependencies and propose a scope change rather than enabling it automatically. Skip README, adoption guides, unused profiles and old handoffs unless this task changes setup or needs their evidence.
3. Reuse unchanged text already in active context. After context loss or a new session, reread the relevant sources; a saved summary is an index, not a replacement for mandatory controls. Do not fetch upstream merely to reread an unchanged local snapshot.
4. Verify facts that may have changed needed for the action. Check the current candidate, target, results and authorization before consequential work; do not query every environment for a local edit.
5. Follow update policy. Off means no automatic checks; an enabled session-start check runs only when due, and does not duplicate a background job.

## Choose relevant context

When switching tools or sharing work, follow [agent collaboration](agent-collaboration.md) if the project uses that workflow. Reuse the same checkpoint and authority; add task ownership only where concurrent work needs it.

This table suggests where to start; it does not limit which rules apply. Start with project instructions and enabled applicable controls. Consider affected domains without automatically loading or adopting disabled modules. Expand when investigation reveals another boundary.

| Task | Likely additional sources |
|---|---|
| Wording or documentation | Affected content, link/examples checks, relevant product claims |
| Behavior or bug fix | Architecture, code quality, testing, relevant UX/API/operations controls |
| Identity, permissions or data | Security, privacy/data, APIs, negative tests and applicable threat model |
| Dependencies or runtime | Supply chain, security, compatibility and verification policy |
| Deploy, migration or infrastructure | Release, data, operations, security, recovery and live authority |
| RES adoption or upgrade | RES.md and setup guidance, changed rules and existing policy map |

Store selected paths and rule references only in the project's RES entry point so later tasks do not rediscover them. Keep task-relevant rule text in context; links alone do not prove it was read.

## Keep overhead bounded

Use targeted searches and concise tool excerpts. Expand a scan or retry to answer a named uncertainty, not because more work is possible. Combine related questions, preserve established authority and avoid asking again for the same unchanged decision.

Keep the current checkpoint to a useful short summary with evidence links; update at meaningful progress or handoff, not every tool call. Use existing PR/task records for detail. Do not generate parallel handbooks, duplicate reports or a full compliance matrix for each change. Keep secrets and private production data out of shared notes.

Use focused checks while developing and retain applicable final gates. Reuse earlier results only under the project's approved policy, with matching inputs, sufficient freshness and links showing what was checked, when and where. Rerun affected or uncertain checks. A past green run does not prove current deployment state.

For unchanged source metadata and relevant local fingerprints, stop after the small status check. Reuse accepted or ignored area decisions only while their inputs and authority match. Follow the [update workflow](res-updates.md) for core-only comparison and merge; never replace project edits automatically. If automation can compare metadata and hashes without a model, prefer it; launch AI review only when changes or errors need investigation.

## Finish and measure honestly

After acceptance criteria and gates are satisfied, record outcome, evidence, blockers and next action once, then finish. Later sessions reverify facts needed for their actions.

Measure comparable tasks using available input/output tokens, repeated file reads, tool calls, CI reruns, time and review quality. Distinguish cold setup from routine sessions and update checks. Word counts describe document size, not actual token savings; provider caching and tool behavior vary. Reduce redundant work without hiding missed requirements or degraded outcomes.
