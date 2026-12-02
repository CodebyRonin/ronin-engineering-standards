# Release checklist

Use this for the exact release candidate. Record a result and evidence for each applicable item; a tick alone is not evidence. A gate is a required check or approval.

Candidate commit/build output: [ ] · Target: [ ] · Owner: [ ] · Risk tier: [ ]

For each item record PASS, FAIL, NOT VERIFIED or justified N/A, plus evidence; valid waivers are EXCEPTION with the approval link.

- [ ] Scope and acceptance criteria verified against candidate; launch plan distinguishes blockers from optional follow-ups.
- [ ] Product-version source and build output/tag mapping checked; existing version history preserved and RES/schema versions distinguished.
- [ ] Branch, push/merge triggers, selected workflow and automatic deployment effects inspected and authorized.
- [ ] Required code review and security/dependency findings resolved or resolved or covered by a valid recorded exception.
- [ ] Required CI, tests and representative acceptance passed or validly excepted.
- [ ] Reused evidence is policy-permitted, traceable to candidate inputs and still current; affected or uncertain checks rerun or marked NOT VERIFIED.
- [ ] Configuration, target environment, build output identity and credentials verified.
- [ ] Migration, backup and recovery readiness confirmed; triggers and operator identified.
- [ ] External effects and rollout/feature flags reviewed where applicable.
- [ ] Explicit release approval or documented automated policy verified.
- [ ] Deployment actual result and version recorded.
- [ ] Smoke/health checks completed; recovery/escalation if required.

## Evidence and decisions

[Per-item results, candidate-to-evidence mapping, commands/links, reviewer/approver, dates, exceptions and remaining owner actions. Required unresolved gates block the affected release.]

## Initial stable launch only

When LIFE or an equivalent project policy applies, use the [launch plan](launch-plan.md) to separate rollout authorization from completed-launch acceptance. Keep a 0.x or explicitly marked prerelease identity until the initial launch is complete.

- [ ] All applicable required launch gates passed and launch blockers resolved, with evidence.
- [ ] Actual rollout/delivery and required post-launch checks complete for the intended environment or audience.
- [ ] Owner accepted the completed launch; waived work is disclosed and is not counted as a passed gate.
- [ ] Final 1.0.0 maps to the verified candidate; affected version/packaging checks passed before publication.
- [ ] Final immutable 1.0.0 release recorded only after the preceding conditions; otherwise HOLD.

Do not use this checklist to rewrite an already published release or to claim retroactive verification.
