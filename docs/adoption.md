# Put RES to work in your project

This guide explains how to add RES to a new or existing project while preserving what already works. Start at [RES.md](../RES.md) or use the [setup prompt](../templates/adoption-prompt.md); follow the steps here for the setup details.

Only have an idea or need help with the basics? Start with [the beginner guide](getting-started.md) to agree a first version, then [GitHub basics](github-basics.md) if you need a project home. Preliminary planning uses RES as a reference; it does not activate rules or a schedule. If the plan and tools already exist, continue here without repeating them.

## 1. Identify what already exists

Ask two setup questions, in this order:

1. **Use full RES as provided (recommended), or choose only certain parts?**
2. **Use weekly update checks (recommended), turn them Off, or choose daily/monthly?**

Keep any answers already given. Full and weekly are proposals until confirmed; no answer does not activate rules or a schedule. Reference-only use remains available when the owner wants guidance without adoption.

Then inspect the existing instructions, current summary, version source and relevant release evidence. Use [assessment](../workflows/project-assessment.md) to establish independently:

- Lifecycle: new, existing pre-launch, launched, or uncertain.
- Version: established identity and policy, or absent.
- Governance: existing authorities, controls and evidence, or missing coverage.

Do not infer launch status from the version. Preserve existing versions and published history. If LIFE is adopted, initialize `0.0.1` only when no version is established, within authorized setup. Otherwise retain the project's chosen version policy. A launched but previously unversioned system may need a first recorded version under its chosen policy; that does not reset its launch status or invent historical release evidence.

## 2. Choose parts and one entry point

Read [principles](../foundation/principles.md), scope choices in [governance](../foundation/governance.md) and the [module catalog](../standards/README.md). Explain that a module is one topic file. Offer full RES as the default proposal; if the owner chooses parts, recommend a suitable set and explain important gaps. Reference-only use is also available. Record the selection and accepted version/full commit once in the project's [RES.md](../templates/RES.md), or one equivalent existing section. Until confirmed, label it proposed. Full scope includes all standard modules, but each task reads only applicable material.

For an installation, keep verified copies of adopted modules and needed references under `docs/res/` or an existing pinned-reference mechanism. Preserve their paths and the revision they came from; full scope keeps all standard modules available, while selected scope needs only its chosen modules. Workflows, profiles and templates are included only as needed. Keeping a file available does not mean automatically reading it. Existing full snapshots can remain without enabling every module. Keep local extensions outside upstream files. Keep a recoverable clean source baseline and identify exact RES-owned files or sections so later updates can compare them with project changes. RES's maintenance AGENTS.md governs the source library, not application code.

For reference-only use, read chosen sources at the recorded revision without copying files or changing the project. Keep the selection in the current task, or one entry file in a separate guidance workspace if ongoing continuity is wanted. No installation or scheduler is required.

Assess applicable controls within the selected scope. Record excluded parts as OUT OF SCOPE, not PASS or N/A, and preserve independent project obligations. Record what was assessed and what remains NOT VERIFIED. A focused setup review is not a full compliance audit. Risk determines depth: sensitive data or privileged actions can make a small codebase T3.

For an already governed project, record a small map in the existing contract or handbook:

| RES concern / applicable IDs | Existing authoritative source and evidence | Gap, conflict or next action |
|---|---|---|
| [e.g. release authority and gates] | [existing policy, CI and evidence links] | [reuse / specific gap / owner decision] |

Use existing audit records if they already do this. Mapping a document is not proof its control works. Keep stronger obligations, valid exceptions and real permissions. Do not claim adoption while material authority conflicts remain unresolved; seek the owner's specific resolution. Existing applicable MUST failures remain open until resolved or validly excepted.

## 3. Add only missing setup

Use one RES.md entry point, or designate one existing equivalent section. The normal AI instruction file points there; do not duplicate selections across adapters. Reuse the existing handbook, AI instructions, roadmap, version policy, commands, release controls and current handoff. Patch missing information in place. Do not rename a working governance system or generate every template.

Treat populated checkpoints, task records, decisions, audits and test history as project-owned, including on a fresh reinstall. Do not replace them with upstream templates or classify them as disposable because RES originally created them. Link their existing locations from RES.md; record only actual integration changes. Follow [project-record protection](../workflows/res-updates.md#protect-project-records).

| Need | Use an existing equivalent first |
|---|---|
| RES entry point | Enabled sources, extensions, exact revision and setup/removal record |
| Project contract | Purpose, architecture, risk, commands, owners, environments, RES entry-point reference and authority |
| Agent entry point | Short pointers to the contract, current state and relevant rules |
| Continuity | Current objective, evidence links, blockers and next step |
| Verification | Actual checks, required gates and policy for reusing check results |
| Initial launch | Existing remaining launch plan, only if launch is pending |
| Update checks | Confirmed frequency, mechanism and check record |

The [project](../templates/PROJECT.md) and [agent](../templates/AGENTS.md) templates are starting options. Small projects can combine records. For launched systems, link the current release process and next milestone instead of creating a new first-launch plan.

Configure real lint/test/security/CI checks within authority where coverage is missing. Reuse existing gates and triggers. A governance-only setup does not itself warrant a product-version bump or production query. RES's validator does not test the application.

## 4. Verify discovery and the focused setup

Connect AI tools to the same RES entry point and existing project authority; add the [Claude](../templates/CLAUDE.md) or [Copilot](../templates/.github/copilot-instructions.md) adapter only if needed. Do not auto-import the entire standard or historical handoff.

In a fresh read-only session, ask the tool to identify actual instruction sources, enabled selection, exact RES revision, lifecycle/version, relevant checks and authority boundaries. Compare its answer with the files and use available loading diagnostics; a confident answer alone is insufficient. For a sample task, inspect available loading evidence and check that disabled modules were not fetched or automatically imported. See current vendor guidance for [Claude](https://code.claude.com/docs/en/memory), [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions).

Check the changed setup and required project gates. Record actual results, unavailable checks and acceptance still needed. Do not rerun historical launch acceptance or the full application suite solely because RES was added; honor the project's verification policy.

For projects switching tools or using several agents, offer the optional [collaboration workflow](../workflows/agent-collaboration.md). Reuse their current checkpoint and task list. Test a fresh agent with a bounded assignment and no prior conversation; check decisions, ownership, evidence and next steps. Use the [repeatable trial](../tests/agent-handoff/README.md) for a synthetic practice run. Keep unsupported tools marked NOT VERIFIED; adapters alone do not prove discovery.

## 5. Configure the selected update mechanism

Follow [update checks](../workflows/res-updates.md). For enabled checks, confirm time, timezone and result destination, then configure and verify a supported scheduler within scope. If unavailable, offer session-start checks or Off. Copying a prompt does not register a job.

Off disables all automatic checks; verify any matching existing job is disabled without changing unrelated jobs. One-off checks remain available. Keep the selected preference in the RES entry point; a separate [policy record](../templates/res-update-policy.md) is optional for schedule detail. Do not duplicate the source revision or module list.

## Extensions and a clean exit

Use [customization](customization.md) for project profiles and distinct local rule IDs. Record exact setup-added files, merged sections and matching external jobs in the RES entry point, with ownership and recovery references. [Removal](removing-res.md) uses that record and first offers assessment, skipping assessment or cancellation. Keep existing project assets intact.

## Finish and maintain

Finish with source revision/acceptance, reused sources, changed files, actual checks, remaining gaps/owners and one next step. Keep one compact checkpoint; no separate report is needed if the PR or task record suffices.

For later tasks, follow [AI sessions](../workflows/ai-session.md). Reopen assessment only when scope, risk, authority or evidence changes materially, not on every session. A future project can reuse a sanitized starter, but needs its own baseline, version, permissions and evidence.

## Upgrade deliberately

**Update → check user changes → compare, ignore or accept → verify → updated RES.**

Follow the [update workflow](../workflows/res-updates.md). Compare the clean adopted source, current project content and incoming source for affected RES-owned areas. Merge is the default; keep project rules, filled templates and unrelated application files outside the update.

Offer a focused comparison and accept-merge, ignore or explicit scoped-overwrite choices where a new update affects project customizations. Reuse saved decisions when the area's inputs and authority are unchanged. Group new decisions into one review rather than asking again about every file.

Apply accepted results with recovery and affected checks. Record per-area source revisions if some updates were ignored; do not advance the shared source or claim a full update inaccurately. Preserve independent project policy and release history. Do not automatically enable new modules.

- **0.5.x → 0.6.0:** a shorter README and optional beginner/GitHub guides make the path from idea to first useful version easier to follow. Existing projects skip completed planning and setup. All 99 numbered rules and existing scope, update choices, project records, versions and permissions remain unchanged. GitHub is a suggested walkthrough, not a new RES requirement.

- **0.5.0 → 0.5.1:** clarify existing preservation requirements for populated project records during updates, uninstalling and fresh reinstalls. Check current ownership rather than treating old install manifests as deletion authority. Reuse records and change only identified RES metadata or a factual maintenance note. This guidance does not itself modify installed projects or prove their records were preserved; all 99 numbered rules remain unchanged.

- **0.4.x → 0.5.0:** optional collaboration guidance makes shared authority, task ownership and fresh-agent handoffs explicit. Reuse existing records and select the workflow only if useful. All 99 numbered rules remain unchanged; existing scope, update preferences, versions and permissions stay intact. Trial results describe only the agents and scenarios actually tested.

- **0.3.x → 0.4.0:** updates now define core ownership, three-way comparison, merge by default and remembered decisions by area. Before the first update, recover the clean baseline and map owned sections from existing setup evidence. Do not invent past approvals. Keep existing schedules and permissions; adopting this workflow does not activate automatic updates.

- **0.3.0 → 0.3.1:** new setup offers full RES first, with choosing parts equally available, then asks about update frequency. Existing selections and schedules stay unchanged. Instruction wording is simplified; all 99 rule IDs, levels and intended obligations remain unchanged.
- **0.2.x → 0.3.0:** governance now explicitly distinguishes selected, full and reference-only scope. Existing commitments stay unchanged until deliberately revised. Record them once; map existing additions before trimming/removal. Foundation and adoption files moved into purpose-specific folders, and RES.md replaces START_HERE.md; update source paths with the approved revision. All 99 rule bodies/IDs remain intact, but applicability policy changed.
- **0.2.2 → 0.2.3:** use the shorter entry point and project-state routing; all numbered controls are unchanged. Existing adopters can keep their current documents and adopt the guidance in place.
- **0.2.0 → 0.2.2:** optional update-check setup; preserve prior preferences, including Off/manual-only.
- **0.1.0 → 0.2.x:** review added `AI-009`–`AI-011`, `TEST-008`, `REL-009` and `LIFE-001`–`LIFE-005`. Added mandatory controls may require adoption work; no automatic compliance claim.

Setup is ready when the revision is accepted, sources and checks are discoverable, project state is correctly represented, important gaps have a recorded decision and owner, and the next person can resume. This is setup evidence, not certification of application compliance.

## Licensing

RES materials use the [MIT License](../LICENSE). Include its copyright and license notice with copied material, for example at `docs/res/LICENSE`, and record the addition for later removal. Keep the consuming project's own license unchanged.
