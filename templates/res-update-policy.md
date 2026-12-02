# RES update choices and latest result

This template records update preferences, remembered choices and the latest RES update result. Keep it in an existing project record when possible. Filling it in does not create a schedule.

Follow [RES update checks](../workflows/res-updates.md) when completing or using this record.

## Owner's choice

- Source repository: https://github.com/CodebyRonin/ronin-engineering-standards
- Upstream ref/channel to check: [e.g. main; currently draft, not an accepted release]
- RES entry point: [revision and selections stay there; do not duplicate]
- Update question, after the full-RES-or-parts choice: [Weekly (default, recommended) / Off / daily or monthly; preserve an existing preference]
- Confirmed frequency: [weekly / daily / monthly / off; no answer means NOT CONFIGURED, not automatic weekly activation]
- Local time / timezone:
- Weekly day or monthly date / short-month fallback, if applicable:
- Mechanism: [background scheduler / due check at session start / off]
- Scheduler/tool and project/workspace:
- Existing job reference / enabled state: [or N/A with reason]
- Result destination and who reviews: [existing report, task or approved PR destination]
- Allowed output: [report only / isolated draft patch / draft PR; no automatic adoption]
- Owner decision and scope / date:
- Update decision authority: [who accepts changed areas; reuse valid existing approval]
- Default update action: [MERGE; preserve project customizations; overwrite requires an explicit choice for the shown area]
- Core ownership and clean source baseline: [link to RES.md and setup record; do not duplicate the inventory]
- Protected project records / preservation evidence: [link to the existing index and relevant diff; exclude populated records from core replacement]
- Review and recovery record: [existing comparison, patch or PR; exact inputs and authorized scope]
- Schedule verification: [registered configuration read back, read-only trial result, evidence]
- Scheduling state: [NOT CONFIGURED / CONFIGURED, RUN NOT VERIFIED / VERIFIED / OFF, VERIFIED / PAUSED / BLOCKED]
- Remaining setup action or limitation:

A session-start check cannot run while no session is active. Off means no background or session-start checks; one-off checks remain available on request. Verify that any previously configured matching job is disabled before reporting OFF, VERIFIED. Map an existing manual-only preference to Off. Keep a reusable task prompt with the scheduler, using the workflow's task text and the actual project/policy paths.

## Remembered area decisions

Keep this in the existing update or change record. Add entries only for changed, customized or ignored areas. Use exact rule IDs or paths and sections. Unchanged areas use the shared source baseline.

| Area | Comparison and decision | Accepted state or skipped update | Owner / authority / date |
|---|---|---|---|
| [rule ID or path and section] | [link to base, local, incoming, dependency hashes and proposed result; accept merge / ignore / overwrite] | [applied result and new clean base, or exact ignored input] | [decision source and any limits] |

Compare current inputs with the saved record before reuse. If an approved update was applied, compare against its recorded resulting state so the update does not invalidate its own acceptance. A new commit alone does not reopen an unchanged area. Changes to relevant content, dependencies, permissions or approval conditions require a new decision only for the affected area. Never reuse overwrite permission for different edits.

Link per-area source overrides from RES.md when only part of an update is applied. Keep details and history in the existing comparison or PR; do not create a second module selection list.

## Latest check

- Last attempt / timezone:
- Last successful check:
- Adopted revision checked:
- Upstream ref / observed candidate full commit / version:
- Result: [CURRENT / UPDATE AVAILABLE / REVIEW PENDING / DEFERRED / PARTIAL / CHECK FAILED / NOT VERIFIED]
- Last reported candidate / proposal link / owner decision:
- Applied / merged / ignored / blocked areas: [only changed areas; link to decisions]
- Relevant impact, changed rules or remaining uncertainty:
- Next scheduled or session-due time: [none when Off]
- Actual verification / recovery result: [or NOT VERIFIED; do not imply a check-only task applied anything]
- Next action / owner:

Keep this record compact. Update its relevant fields without regenerating the filled record from a new template. Link earlier run evidence instead of duplicating history. Retain the last successful timestamp when a later attempt fails; a failed lookup does not establish that the project is current. PARTIAL means source revisions differ across areas; do not label the whole installation updated to the candidate. CURRENT describes source freshness, not compliance or absence of project customizations.
