# Governance and applicability

## Choose the adoption scope

RES is modular. Installing files does not adopt every rule. Record the owner's commitment once in the project's RES.md, using [the template](../templates/RES.md):

| Choice | Commitment and description |
|---|---|
| Selected modules or rules | List enabled module paths or exact IDs at the pinned revision. Say "uses RES with the listed scope"; do not claim full-standard conformance. |
| Full standard | All canonical modules are in scope; each rule applies when its conditions are met. |
| Reference only | Borrow or adapt ideas under project policy; describe this as RES-inspired, not RES-conformant. |

Selected scope is the starting proposal for a new modular setup. Recommend a small suitable set based on project risks; the owner confirms it. Preserve any existing commitment until deliberately changed. Unresolved selections remain proposed.

Disabled modules are outside RES scope, not automatically loaded or marked N/A. N/A means an in-scope rule's trigger is absent. Omitted scope does not erase legal, contractual, organizational or independently adopted project obligations. Explain material coverage risks without silently enabling modules.

If an enabled rule requires a behavior or dependency, satisfy it through the adopted scope and project controls, add necessary scope with approval, or record a permitted exception. A missing prerequisite cannot be counted as passing. Linking a workflow does not automatically adopt every rule it mentions.

## Requirement levels

- **MUST:** mandatory when in the adopted scope and applicable. A nonconformity blocks the affected release or action unless a permitted, valid, written exception exists.
- **SHOULD:** expected when in the adopted scope and applicable. A deviation needs a proportionate recorded reason; it is not automatically a release blocker unless a project control makes it one.
- **MAY:** an allowed option, not a requirement. Do not treat non-use as a violation.

Only the headings in `standards/` with stable rule IDs are canonical controls. Workflows and templates implement them, not replace them. Profiles and extensions are advisory until adopted as project requirements; they cannot silently weaken an in-scope mandatory control. A project may impose stricter controls. Within the adopted scope, a rule is not applicable only when its triggering condition is absent; document material N/A judgments. Lack of time, tools or evidence is not N/A.

## Risk tiers

| Tier | Typical impact | Delivery expectations |
|---|---|---|
| T1 — Lightweight | Local disposable utility, limited data and no external trust boundary | Minimal project contract, targeted checks, basic rollback and concise evidence |
| T2 — Operational | Maintained internal tool, public site or hosted service | Document architecture, tests, change review, CI or equivalent gates, representative acceptance and recovery plan |
| T3 — High impact | Payments, sensitive data, privileged access, irreversible actions or critical business operations | Explicit risk assessment, threat modeling, appropriate independent review, production-like acceptance, tested recovery and owner release approval |

Select the highest applicable tier. Reassess if scope, exposure, permissions or data change. A small application with sensitive data is not T1 merely because it has few lines. Tiers adjust implementation and evidence burden, not the applicability of mandatory controls within the selected scope. Existing projects may adopt a phased baseline, but open applicable MUST failures are not conformant. Do not delay action on critical exposure simply because a baseline exists.

## Exceptions and authority

Record the exact rule ID, scope, reason, owner, risks, compensating controls, approver, approval date, expiry or review date, and closure plan in [the exception template](../templates/exception.md). An AI cannot self-approve exceptions. No implicit approval through silence or elapsed time. Exceptions may not override laws, actual permissions, non-waivable security boundaries, or truthfulness of evidence. Expired exceptions become open findings. Approval does not turn a waived requirement into a pass.

## Audit states

Use PASS (sufficient evidence), FAIL (observed violation), NOT VERIFIED (insufficient evidence), N/A (trigger absent, justified), or EXCEPTION (valid documented waiver). MAY controls are optional and not scored. Within an explicit adoption and audit scope, a conformant claim requires all applicable MUST controls to pass or have valid scoped exceptions disclosed, no unresolved blockers, and SHOULD deviations documented. Report exceptions explicitly; do not hide them under pass counts. A blocked or unverified applicable MUST cannot be reported as passing. Report omitted modules or rules as OUT OF SCOPE outside scored results, not PASS or N/A. Only a full-standard assessment supports a full-standard claim. Reference-only and modified derivatives carry no such claim. See [audit template](../templates/audit.md).

## Extend, change scope or leave

Use [customization](../docs/customization.md) for local profiles, adapters and controls. Keep upstream meanings and IDs intact; give changed or new local controls a project namespace and record their relationship to RES. A modified derivative is custom policy, not an unchanged RES control.

Owners may expand or reduce scope, use RES only as reference, or withdraw integration. Record the changed commitment, consequences and authority; an agent cannot drop a failing rule to manufacture a pass. Historical findings remain facts. Scope changes do not themselves authorize removing application tests, security controls or independent obligations.

Use [removal guidance](../docs/removing-res.md) to disable integration, remove owned additions and preserve project work. It offers an optional assessment or cancellation. No subscription or permanent installation is required. Reuse and distribution rights remain separate; these mechanics grant no license.

## Owner acceptance and evolution

The repository owner approves normative revisions, scope changes, licensing, publication and any material exceptions. Use pull requests with rationale, impact, changed rule IDs and validation. Keep rule IDs stable; retire rather than reuse. Adopt semantic versioning: while 0.x is draft, minor revisions may change obligations; patches should clarify without creating new obligations. At 1.0+, major versions change incompatible obligations, minor versions add backward-compatible guidance/controls, and patches fix non-normative errors. If a new mandatory requirement makes existing compliant projects nonconformant, treat it as incompatible. Record migration notes for obligation changes. Projects pin a revision; updating is deliberate, never silent.
