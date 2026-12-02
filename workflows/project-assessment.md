# Assess the project's current state

This workflow identifies the project's current stage, version and working rules before planning changes. Use it to align a new idea or assess gaps in an existing project.

**Identify current state → preserve accepted work → find gaps → agree the next step.**

Use this workflow when LIFE is adopted or the project requests this assessment guidance. Apply [LIFE-001 through LIFE-005](../standards/project-lifecycle.md) within that scope; linked procedures do not automatically enable other modules. An existing product needs a review of its current state and gaps; it does not need its idea or first launch recreated.

## Establish three independent facts

Read existing instructions and the current summary first. Inspect relevant manifests, tags/release records, accepted decisions and current authority; use targeted evidence, not the entire history or production access by default.

| Fact | Record |
|---|---|
| Lifecycle | New / initial launch pending / launched / uncertain, with source |
| Version | Established product identity and policy / absent / conflicting; separate RES and schema versions |
| Governance | Existing authoritative sources, evidence and gaps; do not infer absence from filenames |

A live 0.x service may be a pilot or an accepted launch; a 2.x label alone does not prove a rollout. If evidence conflicts, record uncertainty and ask only for the decision needed to proceed. Keep safe independent setup moving; do not fabricate history.

## New project

Capture the creator's problem, intended users, desired outcome, constraints and smallest useful first launch. Assess feasibility, material assumptions, dependencies, risks and alternatives. Agree measurable acceptance and non-goals before implementation. Initialize `0.0.1` only when no version is established and setup authority permits it.

Use the [assessment template](../templates/project-assessment.md) only if no existing brief fits. Build small ordered milestones with dependencies, owners and gates in one [launch plan](../templates/launch-plan.md). Continue through [new-project setup](new-project.md) within authorized scope.

## Existing project, launch pending

Preserve its version, creator decisions, accepted architecture, current roadmap and working checks. Review only unresolved requirements, material assumptions and gaps relevant to the next milestone. Link the existing launch plan; add missing gates or evidence without restarting completed work. Keep future ideas distinct from authorized scope.

Apply initial-launch checks to the remaining work. Do not reset an existing prelaunch version to `0.0.1` or rewrite published candidates.

## Already launched

Record observed release identity, authoritative operating/release policy, current owners, next authorized outcome and known gaps. Map existing governance to applicable RES controls in the existing contract or audit record. Keep current protections until conflicts are explicitly resolved; do not overwrite them with generic templates.

Preserve established versions, release tags and acceptance history. Do not require a new `1.0.0` event, reopen first-launch acceptance merely for adoption, or pretend RES verified an earlier launch. Historical missing evidence remains NOT VERIFIED where relevant. Plan current risk remediation and future changes under the actual release process.

If the launched project has no established version after inspection, record that fact. Apply the `0.0.1` initial identity only within setup authority while retaining launched status; coordinate any package/runtime version edit through existing release controls. Adoption alone does not authorize a release.

## Finish with one useful record

Reuse the current brief or [assessment template](../templates/project-assessment.md). Record lifecycle/version sources, creator intent already established, governance reused, assessed scope, specific gaps/conflicts, owners and the next focused step. Distinguish a completed baseline from confirmed compliance. Do not generate an additional roadmap, checklist or report when existing records suffice.

Reassess on significant changes, not every AI session. For a pending initial launch, final `1.0.0` follows the [release workflow](release.md) and actual completed-launch evidence. For later releases, preserve the project's established compatibility policy. Version increments follow changes, not task counts.
