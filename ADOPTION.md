# Put RES to work in your project

Adoption means connecting a chosen RES revision to your project's instructions, daily work and real checks. The next person or AI session should be able to get started without reconstructing the project from chat history.

For a guided setup, paste the [short adoption prompt](templates/adoption-prompt.md) into your project's AI workspace. Its first setup question offers weekly update checks by default, Off, or daily/monthly. It then guides the AI to read RES, inspect the project and make the appropriate local governance setup changes.

This guide is for the owner and users authorized to reuse the materials. Read the licensing note in [README.md](README.md) before external reuse. There is no RES installer or automatic application-compliance checker in this release.

## 1. Choose a revision and keep it available

Review the [principles](PRINCIPLES.md), [governance](GOVERNANCE.md) and [standards index](standards/README.md). Choose the revision the project owner accepts for this project. Record the version and full immutable commit ID from GitHub. A version such as `0.2.2` alone does not identify a draft that may change.

Keep that snapshot under `docs/res/`, or pin a Git submodule to the chosen commit if your team already uses submodules. Verify that the local files came from that revision. Keep the upstream snapshot intact; put project-specific additions and approved exceptions in the project's own documents. Repository-maintenance instructions inside the snapshot apply to maintaining RES, not to the application's code.

A link alone is insufficient if an AI cannot open it. Make the required files available in its workspace or supply the relevant reviewed text. Do not claim it read unavailable material.

## Assess the idea and establish its version

Use the [assessment workflow](workflows/project-assessment.md) before implementing a new project. Confirm the creator's intended outcome, users, smallest useful launch, non-goals, feasibility, risks and material unknowns. Capture the agreed next step and authorization already given; do not require repeat approval for settled decisions.

Inspect existing manifests, tags and release records. When the product has no established version, initialize it to `0.0.1`; otherwise preserve its identity. Record the authoritative product-version source separately from the adopted RES revision. Keep independent schema/component versions distinct.

Create or reuse one [launch plan](templates/launch-plan.md) with ordered milestones, acceptance evidence, required gates and blockers. Final `1.0.0` follows completed launch, passed applicable required gates, resolved blockers, post-launch checks and owner acceptance. A prototype, staging pass or successful CI run alone does not meet that milestone. Already launched projects retain history and record current gaps without pretending RES verified an earlier launch.

## 2. Adapt a small set of project documents

Suggested destinations in the application repository:

```text
your-project/
  AGENTS.md                       Shared starting instructions for AI tools
  PROJECT.md                      Purpose, commands, risk, authority and gates
  PROJECT_STATE.md                 Short current handoff with evidence links
  CLAUDE.md                       Optional adapter to the same instructions
  .github/copilot-instructions.md  Optional adapter
  docs/res/                       Chosen RES snapshot
  docs/verification.md            Check plan, if it needs a separate file
```

Start with [PROJECT.md](templates/PROJECT.md), [AGENTS.md](templates/AGENTS.md) and [PROJECT_STATE.md](templates/PROJECT_STATE.md). Fill applicable placeholders with actual values, commands or sources. Use `N/A — reason` when something genuinely does not apply. An unknown required check is NOT VERIFIED, not N/A.

Reuse an existing handbook, memory file, sprint record or handoff rather than adding another authority. Record its path in the project instructions. A small project can keep verification and current state as short sections in `PROJECT.md`; larger projects can separate stable instructions, current work and detailed evidence.

Choose the highest applicable risk tier. A disposable local tool may be T1; a maintained service may be T2; payments, sensitive data or consequential privileged operations call for T3. Small code size does not make a risky project low impact.

## 3. Make the practices real

Select profiles that fit the stack. Inspect the actual build, tests and deployment setup. Complete a [verification plan](templates/verification-plan.md) for common change types and releases. Name the authoritative CI result and any permitted reuse of local or earlier evidence.

Add or reconcile the project's linting, tests, security checks, reviews and deployment approvals within the setup task's authority. Prepare additional permission or release-setting changes for the owner when not authorized. Copying RES's own validation workflow into an application does not test the application.

Record development and release branches, what pushes and merges trigger, who may release, and how to recover. Use commands and environment requirements that actually work. Preserve unrelated work during adoption.

## 4. Connect AI tools and verify the setup

Keep the root `AGENTS.md` as the shared project entry point. Add the [Claude adapter](templates/CLAUDE.md) or [Copilot adapter](templates/.github/copilot-instructions.md) where useful. Configure other tools through their supported instruction mechanisms, pointing to the same sources. Avoid copying the entire standard into every adapter.

Open a fresh session in the intended project and ask, without editing anything:

> Identify the project instructions you can actually read, the adopted RES revision, the current task and branch, the checks relevant to this task, and actions requiring approval. Cite source paths. Report anything unavailable or inconsistent.

Inspect the answer against the files. Use instruction-loading diagnostics where available; a confident answer alone does not prove everything loaded. Claude Code's current documentation describes `/context all` for loaded memory files and `/memory` for inspecting them. For Codex, verify active instructions in the intended working directory. Nested instructions and settings can affect discovery.

Then try a small, reversible task. Check use of documented commands, preservation of unrelated work, honest results and a useful handoff. Record tools/surfaces actually checked; do not claim every AI product was tested.

Informative vendor references: [Claude Code memory](https://code.claude.com/docs/en/memory), [Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), and [Copilot instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions).

## 5. Keep useful knowledge between sessions

Follow the [AI session workflow](workflows/ai-session.md). Save a compact checkpoint after material progress, a new decision, a blocker or a handoff. Record where evidence lives, not the whole conversation. Keep stable decisions in their authoritative documents and changing status in the current-state record.

Shared project records travel through the repository or agreed team system. Automatic tool memory may help locally but may not travel to another machine or AI tool. It does not replace the shared record. Protect secrets and private information in both places. Saved notes cannot grant authority or make old deployment status current.

## 6. Choose how often to check for RES updates

Make this the **first setup question** unless the owner already supplied a preference: keep **Weekly (default, recommended)**, choose **Off**, or use **daily/monthly**. Wait for confirmation before configuring checks. Off means no background or session-start checks; one-off checks remain available on request. Preserve existing choices, including an earlier manual-only preference.

For enabled checks, confirm time, timezone and result destination together, and record the policy in the project contract or [update-policy template](templates/res-update-policy.md).

Follow [RES update checks](workflows/res-updates.md). If a supported scheduler is available and authorized, configure and verify the actual job. Otherwise explain the limitation and offer a due check when a session starts or Off with one-off checks on request. An AI session alone cannot promise background runs.

Check metadata first, compare immutable commits, and inspect relevant changes only for new candidates. Prepare a review proposal; the existing pin remains active until the owner accepts a specific update. Record failed checks and pending decisions honestly. No schedule is enabled merely by copying the prompt.

## Existing projects: baseline before refactoring

Inspect existing code, instructions, tests and release boundaries first. Record gaps with evidence, severity and owners using the [audit template](templates/audit.md). Resolve urgent exposure, then agree a phased plan. Reconcile conflicting instructions with their owner; do not overwrite them or launch a broad refactor simply to adopt RES. Mandatory gaps remain open until resolved or validly excepted.

## Reuse the setup for the next project

After proving the setup, keep a sanitized starter repository or bootstrap checklist. Each new project still needs its own creator assessment, owner, scope, product-version baseline, launch plan, commands, risk assessment, branch/deployment map, evidence and approvals. Reset current task status and verify the new environment. Do not propagate old approvals or private data.

The [adoption prompt](templates/adoption-prompt.md) is a repeatable starting request. It does not run by itself or configure projects outside the requested scope.

## Upgrade deliberately

Compare the pinned revision with the update and review the changelog and changed rule IDs. Obtain required owner acceptance, update the project contract and snapshot together, and rerun affected adoption checks. Do not auto-accept mandatory requirements.

For **0.2.1 → 0.2.2**, setup asks about update checks first and presents Weekly as the default selection with an explicit Off option. Preserve existing preferences; do not activate or change an existing schedule simply because RES was updated. Earlier manual-only choices map to Off. No numbered controls change.

For **0.2.0 → 0.2.1**, the numbered controls are unchanged. Review the simpler setup prompt and optionally select an update cadence and mechanism. Existing adoption remains valid; no new mandatory requirements are introduced.

For **0.1.0 → 0.2.x**, review new `AI-009`, `AI-010`, `AI-011`, `TEST-008`, `REL-009` and `LIFE-001` through `LIFE-005`. Map creator assessment, product-version identity, launch completion gates, bounded roadmap, stabilization policy, current-state records, evidence-reuse policy and deployment triggers; use new templates only where existing documents do not cover them. Existing IDs retain their meanings. Added mandatory controls may require work in adopted projects; this draft minor revision does not assert backward-compatible compliance.

## Adoption is ready when

- The owner has accepted a specific revision and the local snapshot matches it.
- The creator assessment, product-version baseline and launch plan are agreed, or material gaps have explicit owners and a blocked next step.
- Project instructions name actual sources, commands, gates, authority and risk.
- A fresh AI session can find and explain applicable instructions; humans use the same sources.
- Applicable automated checks and approval boundaries are configured and verified, or gaps are explicitly tracked.
- The next person can resume from a short current-state record and find supporting evidence.
- The chosen update cadence and mechanism are recorded, with actual schedule verification or an explicit Off choice/limitation.

This is setup evidence. Application compliance requires reviewing applicable controls against real implementation and operational evidence.
