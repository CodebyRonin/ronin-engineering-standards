# Launch plan and readiness record

This template records the milestones, required checks and evidence for an initial launch. Use it only when that launch is still ahead, the guidance is in scope and no equivalent plan exists. Already launched projects keep their release history and current release process.

Use one authoritative plan; link existing roadmap, acceptance and release records instead of copying them. Scale detail to risk. This template implements [project lifecycle controls](../standards/project-lifecycle.md) alongside [release controls](../standards/ci-cd-and-deployment.md).

## Agreed launch outcome

- Creator vision / assessment:
- Accountable launch authority:
- Smallest useful launch outcome / observable success:
- In scope / explicit non-goals:
- Current product version / authoritative source:
- Adopted RES version and commit (separate from product version):
- Intended environment or audience / supported platforms:
- Exact candidate / how it becomes the final published release:
- Blocker criteria / relevant risk thresholds:
- Accepted areas to keep stable / reasons to reopen them:
- Definition of launch complete, including post-launch checks:
- Confirmation of scope and gates / owner / date:

## Ordered milestones

| Milestone and outcome | Dependencies | Owner | Authorization / scope link | Acceptance evidence | Status / next step |
|---|---|---|---|---|---|
| [small end-to-end outcome] | [prior gate or none] | [role] | [decision] | [observable result] | [proposed / authorized / in progress / validated / accepted / released] |

A milestone is not automatically a version number. Proposals do not authorize implementation.

## Required checks and approvals

Record PASS, FAIL, NOT VERIFIED, justified N/A, or EXCEPTION with a scoped waiver link. A required gate remains blocking until passed or its triggering condition is genuinely absent. EXCEPTION is disclosed separately and is not evidence of passing a still-required launch gate.

| Gate / applicable rule | Required before rollout or after launch? | Owner / acceptance criterion | Candidate, environment and dated evidence | Result / blocker / next action |
|---|---|---|---|---|
| Core user journey and creator acceptance | [phase] | [observable criteria] | [evidence] | NOT VERIFIED |
| Required tests, review and dependencies | [phase] | [checks] | [evidence] | NOT VERIFIED |
| Security, privacy and applicable obligations | [phase] | [risk-specific gates] | [evidence] | NOT VERIFIED |
| UX / accessibility / supported devices | [phase or justified N/A] | [scenarios] | [evidence] | NOT VERIFIED |
| Recovery and operational readiness | [phase] | [proportionate recovery, support and health checks] | [evidence] | NOT VERIFIED |
| Authorized rollout and post-launch verification | [both, distinguish results] | [actual target and critical behavior] | [evidence] | NOT VERIFIED |

Adapt rows to the project. A staging pass does not prove production, and automated tests do not substitute for required owner acceptance. Map legally required and non-waivable obligations explicitly; do not copy another project's exceptions.

## Blockers and later work

| Finding | Blocker or optional follow-up, with reason | Owner | Resolution / evidence | Due date or review trigger |
|---|---|---|---|---|
| [finding] | [classification] | [role] | [action] | [date/trigger] |

Record scope or gate changes with owner, reason, risk and date; do not remove a failed gate to manufacture readiness. Optional improvements stay discoverable without holding the launch open indefinitely.

## Launch result and final 1.0.0 decision

- Authorized rollout decision / scope / source:
- Actual delivered candidate, build output, environment or audience and date:
- Post-launch checks / results / observation period required by this project:
- All applicable required gates passed; all launch blockers resolved: [evidence or NOT VERIFIED]
- Owner acceptance of completed launch / date:
- Final build output/version mapping and affected packaging checks:
- Decision: HOLD / READY FOR FINAL 1.0.0 PUBLICATION / PUBLISHED:
- Final immutable tag/release and publication evidence (only after completion):
- Remaining optional work and owners:

Before completion, keep a 0.x or explicitly marked prerelease identity. Failed rollout or incomplete verification means HOLD, followed by recovery or a focused corrective task. Never rewrite a published version or tag.
