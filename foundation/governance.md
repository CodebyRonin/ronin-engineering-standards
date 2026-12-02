# How RES rules and decisions work

Governance means agreeing how a project is run and who can make decisions. This file explains which RES rules a project follows, how to check them, and what happens when a rule cannot be met.

## Choose the adoption scope

**Scope** means the parts of RES the project agrees to follow. At first setup, ask:

> Use full RES as provided (recommended), or choose only certain parts?

Full RES is the default proposal. Wait for the owner's choice; silence does not adopt it. Preserve an existing choice unless the owner changes it. Record the choice once in the project's [RES.md](../templates/RES.md).

| Choice | What it means |
|---|---|
| Full standard — default proposal | All standard modules are included. Each rule applies when its conditions are met. Read only what the current task needs. |
| Selected modules or rules | Include only the listed files or exact rule IDs at the chosen revision. Describe this as “uses RES with the listed scope,” not following the full standard. |
| Reference only | Use or adapt ideas under project policy. Describe the result as RES-inspired; it makes no commitment to follow RES rules. |

A **module** is one topic file, such as testing or security. A **pinned revision** is the exact saved commit the project uses. Copying files does not itself adopt their rules. Unconfirmed choices remain proposed.

If the owner chooses parts, use the [catalog](../standards/README.md) to suggest a suitable set and explain important gaps. Do not enable omitted modules or load them automatically. Choosing full RES does not mean reading the whole library for every task or creating every template.

An omitted rule is **OUT OF SCOPE**. An included rule is **N/A** only when its triggering situation does not exist. For example, no payment integration may make payment-specific checks N/A; lack of time or evidence does not.

Choosing fewer RES rules does not remove legal, contractual, organizational or independently adopted project obligations. If a chosen rule needs another safeguard, meet that need through existing project controls, request an approved scope change, or use a permitted exception. A missing prerequisite cannot pass. A workflow link does not automatically adopt all rules it mentions.

## Requirement levels

| Label | What to do |
|---|---|
| **MUST** | Meet the rule when it is in scope and its conditions apply. A failure blocks the affected release or action unless a valid, permitted written exception exists. |
| **SHOULD** | Follow it when in scope and applicable. Record a reason if you take another approach. It blocks a release only if project policy makes it a blocker. |
| **MAY** | Use it if useful. It is optional; not using it is not a violation. |

Only numbered headings in `standards/` are the official RES rules, also called **controls**. Workflows and templates help apply them. Profiles and extensions are advice until the project adopts them as requirements. They cannot silently weaken an included MUST rule. Projects may set stricter requirements.

Record important N/A decisions and why the triggering situation is absent.

When a rule uses judgment words such as “significant,” “appropriate” or “consequential,” use the project's recorded risk, acceptance and release criteria. Identify the affected users, data or operations. If a missing criterion could change whether an action is allowed or a required check passes, raise that decision with the responsible owner; do not silently invent a threshold.

## Risk tiers

A **risk tier** describes how much harm a failure could cause. Use it to choose the depth of planning, testing and review.

| Tier | Typical project | Expected approach |
|---|---|---|
| T1 — Lightweight | A disposable local tool, limited data, no boundary to an outside system | Short project agreement, focused checks, basic recovery and concise evidence |
| T2 — Operational | A maintained internal tool, public website or hosted service | Document design, tests, review, automated or equivalent release checks, realistic acceptance checks and recovery |
| T3 — High impact | Payments, sensitive data, privileged access, irreversible actions or critical operations | Explicit risk assessment, analysis of possible attacks, appropriate independent review, realistic acceptance checks, tested recovery and owner release approval |

Choose the highest applicable tier. A small app handling sensitive data can be T3. Reassess when scope, exposure, permissions or data change.

Tiers change how much work and evidence are needed; they do not switch off applicable MUST rules. Existing projects can improve in stages, but open MUST failures still prevent a claim of conformance. Address critical exposure promptly.

## Exceptions and authority

An **exception** is a documented, approved departure from a specific rule. Use [the exception record](../templates/exception.md) to capture:

- Exact rule and affected scope.
- Reason, risks and alternative safeguards.
- Responsible owner, approver, approval date and evidence.
- Expiry or review date, and a plan to resolve the issue.

An AI cannot approve its own exception. Silence or elapsed time is not approval. Exceptions cannot override law, actual permissions, security boundaries that cannot be waived, or honest reporting. An expired exception becomes an open finding. An exception is not a passing result.

## Audit states

An **audit** checks stated requirements against evidence. Record what was actually checked:

| State | Meaning |
|---|---|
| PASS | Sufficient evidence shows the rule was met |
| FAIL | Evidence shows a violation |
| NOT VERIFIED | There is not enough evidence |
| N/A | The rule's triggering situation is absent, with a reason |
| EXCEPTION | A valid, documented waiver covers this rule and scope |
| OUT OF SCOPE | The rule or module was not adopted; exclude it from scored results |

MAY rules are optional and not scored. To claim conformance within a stated scope, every applicable MUST needs a pass or a disclosed valid exception, no blockers may remain, and SHOULD departures need recorded reasons. Never count a blocked or unverified MUST as passing. Keep exceptions separate from pass counts.

Only an assessment of the full standard can support a full-standard claim. Selected scope supports only that stated scope. Reference-only use and modified versions of the rules make no such claim. Use the [audit template](../templates/audit.md) if a review record is needed.

## Extend, change scope or leave

Use [customization](../docs/customization.md) to add local guidance, tool entry files or rules. Keep original RES IDs and meanings intact. Give new or changed local rules their own prefix, such as TEAM-001, and explain their relationship to RES.

Owners can change scope, switch to reference-only use or remove integration. Record the decision, authority and consequences. An agent cannot drop a failing rule to manufacture a pass. Earlier findings remain facts. Changing scope does not itself authorize removing application tests, security controls or independent obligations.

[Removal](../docs/removing-res.md) offers assessment first, skipping assessment, or cancellation. Preserve useful project work. No permanent installation is required.

## Owner acceptance and evolution

The repository owner approves changes to requirements, scope, licensing, publication and material exceptions. Propose changes through pull requests, explaining why, affected rule IDs, compatibility impact and checks. Keep IDs stable; never reuse a retired ID.

Use semantic versioning:

- **During 0.x drafts:** minor releases can change obligations. Patches clarify without creating new obligations.
- **From 1.0 onward:** major releases change incompatible obligations; minor releases add compatible guidance or controls; patches fix errors without changing requirements.
- A new mandatory rule that makes previously compliant projects noncompliant is an incompatible change.

Explain how to adopt obligation changes. Projects record exact source revisions and deliberately accept changed areas. Preserve local customizations through a merge by default; replacing them requires explicit permission for the reviewed area. Reuse valid decisions for unchanged areas, and revisit only decisions affected by new content, dependencies or authority. Partial updates need accurate per-area sources rather than a false claim that everything uses the newest revision. Follow the [update workflow](../workflows/res-updates.md); never update rules silently or treat a saved decision as permission for different changes.

## Licensing

Reuse and distribution are governed by the [MIT License](../LICENSE), separately from claims about following RES rules.
