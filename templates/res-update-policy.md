# RES update choices and latest result

Use these fields in PROJECT.md or an existing policy record; create a separate file only if useful. Follow [RES update checks](../workflows/res-updates.md). A filled template is not a registered schedule.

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
- Candidate adoption authority: [who approves a specific revision]
- Schedule verification: [registered configuration read back, read-only trial result, evidence]
- Scheduling state: [NOT CONFIGURED / CONFIGURED, RUN NOT VERIFIED / VERIFIED / OFF, VERIFIED / PAUSED / BLOCKED]
- Remaining setup action or limitation:

A session-start check cannot run while no session is active. Off means no background or session-start checks; one-off checks remain available on request. Verify that any previously configured matching job is disabled before reporting OFF, VERIFIED. Map an existing manual-only preference to Off. Keep a reusable task prompt with the scheduler, using the workflow's task text and the actual project/policy paths.

## Latest check

- Last attempt / timezone:
- Last successful check:
- Adopted revision checked:
- Upstream ref / observed candidate full commit / version:
- Result: [CURRENT / UPDATE AVAILABLE / REVIEW PENDING / DEFERRED / CHECK FAILED / NOT VERIFIED]
- Last reported candidate / proposal link / owner decision:
- Relevant impact, changed rules or remaining uncertainty:
- Next scheduled or session-due time: [none when Off]
- Next action / owner:

Keep this record compact. Link earlier run evidence instead of duplicating history. Retain the last successful timestamp when a later attempt fails; a failed lookup does not establish that the project is current.
