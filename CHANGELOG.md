# Changelog

## 0.2.0 — Draft

- Rewrites the README and adoption guide in plain language, with a repeatable setup prompt and explicit setup verification for human and AI developers.
- Adds an AI session workflow, a compact shared project-state template and a verification-plan template. Reuses existing project authorities and distinguishes shared records from tool-local memory.
- Adds SHOULD controls `AI-009` (durable session continuity) and `AI-011` (bounded effort and completion).
- Adds MUST controls `AI-010` (revalidate saved context), `TEST-008` (traceable verification-evidence reuse), and `REL-009` (inspect automatic release effects before pushes, merges or workflow runs). Existing control meanings are unchanged.
- Adds MUST controls `LIFE-001` (creator-aligned assessment), `LIFE-002` (default 0.0.1 when unversioned; preserve existing identity), and `LIFE-003` (final 1.0.0 only after completed launch, passed applicable required gates, resolved blockers, post-launch checks and owner acceptance).
- Adds SHOULD controls `LIFE-004` (bounded roadmap) and `LIFE-005` (stabilize accepted behavior), with an assessment workflow and assessment/launch-plan templates. Product, RES and independent component versions remain distinct. The index now contains 99 controls.
- Extends project/agent templates, handoff and release guidance to apply these practices. Generalizes validator tests so new RES versions do not require rewriting version literals.
- Migration: review the ten new controls, establish creator assessment, product-version identity and initial-launch gates, map the existing handoff, define evidence reuse and invalidation, and document branch/workflow effects before accepting this revision. Added MUST controls can require adoption work; no automatic upgrade or backward-compatible compliance claim.
- Remains a draft pending owner acceptance. Visibility and licensing are unchanged; no installer, application compliance audit or measured token-savings claim is introduced.

## 0.1.0 — Draft

- Introduces constitution, governance, risk tiers, stable control IDs and evidence-based audit states.
- Establishes core engineering controls spanning architecture, quality, security, privacy, APIs, operations, dependencies, testing, version control, delivery, cost, UX, documentation and AI accountability.
- Adds adoption instructions, workflows, advisory technology profiles, project/agent templates and examples.
- Adds a dependency-free structural validator and unit tests. Includes a lightweight pull-request/manual validation workflow. No consuming-project compliance automation is claimed.
- Initializes `CodebyRonin/ronin-engineering-standards`, preserving its existing history, description, public visibility and absence of a selected license. Updates README repository details and pins checkout v7.0.1 for SHA-256 repository compatibility. No normative controls changed during import.
- Pending owner acceptance and license selection.
