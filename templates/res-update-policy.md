# RES update policy and current check

Use these fields in PROJECT.md or an existing policy record; create a separate file only if useful. Follow [RES update checks](../workflows/res-updates.md). A filled template is not a registered schedule.

## Owner's choice

- Source repository: https://github.com/CodebyRonin/ronin-engineering-standards
- Upstream ref/channel to check: [e.g. main; currently draft, not an accepted release]
- Adopted RES version / full commit / local snapshot:
- Cadence: [daily / weekly / monthly / manual; undecided means NOT CONFIGURED]
- Local time / timezone:
- Weekly day or monthly date / short-month fallback, if applicable:
- Mechanism: [background scheduler / due check at session start / manual]
- Scheduler/tool and project/workspace:
- Existing job reference / enabled state: [or N/A with reason]
- Result destination and who reviews: [existing report, task or approved PR destination]
- Allowed output: [report only / isolated draft patch / draft PR; no automatic adoption]
- Owner decision and scope / date:
- Candidate adoption authority: [who approves a specific revision]
- Schedule verification: [registered configuration read back, read-only trial result, evidence]
- Scheduling state: [NOT CONFIGURED / CONFIGURED, RUN NOT VERIFIED / VERIFIED / PAUSED / BLOCKED]
- Remaining setup action or limitation:

A session-start check cannot run while no session is active. Manual means no background schedule. Keep a reusable task prompt with the scheduler, using the workflow's task text and the actual project/policy paths.

## Latest check

- Last attempt / timezone:
- Last successful check:
- Adopted revision checked:
- Upstream ref / observed candidate full commit / version:
- Result: [CURRENT / UPDATE AVAILABLE / REVIEW PENDING / DEFERRED / CHECK FAILED / NOT VERIFIED]
- Last reported candidate / proposal link / owner decision:
- Relevant impact, changed rules or remaining uncertainty:
- Next scheduled or session-due time:
- Next action / owner:

Keep this record compact. Link earlier run evidence instead of duplicating history. Retain the last successful timestamp when a later attempt fails; a failed lookup does not establish that the project is current.
