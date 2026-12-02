# Remove RES from a project

This guide explains how to remove all or part of RES while preserving the project. It offers an optional risk assessment, skipping that assessment or cancelling removal.

This procedure applies to a project using RES or a reference workspace. Do not use it to delete the RES source repository.

## Copy this prompt

```text
Remove RES integration from this project, or only the parts I name.

First ask whether I want an optional uninstall risk assessment:
"Assess removal risks first (recommended), skip the assessment,
or cancel uninstall?"
Respect my answer. Cancel stops before any changes. If I skip the
assessment, continue the requested removal and record that choice.

Use the RES.md selection and additions record to identify exact owned
files, sections and matching update jobs. Keep removal reversible.
Preserve the application, project-authored content, useful safeguards
and the instructions and context the AI needs to continue work.
Keep populated checkpoints, task history, decisions, audits and test
evidence, even if RES created them or an old install list includes them.
Do not replace those records with blank templates during a reinstall.

Disable and verify matching automatic checks. Remove only the requested
RES additions, repair affected links, and verify the remaining setup.
Do not delete shared files wholesale, rewrite history, change licensing
or deploy. Report removed, retained, tested and blocked items honestly.
```

## The optional assessment

Offer three choices before any removal changes, unless a choice was already supplied:

- **Assess removal risks first (recommended):** perform the focused assessment, then continue the authorized removal with its findings.
- **Skip the assessment:** proceed with scoped removal and record that the optional assessment was declined.
- **Cancel uninstall:** stop; do not change files, settings, update jobs or integration status.

Wait for an explicit choice; a default selection or silence is not consent. Do not run a declined assessment under another name or repeatedly ask. If cancellation arrives after an already-authorized removal began, stop further changes and report what already changed; do not claim nothing happened or silently restore unrelated state.

When accepted, examine only dependencies affected by removal: AI instruction entry points, project goals and current work, useful decisions, commands, test/release requirements, source links and external jobs. Identify which knowledge is RES reference material and which is now project-owned. Recommend what to keep or move into existing project documents so the AI can continue. Report specific risks and the smallest corrective steps; avoid a whole-project audit or production-data investigation.

Complete accepted preservation steps within authority and disclose unresolved risks. Do not claim that a review guarantees future AI behavior. When declined, record "assessment skipped by user choice" without inventing an assessment result. Exact ownership checks and verification of the requested removal still apply; they are not a broader risk assessment.

## Keep the project's records

Removing RES removes its integration, not the project's knowledge of what it built and checked. Apply the [project-record protection boundary](../workflows/res-updates.md#protect-project-records), including when the optional assessment is skipped. Preserve populated checkpoints, task history, decisions, audits, test evidence, launch records and feedback regardless of their original template or folder.

Inspect current use before trusting a removal manifest. Keep project-owned or uncertain items out of deletion lists. Remove only exact RES-owned sections from shared files; preserve the rest and repair necessary pointers. A populated RES.md may also hold project choices and useful history: preserve that content in place or, when a move is necessary and authorized, in its existing project-owned home with verified links. Do not delete a mixed file as if it were only an upstream copy.

Record actual removal status without erasing prior work, clearing project blockers or rewriting historical findings. Changing or deleting project history requires a separate explicit project request; an uninstall, core overwrite choice or backup is not that permission.

## Perform the scoped removal

1. **Identify exact items.** Whole integration or named parts? Inspect RES.md, its setup diff and current changes. Distinguish removable reference material from populated project records, even when the old manifest lists both. Preserve unrelated work and a recovery reference. If ownership is unclear, keep the item and report it rather than guess.
2. **Stop automatic activity.** Mark the integration REMOVING and updates Off. Pause/remove only matching jobs within authorization and verify their state. Disable RES session-start hooks. An inaccessible service remains an unresolved action, not a successful removal.
3. **Detach shared instructions.** Remove only RES-owned lines in AGENTS.md, CLAUDE.md, Copilot configuration or shared handbooks. Preserve project-authored instructions, useful context and independently adopted rules. Retain useful practices as project policy when requested.
4. **Remove unused owned references.** Verify resolved exact paths lie inside the intended project. Preserve local edits and shared dependencies. Never delete by broad name matching or a directory name alone. For submodules, inspect unpublished/uncommitted work and use the normal version-control removal process.
5. **Keep project assets.** Tests, application code, security controls, history and release gates remain by default, even if RES helped create them. Changing those needs its own explicit scope and impact review. Historical RES mentions need not be erased. Keep required copyright and license notices for any RES material retained.
6. **Verify and finish.** Compare the removal diff with the preservation baseline: confirm project records and their content remain, apart from identified integration metadata and a factual removal note. Preserve concurrent edits. Check affected imports, links, remaining entry points and external job state. Run applicable checks for the actual changes. Report the assessment choice, exact removals, retained items, actual verification and blockers once in the existing PR/task record.

Delete the RES-only entry file last. If an unresolved external job needs its stop signal, keep a minimal REMOVED marker and disclose incomplete external cleanup. Update any required-check setting that refers to a removed RES-only workflow with proper authority; do not disable unrelated checks to make removal pass.

## Fresh reinstalls

A fresh copy replaces RES reference material, not project records. Stage and verify the pinned replacement and its installation steps before removing the active copy. Keep recovery available until the replacement is verified; on failure, preserve or recover the prior integration without overwriting newer work and report the actual state.

Reuse the existing checkpoint, decisions and historical evidence during adoption. Do not recreate them from fresh templates. Preserve confirmed scope and update preferences unless the owner changes them; verify restored matching jobs without duplicating them. An uninstall-and-reinstall request does not expand ownership or authorize deleting project history.

## Partial removal and recovery

For one module, update the single selection record and affected references, identify required dependencies, and remove cached files only when owned and unused. Do not erase historical failures or claim they passed because scope changed.

Restore integration from the recorded patch/commit without overwriting newer work. Restore schedules only when requested and verify them separately. There is no universal deletion script because projects merge instructions differently; the entry file, additions record and prompt make removal precise.
