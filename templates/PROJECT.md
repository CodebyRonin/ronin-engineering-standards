# Project agreement

This template records how a project is built and run. Reuse an existing handbook or agreement and add only missing information. The fields are prompts, not a requirement to create another file.

Use `N/A — reason` only when the situation does not apply, and link to authoritative sections instead of duplicating them.

## Purpose and current state

- Project / purpose: [name, users, problem, success criteria]
- Project stage and evidence: [new / initial launch pending / launched / uncertain; independent of version]
- Existing policy map: [source paths, applicable RES concerns, evidence, gaps/conflicts and owners; reuse existing audit]
- Creator assessment / agreed vision: [existing brief or assessment path, decisions, feasibility and important unknowns]
- Product version / authoritative source: [preserve existing identity; use 0.0.1 when LIFE is adopted and no version exists; separate from RES version]
- Version policy / how builds and release labels match: [prelaunch candidates, compatibility increments, published releases that cannot be replaced; separately versioned data structures or components]
- Current delivery plan: [pending initial launch: existing launch gates; already launched: existing release process and next milestone; do not recreate launch history]

## People, rules and permissions

- Accountable owner / release authority: [names or roles]
- RES entry point: [RES.md or one existing equivalent; source revision, selection, extensions and setup/removal record live there]
- RES update details: [link to the single RES entry point and optional detailed check record; do not duplicate selections, revision or schedule preference]
- Risk tier and rationale: [T1/T2/T3]
- Adopted profiles / project-specific controls: [existing authority; do not duplicate the RES selection]

## Design and daily work

- Scope / non-goals: [boundaries]
- Architecture / authoritative data and business rules: [map and design-decision links]
- Data types / boundaries between levels of trust / applicable obligations: [inventory]
- Supported runtimes and environments: [local, staging, production or equivalent; versions and relevant differences]
- Setup and commands: [install, build, lint, type/static analysis, tests, security, run]
- Where to find instructions for each task: [short entry point, relevant handbook sections/rule IDs, current handoff, evidence; avoid full-history loading]
- How work continues between sessions: [who updates the checkpoint, when to save meaningful changes, where detailed evidence/history lives]
- Environment and secret management: [locations and responsible roles; never values]

## Checks, release and ongoing care

- Required gates / review / acceptance: [criteria and responsible approvers]
- Verification plan / reuse of check results: [real checks by change type, authoritative CI, allowed reuse, when earlier results expire or stop applying and policy owner]
- Branch and workflow effects: [development/release targets, automatic deploy triggers, manual operations and environments affected]
- Authorized agent actions and explicit restrictions: [allowed scope; production and destructive limits]
- Release policy and recovery: [approval, deploy, rollback/forward recovery, basic post-release checks and alerts]
- Cost and performance targets: [budget, response time, workload as appropriate]
- Work limits and completion: [search and retry limits that fit the task, meaningful checkpoints, finish criteria; retain required gates]
- UX/accessibility targets: [applicable standard, scenarios]
- Exceptions / findings register: [path; IDs, approvals, expiry]
- Operational ownership and incidents: [runbook, contacts or roles]
- Current adoption status: [current state, unmet mandatory rules, owners of fixes]

## Review

- Approved by / date: [owner / date]
- Next review trigger: [revision, risk, scope or environment change]
