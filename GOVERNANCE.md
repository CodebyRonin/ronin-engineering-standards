# Governance and applicability

## Requirement levels

- **MUST:** mandatory when applicable. A nonconformity blocks the affected release or action unless a permitted, valid, written exception exists.
- **SHOULD:** expected when applicable. A deviation needs a proportionate recorded reason; it is not automatically a release blocker unless a project control makes it one.
- **MAY:** an allowed option, not a requirement. Do not treat non-use as a violation.

Only the headings in `standards/` with stable rule IDs are canonical controls. Workflows and templates implement them, not replace them. Profiles are advisory until adopted as project requirements; they cannot weaken a mandatory control. A project may impose stricter controls. A rule is not applicable only when its triggering condition is absent; document material N/A judgments. Lack of time, tools or evidence is not N/A.

## Risk tiers

| Tier | Typical impact | Delivery expectations |
|---|---|---|
| T1 � Lightweight | Local disposable utility, limited data and no external trust boundary | Minimal project contract, targeted checks, basic rollback and concise evidence |
| T2 � Operational | Maintained internal tool, public site or hosted service | Document architecture, tests, change review, CI or equivalent gates, representative acceptance and recovery plan |
| T3 � High impact | Payments, sensitive data, privileged access, irreversible actions or critical business operations | Explicit risk assessment, threat modeling, appropriate independent review, production-like acceptance, tested recovery and owner release approval |

Select the highest applicable tier. Reassess if scope, exposure, permissions or data change. A small application with sensitive data is not T1 merely because it has few lines. Tiers adjust the implementation and evidence burden, not the applicability of mandatory controls. Existing projects may adopt a phased baseline, but open applicable MUST failures are not conformant. Do not delay action on critical exposure simply because a baseline exists.

## Exceptions and authority

Record the exact rule ID, scope, reason, owner, risks, compensating controls, approver, approval date, expiry or review date, and closure plan in [the exception template](templates/exception.md). An AI cannot self-approve exceptions. No implicit approval through silence or elapsed time. Exceptions may not override laws, actual permissions, non-waivable security boundaries, or truthfulness of evidence. Expired exceptions become open findings. Approval does not turn a waived requirement into a pass.

## Audit states

Use PASS (sufficient evidence), FAIL (observed violation), NOT VERIFIED (insufficient evidence), N/A (trigger absent, justified), or EXCEPTION (valid documented waiver). MAY controls are optional and not scored. A conformant claim requires all applicable MUST controls to pass or have valid scoped exceptions disclosed, no unresolved blockers, and SHOULD deviations documented. Report exceptions explicitly; do not hide them under pass counts. A blocked or unverified applicable MUST cannot be reported as passing. See [audit template](templates/audit.md).

## Owner acceptance and evolution

The repository owner approves normative revisions, scope changes, licensing, publication and any material exceptions. Use pull requests with rationale, impact, changed rule IDs and validation. Keep rule IDs stable; retire rather than reuse. Adopt semantic versioning: while 0.x is draft, minor revisions may change obligations; patches should clarify without creating new obligations. At 1.0+, major versions change incompatible obligations, minor versions add backward-compatible guidance/controls, and patches fix non-normative errors. If a new mandatory requirement makes existing compliant projects nonconformant, treat it as incompatible. Record migration notes for obligation changes. Projects pin a revision; updating is deliberate, never silent.
