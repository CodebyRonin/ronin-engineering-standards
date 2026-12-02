# Project assessment, versioning and launch

Use this file when assessing an idea, adopting RES, planning versions or preparing a first launch. Keep an existing project's versions, decisions and launch history.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## LIFE-001 — MUST — Assess the idea before implementation

Before building a new project:

1. Record the creator's goal, intended users, problem, observable success criteria, constraints, launch scope and what is excluded.
2. Assess whether it is feasible, important assumptions, risks, dependencies and the smallest useful result that works from start to finish.
3. Confirm important unclear points and scope decisions with the owner. Separate the creator's vision from implementation suggestions.
4. Record the agreed assessment and authorized next step.

For an existing project, assess its current state and gaps. Preserve its history; future ideas are not automatically authorized work.

**Evidence:** Owner-confirmed project assessment or equivalent existing brief, with decisions, uncertainties and next-step authority.

## LIFE-002 — MUST — Establish and preserve version identity

Inspect version files, tags and release records before assigning a version.

- If no product version exists, start at `0.0.1`. Otherwise preserve the existing version and published history.
- Record one authoritative product-version source, how builds and release labels map to it, and the version-change policy.
- Keep product, RES, data-schema and independent-component versions separate where they change on different schedules.
- Record compatibility effects before choosing a version increment. A task, milestone or AI session does not automatically require a version bump.
- Never move an existing release tag or replace published contents to hide a version mismatch.

**Evidence:** Initial-version inspection, authoritative manifest or VERSION file, release mapping and version policy.

## LIFE-003 — MUST — Earn the initial stable launch

For a project whose initial stable launch is still ahead, reserve final `1.0.0` for a completed launch.

Before rollout, define the required launch checks and approvals, acceptance evidence, what blocks launch, operational readiness and who can authorize launch.

Before publishing or tagging final `1.0.0`:

1. Complete the authorized launch to the intended environment or audience.
2. Pass all applicable required launch gates, including checks after launch.
3. Resolve all launch blockers.
4. Record the owner's acceptance of the actual result.

A plan, date, passing automated check, staging result or version edit alone does not establish launch completion. Use `0.x` or a clearly marked prerelease candidate while completion is pending.

Record justified N/A decisions and approved scope changes. An exception is not a pass and cannot satisfy a still-required gate. Do not silently move a blocker to later work.

Trace the final release to the verified candidate. Check affected version or packaging changes before publication. When adopting RES into an already launched project, preserve earlier releases and do not claim RES verified that earlier launch.

**Evidence:** Launch check record, candidate and target evidence, post-launch evidence, closed blockers, owner acceptance and final release record.

## LIFE-004 — SHOULD — Keep a bounded roadmap

Keep one plan from the creator's vision to launch: small ordered milestones, dependencies, acceptance criteria, owners and the work currently in scope.

Distinguish what is implemented, authorized, proposed or deferred. Link work and checks to the plan; update it when evidence or owner decisions change the approach. Keep detail proportionate and reuse existing planning records.

**Evidence:** Concise roadmap or milestone table linked to scope decisions, work and evidence.

## LIFE-005 — SHOULD — Stabilize accepted behavior

**Fix → test → owner acceptance → freeze.**

As launch approaches, preserve accepted behavior and prioritize fixes needed for agreed launch gates. Obtain owner acceptance where required before freezing an area.

“Freeze” means keep that accepted behavior stable. Reopen it for a regression, changed requirement, invalidated evidence or another recorded significant reason.

Put optional polish, unrelated redesign and future features in a follow-up list with owners. Stabilizing the project must not hide unresolved mandatory failures.

**Evidence:** Accepted baseline, reason for reopening, targeted regression evidence and deferred-work ownership.
