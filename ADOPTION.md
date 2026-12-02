# Put RES to work in your project

Begin with [START_HERE.md](START_HERE.md) or the [setup prompt](templates/adoption-prompt.md). Use this guide for setup details; routine tasks use the project's own entry point. These materials require appropriate reuse permission; see [licensing](README.md#status-and-licensing).

## 1. Identify what already exists

Make the update preference the first setup question: **Weekly (default, recommended), Off, or daily/monthly**. Preserve an existing answer; no answer does not activate a schedule.

Then inspect the existing instructions, current summary, version source and relevant release evidence. Use [assessment](workflows/project-assessment.md) to establish independently:

- Lifecycle: new, existing pre-launch, launched, or uncertain.
- Version: established identity and policy, or absent.
- Governance: existing authorities, controls and evidence, or missing coverage.

Do not infer launch status from the version. Preserve existing versions and published history. Initialize `0.0.1` only when no version is established, within authorized setup. A launched but previously unversioned system may need a first recorded version; that does not reset its launch status or invent historical release evidence.

## 2. Pin the reference and assess applicable gaps

Read [principles](PRINCIPLES.md), [governance](GOVERNANCE.md) and the [standards index](standards/README.md) once during adoption. Choose the revision the owner accepts; until accepted, label the setup proposed. Record the version and full immutable commit. A draft version label alone is insufficient.

Keep the verified snapshot under `docs/res/` or an existing pinned-reference mechanism. Preserve upstream files; keep project-specific rules outside the snapshot. Having a full snapshot available does not mean loading it into every AI session. RES's root maintenance instructions govern RES, not application code.

Assess relevant controls against the actual project. Record what was assessed and what remains NOT VERIFIED. A focused setup review is not a full compliance audit. Risk determines depth: sensitive data or privileged actions can make a small codebase T3.

For an already governed project, record a small map in the existing contract or handbook:

| RES concern / applicable IDs | Existing authoritative source and evidence | Gap, conflict or next action |
|---|---|---|
| [e.g. release authority and gates] | [existing policy, CI and evidence links] | [reuse / specific gap / owner decision] |

Use existing audit records if they already do this. Mapping a document is not proof its control works. Keep stronger obligations, valid exceptions and real permissions. Do not claim adoption while material authority conflicts remain unresolved; seek the owner's specific resolution. Existing applicable MUST failures remain open until resolved or validly excepted.

## 3. Add only missing setup

Reuse the existing handbook, AI instructions, roadmap, version policy, commands, release controls and current handoff. Patch missing information in place. Do not rename a working governance system or generate every template.

| Need | Use an existing equivalent first |
|---|---|
| Project contract | Purpose, architecture, risk, commands, owners, environments, RES pin and authority |
| Agent entry point | Short pointers to the contract, current state and relevant rules |
| Continuity | Current objective, evidence links, blockers and next step |
| Verification | Actual checks, required gates and evidence-reuse policy |
| Initial launch | Existing remaining launch plan, only if launch is pending |
| Update checks | Confirmed cadence, mechanism and check record |

The [project](templates/PROJECT.md) and [agent](templates/AGENTS.md) templates are starting options. Small projects can combine records. For launched systems, link the current release process and next milestone instead of creating a new first-launch plan.

Configure real lint/test/security/CI checks within authority where coverage is missing. Reuse existing gates and triggers. A governance-only setup does not itself warrant a product-version bump or production query. RES's validator does not test the application.

## 4. Verify discovery and the bounded setup

Connect AI tools to the same project entry point; add the [Claude](templates/CLAUDE.md) or [Copilot](templates/.github/copilot-instructions.md) adapter only if needed. Do not auto-import the entire standard or historical handoff.

In a fresh read-only session, ask the tool to identify actual instruction sources, RES pin, lifecycle/version, relevant checks and authority boundaries. Compare its answer with the files and use available loading diagnostics; a confident answer alone is insufficient. See current vendor guidance for [Claude](https://code.claude.com/docs/en/memory), [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions).

Check the changed setup and required project gates. Record actual results, unavailable checks and acceptance still needed. Do not rerun historical launch acceptance or the full application suite solely because RES was added; honor the project's verification policy.

## 5. Configure the selected update mechanism

Follow [update checks](workflows/res-updates.md). For enabled checks, confirm time, timezone and result destination, then configure and verify a supported scheduler within scope. If unavailable, offer session-start checks or Off. Copying a prompt does not register a job.

Off disables all automatic checks; verify any matching existing job is disabled without changing unrelated jobs. One-off checks remain available. Record this in the existing contract or [policy template](templates/res-update-policy.md).

## Finish and maintain

Finish with source revision/acceptance, reused sources, changed files, actual checks, remaining gaps/owners and one next step. Keep one compact checkpoint; no separate report is needed if the PR or task record suffices.

For later tasks, follow [AI sessions](workflows/ai-session.md). Reopen assessment only when scope, risk, authority or evidence changes materially, not on every session. A future project can reuse a sanitized starter, but needs its own baseline, version, permissions and evidence.

## Upgrade deliberately

Compare exact commits and relevant changes. After approval of the specific revision, update snapshot and affected instructions together and run applicable checks. Preserve existing project policy and release history.

- **0.2.2 → 0.2.3:** use the shorter entry point and project-state routing; all numbered controls are unchanged. Existing adopters can keep their current documents and adopt the guidance in place.
- **0.2.0 → 0.2.2:** optional update-check setup; preserve prior preferences, including Off/manual-only.
- **0.1.0 → 0.2.x:** review added `AI-009`–`AI-011`, `TEST-008`, `REL-009` and `LIFE-001`–`LIFE-005`. Added mandatory controls may require adoption work; no automatic compliance claim.

Setup is ready when the revision is accepted, sources and checks are discoverable, project state is correctly represented, material gaps have explicit disposition, and the next person can resume. This is setup evidence, not certification of application compliance.
