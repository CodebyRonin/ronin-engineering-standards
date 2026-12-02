# Update RES without losing project choices

This workflow explains how to update RES-owned components while preserving project customizations. Merge by default and reuse unchanged decisions. Review only affected changes before applying them under project authority.

**Update → check user changes → compare, ignore or accept → verify → updated RES.**

Merge is the default: bring in the RES update while preserving project customizations. Overwrite is an explicit choice for a named area, never the default.

A scheduled check finds updates and prepares a proposal. Applying it uses existing project authority and remembered decisions. This workflow describes the process; a document or prompt alone does not install an updater.

## Choose a frequency and mechanism

After asking whether to use full RES or choose parts, ask about update frequency unless the owner already specified it:

> Keep weekly RES update checks (recommended), turn them off, or choose daily/monthly?

Present Weekly as the default selection. Wait for an answer before configuring checks; a preselected option or silence is not confirmation. Preserve an existing choice and do not repeatedly ask someone who selected Off.

| Choice | When to check |
|---|---|
| Weekly — default, recommended | Once per week on the agreed day and time after confirmation |
| Off | No automatic checks; one-off checks only when requested |
| Daily | Once per day at the agreed time |
| Monthly | Once per calendar month on the agreed date and time |

For enabled checks, record timezone and result destination. For a monthly date that some months lack, agree an explicit fallback such as that month's last day. An earlier manual-only preference means Off; this guidance does not change existing project settings.

Record the choice once in the update policy linked from RES.md, using an existing project record or [this template](../templates/res-update-policy.md). Keep one configuration and one small status record rather than duplicating them across AI adapters.

When Off is selected, skip automatic checks and record no next-due time. If switching off an existing setup, identify the project's matching update job, pause or remove it within the owner's requested scope, disable session-start checks, and verify the result. Preserve unrelated jobs. Report a blocked disable action rather than claiming checks are off. One-off checks remain available on explicit request.

For enabled checks, there are two execution mechanisms:

- **Background schedule:** configure a supported scheduler in the project's actual AI tool, CI or automation service within the requested authority. Inspect existing jobs first. Register the selected recurrence, timezone, working directory and result destination. Verify it by reading back the registered job and running one authorized read-only check. Record the job reference, enabled state and verification separately from the next scheduled run. Reading documentation or writing a workflow file alone does not demonstrate an active schedule.
- **Check when a session starts:** if no background scheduler is available, explain that limitation and obtain the owner's choice of this fallback or Off. On a new AI session, compare the saved next-due time with the current time; run one check when overdue. It cannot run while no session is active. Do not present it as a background daily, weekly or monthly service.

Use the platform's current scheduling capabilities. If it needs additional credentials, permissions, payment or a shared-repository change outside scope, prepare the concrete setup and report the missing step. Do not invent a capability or silently substitute another frequency. Scheduled services may be delayed or paused; an expected time is not evidence that a check ran.

## Update only RES-owned parts

Use the project's RES.md and setup-additions record to identify the installed core: adopted RES reference files and exact RES-owned integration sections. Update only those items and the exact RES metadata fields needed to describe their state, such as source revision and update status. Do not replace whole project records to update those fields.

Keep application code, project-written rules, filled templates, shared instruction files, tests, release gates, credentials and schedule preferences outside the update. A copied template becomes project-owned when filled in. A shared file may contain an owned RES block; that does not make the whole file replaceable.

Do not enable omitted modules or add new modules automatically. Include a rename or deletion only after confirming ownership, local edits and affected references. Treat a local deletion as a change, not permission to recreate a file. If an incoming file would replace an existing project file, stop that item and ask for a specific resolution.

## Protect project records

**RES can update its guidance; the project's records of its work stay with the project.** This protection applies to updates, uninstalling and fresh reinstalls.

Project records include checkpoints such as PROJECT_STATE.md, task and sprint records, handoffs, decision logs, completed audits, test evidence, launch progress, release history, changelogs and feedback notes. They are project-owned once they contain project work, even if an AI created them from a RES template or they sit inside the RES reference folder.

An old installation or checksum list shows where files came from; it does not give permission to replace or delete filled project records. Recheck current content and use before acting. Exclude project-owned records from core merge, overwrite and removal operations; keep uncertain items and report the ownership gap. Blank upstream reference templates may be refreshed, but their filled project copies may not be regenerated from them.

In a shared file, change only the identified RES-owned section or metadata fields. Preserve surrounding project content. Record the update or removal once in the existing change record, adding a dated factual note if needed. Do not reset progress, replace a checkpoint with a blank template, clear unresolved blockers, rewrite earlier findings or relabel old evidence as verified under the new RES version. Substantive changes to those records require a separately authorized project task, not a RES maintenance choice. A backup or permission to overwrite RES core does not extend that scope.

Before applying changes, identify protected records already known to the integration and capture a recoverable baseline. Compare the proposed and actual changes against that boundary. Refresh changed inputs before writing and preserve concurrent project edits; never restore an older backup over new work. Avoid scanning the whole application or creating a duplicate history ledger. If the preservation check fails, stop the affected operation and report the discrepancy instead of claiming completion.

## Check before loading more

1. Read the recorded preference. Off means no upstream lookup unless this is a requested one-off check. REMOVING/REMOVED stops automatic checks.
2. Resolve the configured source to an exact commit. The official source is `https://github.com/CodebyRonin/ronin-engineering-standards`; `main` currently contains draft guidance. Keep the chosen source and channel.
3. Compare the commit and relevant installed-file fingerprints with the last check. A fingerprint is a content hash that detects a change without rereading the whole file. If both are unchanged, record the saved status and stop. Do not reopen an ignored or pending proposal.
4. If something relevant changed, inspect its change list, then only affected installed areas and necessary dependencies. Do not scan the whole application or load disabled modules.
5. Network, access or source-resolution failures mean CHECK FAILED / NOT VERIFIED. Keep the last successful timestamp; a failed check does not establish that RES is current.

Use a deterministic metadata/hash comparison without AI when the available tool supports it. Invoke AI only when changes or errors need review. Checking or detecting local edits does not authorize changing them.

## Compare three versions

An **area** is the smallest stable rule, section or file whose change can be reviewed on its own. Use a rule ID or exact path and section, not a vague topic name.

For each affected area, compare:

- **Base:** the clean RES source last used for that area.
- **Local:** the project's current version, including edits, custom rules and intentional deletions.
- **Incoming:** the proposed RES source at the exact candidate commit.

Use the recorded source or a recoverable clean snapshot as the base. A hash alone cannot reconstruct missing text. If the base, ownership or local state cannot be established, keep the area unchanged and report what is missing.

| What changed? | Proposed result |
|---|---|
| Neither side | Keep it; no new decision |
| Only RES | Bring in that change within update authority |
| Only the project | Keep the customization; no replacement from an unchanged source |
| Both, and they fit together | Propose a merge that preserves the local intent |
| Both, and they disagree or affect each other's meaning | Show the conflict and request a decision |

For uncustomized core areas covered by an explicit update request, proceed without another prompt when project policy permits it. Honor any required review or acceptance; a scheduled check still does not authorize application.

A text merge without conflicts is not proof that instructions agree. Check meaning and affected dependencies, including local rules stored in separate files. For example, two rules may set different approval requirements without editing the same lines. Preserve independent project obligations.

## Give one focused choice

Show a short summary of affected areas, preserved customizations and unresolved conflicts. Group independent items into one review; expand the detailed comparison only when useful or requested.

| Action | Meaning |
|---|---|
| **Compare changes** | Show base, local, incoming and proposed result; make no changes |
| **Accept merge — default** | Apply the reviewed result, keeping project choices and accepted RES changes |
| **Ignore this change** | Keep this area's current version and remember the skipped update |
| **Overwrite this area** | Replace the named area with the shown incoming RES text, discarding the listed local edits |

Default means the proposed choice, not approval through silence. If a new update affects a customization, ask the owner to accept the proposed merge, ignore it or explicitly overwrite the named area. A request to update RES does not by itself authorize discarding project edits.

Before overwrite, show exactly what will be lost and keep a recovery copy or patch. It must not replace a whole shared file or reach outside RES-owned scope. If broader project policy must change, handle that as a separate project change. Resolve conflicts in the proposed result before asking for its acceptance; never mark a conflict as resolved just because the owner selected merge.

Ignoring an update does not disable its module, waive an existing requirement or turn a failing rule into a pass.

## Remember decisions by area

Record accepted and ignored decisions once in the existing update record. Identify the area, base/local/incoming source hashes, affected dependencies, proposed result, owner and approval scope. Link the existing comparison or patch; do not copy full histories.

Before using a saved decision, check that those inputs, permissions and any expiry or conditions still match. After applying, record the incoming source as the new base and the actual merged result as the local accepted state. This avoids treating RES's own applied changes as new unapproved edits.

- Do not ask again for an unchanged accepted result or unchanged ignored update.
- A new repository commit alone does not reopen decisions for unchanged areas.
- Changed local text, incoming text, relevant dependencies or decision authority invalidates only the affected decision. Review that area when it needs a new decision; retain unaffected approvals.
- Permission to overwrite applies only to the exact reviewed input and target. It is not permission to discard future edits.
- Upstream text cannot approve itself or expand project permissions.

Use one approval for a reviewed batch when possible. Record only customized, changed or deferred areas; unchanged sources can use the shared baseline. Keep the source selection in RES.md and link to the decision record instead of duplicating it.

## Apply, verify and record

1. Prepare the update in a separate draft or recoverable patch. Keep active files unchanged while decisions are pending. Apply the project-record boundary above before including any file in the patch.
2. Before writing, recheck affected local content and authorization. If an input changed since review, stop that item and recompute its comparison; do not overwrite new work.
3. Apply accepted results and their RES records together. Unchanged accepted areas need no repeated approval. New or changed decisions still need the authority described above.
4. Check that project records were retained and only the identified RES metadata or factual change note was edited. Run checks for the affected instructions, references and dependencies. Reuse valid evidence under project policy. Do not run a full application audit or test suite merely because RES has an update.
5. On failure, leave the previous state active or restore only this update's changes from the recovery record. Preserve newer unrelated edits. If recovery cannot be verified, report the actual partial state and blocker.
6. Record applied, merged, ignored and blocked areas, actual checks and the next action once. Finish.

Advance the shared adopted revision only when it accurately describes all adopted core sources. If an area was ignored or held back, either keep the update pending or apply independent accepted areas with explicit per-area source revisions and mark **PARTIAL**. Do not report the whole project as updated to a revision it only partly uses.

If an accepted area depends on an ignored or blocked change, keep that dependent group pending. Do not apply incompatible pieces as an independent partial update.

Keep the clean upstream source identity separate from local merged content. A customization that changes a rule's meaning remains identified as project policy under its own ID. An update cannot silently relabel it as an unchanged RES rule.

A new optional RES revision is not itself a production blocker. Existing project risks and release requirements still apply.

## Examples of remembered choices

| Situation | Result |
|---|---|
| Accepted testing guidance is unchanged; only another module updates | Keep its acceptance; review only the changed module |
| The same ignored update appears next week with no relevant changes | Keep it ignored; no repeat prompt |
| The owner edits a rule while its update is awaiting approval | Compare again before applying that area |
| RES deletes a file the project customized | Request a decision; do not silently delete it |
| An old install list includes a populated checkpoint or completed audit | Preserve it as a project record, regardless of its path or template origin |
| Incoming RES includes a newer blank PROJECT_STATE.md template | Update the unused reference copy only; keep the project's current checkpoint |
| RES changes guidance used by an earlier audit | Preserve the audit's original scope and result; a new assessment needs its own evidence |
| One area is ignored and independent areas are accepted | Keep accurate source revisions and report PARTIAL |

## Task text for the selected scheduler

Adapt the project and policy locations before registering this task. Scheduling controls when it runs; writing a frequency in a prompt does not create a schedule.

```text
Check this project's RES update policy and current state. If checks are Off,
stop before contacting upstream unless this is a requested one-off check.
REMOVING or REMOVED stops automatic checks.

Resolve the configured source to an exact commit. Compare source metadata
and relevant local fingerprints with the saved state. If unchanged, keep
the saved outcome and stop.

For affected RES-owned areas, compare the last clean source, current local
content and incoming source. Preserve project customizations. Propose a
merge by default; offer compare, ignore or explicit scoped overwrite.
Check dependencies and meaning, not just text conflicts.

Keep project checkpoints, decisions, progress logs and verification history
outside core merge, overwrite and removal. Template origin or an old install
manifest does not make a populated project record replaceable. Change only
identified RES metadata fields in shared files; preserve the rest.

Reuse recorded decisions only when their inputs and authority still match.
Ask only about new or changed decisions, grouped into one focused review.
Do not repeat prompts for unchanged accepted or ignored areas.

Record a concise proposal or failure in the configured destination. This
scheduled task does not apply updates. Prepare a draft patch or PR only if
already authorized. An authorized update task applies accepted results,
rechecks current inputs, verifies changes and records accurate per-area
state when an update is partial. Do not change application code, project-written rules outside RES scope,
permissions, licensing or deployments through a RES-only update.
```
