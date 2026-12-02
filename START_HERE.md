# Start here: adopt RES without loading everything

This is a reading guide, not another standard. Canonical controls remain in [standards/](standards/README.md). Use one verified upstream commit throughout setup.

## First setup question

Ask: **Weekly update checks (default, recommended), Off, or daily/monthly?** Reuse an existing preference. No answer means no schedule activation. This question does not need a repository-wide audit.

## Inspect, then choose a path

Read the project's existing instruction entry point and current summary. Inspect version sources, relevant release records, ownership and current task. Use targeted reads; do not fetch production data merely to classify adoption.

| Observed project state | Setup path |
|---|---|
| New, with no established version | Assess the creator's idea; initialize `0.0.1` within setup scope |
| Existing, initial launch still pending | Preserve versions, accepted decisions and roadmap; fill relevant gaps |
| Already launched | Preserve release history and current operating rules; assess the next change and adoption gaps |
| Unclear or conflicting | Record uncertainty; confirm material facts before changing lifecycle/version policy |

Version number and launch state are separate facts. Existing governance can occur in any path. Read [assessment](workflows/project-assessment.md) for the selected path; do not restart a launched product's first-launch checklist.

## Read once for adoption, then target the gaps

Read [principles](PRINCIPLES.md), [governance](GOVERNANCE.md) and the [standards index](standards/README.md). Use the relevant sections of [ADOPTION.md](ADOPTION.md). Inspect applicable controls and existing evidence; do not claim full compliance from a partial assessment.

Reuse the existing handbook, agent entry point, commands, gates and handoff. Add missing information in place; copy a template only when no suitable record exists. A compact source map is enough to connect existing governance to RES.

Record the adopted revision or pending acceptance, relevant gaps, owners and one next step. Configure and verify the selected update mechanism using [update checks](workflows/res-updates.md); Off means no automatic checks.

## After setup

Do not repeat setup on every task. Start from the project's entry point and short current checkpoint, then load task-relevant controls and evidence using the [AI session workflow](workflows/ai-session.md). Keep the complete snapshot available without automatically importing it into every prompt. Already-read, unchanged material still in context needs no second fetch.
