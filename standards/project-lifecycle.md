# Project assessment, versioning and launch

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## LIFE-001 — MUST — Assess the idea before implementation

Before implementing a new project, record the creator's intended outcome, intended users and problem, observable success criteria, constraints, launch scope and non-goals. Assess feasibility, material assumptions, risks, dependencies and the smallest useful end-to-end outcome. Confirm material ambiguities and scope decisions with the owner; distinguish the creator's vision from implementation recommendations. Record the agreed assessment and authorized next step. For an existing project, assess the current baseline and gaps without resetting its history or treating future ideas as authorized work.

**Evidence:** Owner-confirmed project assessment or equivalent existing brief, with decisions, uncertainties and next-step authority.

## LIFE-002 — MUST — Establish and preserve version identity

When a project has no established version, initialize its product version to `0.0.1`. Inspect manifests, tags and release records first; preserve an existing version and published history. Record one authoritative product version source, how release artifacts and labels map to it, and the version-change policy. Keep product, adopted RES, schema and independent component versions distinct where they have different lifecycles. Record compatibility impact before assigning a release increment; a task, milestone or AI session does not automatically warrant a version bump. Never move an existing release tag or replace published contents to conceal a version mismatch.

**Evidence:** Initial-version inspection, authoritative manifest or VERSION file, release mapping and version policy.

## LIFE-003 — MUST — Earn the initial stable launch

For a project whose initial stable launch is not complete, reserve the final `1.0.0` release for completion of that launch. Define required launch gates, acceptance evidence, blocker criteria, operational readiness and the accountable launch authority before rollout. Before publishing or tagging final `1.0.0`, complete the authorized launch to its intended environment or audience, pass all applicable required launch gates including post-launch checks, resolve all launch blockers, and record owner acceptance of the actual result. A proposal, date, successful CI run, staging result or version edit alone does not establish launch completion.

Use `0.x` or an explicitly marked prerelease candidate while completion is pending. Record justified N/A decisions and any approved scope changes transparently; an exception is not a pass and cannot satisfy a still-required gate. Do not silently relabel a blocker as later work. Trace the final release to the verified candidate; version or packaging changes require affected checks before publication. Preserve earlier releases when adopting RES into an already launched project; do not retroactively claim that its launch was verified.

**Evidence:** Launch gate register, candidate and target provenance, post-launch evidence, closed blockers, owner acceptance and final release record.

## LIFE-004 — SHOULD — Keep a bounded roadmap

Maintain one authoritative route from vision to launch: small ordered milestones, dependencies, acceptance criteria, owners and explicit current scope. Separate implemented behavior, authorized work, proposals and deferred ideas. Link implementation and validation to that plan, revising it when evidence or owner decisions change the path. Size the record to the project; reuse existing planning sources instead of duplicating them.

**Evidence:** Concise roadmap or milestone table linked to scope decisions, work and evidence.

## LIFE-005 — SHOULD — Stabilize accepted behavior

As launch approaches, protect accepted behavior and prioritize corrections necessary for agreed gates. Prefer fix, focused verification, owner acceptance where required, then freeze. Reopen an accepted area for a regression, changed requirement, invalidated evidence or another recorded material reason. Put optional polish, unrelated redesign and future features into an owned follow-up list; do not let stabilization hide unresolved mandatory failures.

**Evidence:** Accepted baseline, reason for reopening, targeted regression evidence and deferred-work ownership.
