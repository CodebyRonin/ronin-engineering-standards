# Understanding RES

This guide explains how RES's principles, standards and working steps fit together. Read it when you want more detail about setup, versions, launch or efficient AI use.

**Ronin Engineering Standard (RES) is a shared way of working for people and AI building software.** It connects the creator's goal to practical engineering decisions, useful checks and clear responsibility.

This guide is optional background reading. For an AI setup task, begin with [RES.md](../RES.md); for a routine task, use the project's own instructions.

Want help getting started? Use [the beginner guide](getting-started.md) for an idea, plan and first build task, or [GitHub basics](github-basics.md) for an account and project home. You can begin planning before installing RES. Existing projects keep their progress and skip completed steps.

[The building blocks](#the-building-blocks) · [Project setup](#what-happens-during-setup) · [Versions and launch](#versions-and-launch) · [AI efficiency](#using-ai-without-repeating-everything) · [Agent handoffs](#working-across-different-agents) · [Updates](#keeping-up-with-res) · [Repository map](#where-to-find-the-details)

## Why RES exists

RES helps people build with confidence and creativity while keeping work understandable, tested, focused and secure. It aims to prevent AI slop and cowboy coding: software rushed out without clear intent, meaningful checks or responsibility for the result.

Governance means a clear agreement about how the project is run and who decides. RES connects that agreement to practical engineering standards; it provides guidance and starting documents, while each project still needs real checks and working release controls.

RES is open source and open to ideas. Share unclear instructions, unnecessary complexity or a practice that helped your project through [Contributing](../CONTRIBUTING.md). You do not need to write code to suggest an improvement.

## The building blocks

Think of RES as a reference library with four useful layers:

| Layer | What it answers | Where to read |
|---|---|---|
| Principles | What makes a good engineering decision? | [Principles](../foundation/principles.md) |
| Governance | Who decides, what is required, and how are exceptions handled? | [Governance](../foundation/governance.md) |
| Standards | What does this kind of work need to satisfy? | [Standards](../standards/README.md) |
| Workflows and templates | How do we put that into practice? | [Workflows](../workflows/README.md), [templates](../templates/README.md) |

The numbered standards are authoritative within the project's adopted scope. Guides explain them; templates help record them. A template's existence does not require every project to create another file.

In the standards:

- **MUST** is required when applicable.
- **SHOULD** is expected; a deviation needs a recorded reason.
- **MAY** is optional.

Setup first offers full RES (recommended) or choosing parts. A module is one topic file. Reference-only use is also available. Record the choice once in the project's RES.md. [Customization](customization.md) explains extensions and routing; [governance](../foundation/governance.md) defines accurate scope claims. Disabled modules are not automatically loaded or treated as passed.

Each rule has a stable label, such as `AI-009`, so a developer or reviewer can point to a specific requirement. In-scope applicable requirements still matter even when not loaded into the current conversation. Independent project obligations remain in force.

## What happens during setup

The [setup prompt](../templates/adoption-prompt.md) helps a new builder agree a plan before implementation and preserves an existing project's plan. Preliminary planning is reference use. When adoption begins, its first setup questions remain full RES or selected parts, then update frequency; existing answers are reused. Setup then follows inspection, adaptation and verification within the user's authority.

1. **Understand the project.** Identify its purpose, current state, version, existing instructions and owners.
2. **Choose the RES reference.** Record the exact version and commit: the commit identifies the precise saved revision, including changes within a draft version.
3. **Reuse what works.** Connect existing instructions, decisions, tests and release procedures to RES. Add missing information where it belongs.
4. **Verify the result.** Check that people and AI can find the instructions, the commands work where tested, and unresolved gaps are visible.

A small project might keep its purpose, commands and approvals in one document plus a short current-work note. A larger team may already have a handbook, decision records and release checklists. RES can use either arrangement.

The outcome is a working set of references, not a pile of newly generated documents. Actual setup steps are in [the adoption guide](adoption.md).

### Existing projects keep their history

Assessment separates three questions: **Has it launched? Does it have a version? How is it governed?**

| Situation | RES's approach |
|---|---|
| New and unversioned | Assess the idea; initialize `0.0.1` when LIFE is adopted and setup permits it |
| Existing, launch still ahead | Preserve versions, accepted work and the current plan; address gaps |
| Already launched | Preserve releases and operating rules; assess current risks and the next change |
| Already governed | Map existing policies and evidence to RES, then fill missing coverage |
| Unclear history | Record uncertainty and resolve material questions without inventing evidence |

An existing project can fit more than one row. A version label alone does not prove that a launch happened, and a missing file with a particular name does not mean governance is absent.

RES adoption does not reset established versions or require an already launched product to launch again. See [project assessment](../workflows/project-assessment.md).

## Versions and launch

The **product's version** and the **RES version it uses** are separate. Updating documentation about RES does not automatically require a product release.

When the LIFE module is adopted, a new project with no established version starts at `0.0.1`. For a first launch still ahead under that module, final `1.0.0` follows:

- Completed delivery to the intended environment or audience.
- Passed applicable required launch checks and resolved launch blockers.
- Completed checks after launch.
- Owner acceptance of the actual result.

Until then, use a development or clearly marked release-candidate version. A planned date or successful test run alone does not establish launch completion. Published release history stays intact.

A **release gate** is simply a check or approval that must be satisfied before the relevant release step. Some checks happen before rollout; others verify its real result afterward. The [launch plan](../templates/launch-plan.md), [release workflow](../workflows/release.md) and [lifecycle standards](../standards/project-lifecycle.md) explain the details.

## A normal change, from request to result

**Understand → inspect → change → verify → review → release when authorized → check the result.**

The work should fit its impact. Correcting a sentence may need a content and link review. Changing account permissions needs checks that unauthorized people remain blocked. Changing stored data may need a recovery plan and testing in a representative environment.

The [verification plan](../templates/verification-plan.md) identifies the actual checks and when existing evidence can be reused. Failed or unrun checks are reported honestly.

Near launch, protect accepted behavior: **fix → test → owner acceptance → freeze**. Reopen an accepted area for a material reason; keep optional improvements in an owned follow-up list.

A push or merge can trigger a deployment automatically. Passing automated tests does not itself authorize production changes. Release authority and recovery arrangements remain explicit.

## Using AI without repeating everything

RES aims to reduce avoidable reading and repeated work:

- Keep a short project entry point that links to authoritative sources.
- Save the current objective, useful decisions, evidence links and next step.
- Read the rules and code relevant to the task rather than the full repository.
- Reuse unchanged material already in context; refresh missing or stale information.
- Run focused checks while developing, then the required final checks.
- Finish when the authorized task and applicable checks are complete.

Keep selected source files available; RES.md routes each task to enabled material. Do not automatically paste the library into every prompt. Saved notes help an agent resume; they are not proof that old deployment state or approval is still current.

Use one shared instruction source across tools. The [Claude](../templates/CLAUDE.md) and [Copilot](../templates/.github/copilot-instructions.md) adapters help connect to it. Verify that instructions load in the actual workspace; support varies.

The [AI session workflow](../workflows/ai-session.md) gives the working routine. Actual token savings depend on the tool and task; RES does not claim a measured cross-tool reduction.

## Working across different agents

RES supplies reusable guidance; the project's own records hold its accepted decisions and current work. Point each tool to those same records. Keep tool-specific entry files short and check their actual loading behavior.

For a handoff, identify the assignment, relevant evidence, blockers and next action. For concurrent work, assign ownership and integration responsibility before editing overlapping areas. The next agent refreshes the facts it needs; a previous agent's confidence is not evidence of a passing check or release approval.

Use [agent collaboration](../workflows/agent-collaboration.md) when helpful. The [handoff trial](../tests/agent-handoff/README.md) tests a fresh start and changed evidence without using a real project. It cannot establish broad reliability or token savings from a few runs.

## Keeping up with RES

After the full-RES-or-parts choice, setup presents **Weekly (recommended)**, with **Off**, daily and monthly alternatives. Nothing is scheduled until the choice is confirmed.

For enabled checks, setup records the time, timezone and where results appear, then verifies the mechanism:

- A **background schedule** runs through a supported scheduling service.
- A **session-start check** runs when an AI session begins and the check is due. It cannot run while no session is active.

Off disables both automatic methods. One-off checks remain available on request.

An update check compares source metadata and relevant local fingerprints before reading detailed content. Updates target RES-owned components and merge by default, preserving project customizations.

For changed areas, compare the clean source, current project version and incoming update. Review only new decisions: accept the merge, ignore the change, or explicitly overwrite the named area. Saved decisions remain valid while their content, dependencies and authority remain unchanged. A new repository commit alone does not require approval again.

A scheduled check prepares a proposal; it does not apply it. An authorized update verifies affected changes and records per-area sources if only part was accepted. Read [update checks](../workflows/res-updates.md) for the exact process.

Project checkpoints, task history, decisions, completed audits and test evidence remain project-owned even when they began as RES templates. Updates change only identified RES details in shared files; fresh templates do not replace filled records. See [project-record protection](../workflows/res-updates.md#protect-project-records).

## Adapt it, extend it or leave

Use one [project RES.md](../templates/RES.md) for selection, source pointers and setup-addition ownership. Installed projects keep selected local sources; reference-only users can work directly from the library. Adapters point to that same record.

[Customization](customization.md) covers local extensions. [Removal](removing-res.md) offers an optional risk assessment, skipping it, or cancelling before changes. Useful project knowledge and safeguards stay unless separately in scope. RES itself uses a [maintenance contract](maintaining.md), without claiming that structural checks prove full conformance.

## Where to find the details

| Need | Start here |
|---|---|
| Turn a new idea into a first useful version | [Beginner guide](getting-started.md) |
| Set up GitHub and save a first plan | [GitHub basics](github-basics.md) |
| Add RES to a project | [Setup prompt](../templates/adoption-prompt.md), [adoption guide](adoption.md) |
| Assess an idea or existing product | [Project assessment](../workflows/project-assessment.md) |
| Set the project's working rules | [Project contract](../templates/PROJECT.md), [agent entry point](../templates/AGENTS.md) |
| Preserve progress between sessions | [Current-state template](../templates/PROJECT_STATE.md), [AI sessions](../workflows/ai-session.md) |
| Prepare a launch or release | [Launch plan](../templates/launch-plan.md), [release workflow](../workflows/release.md) |
| Apply language or platform guidance | [Profiles](../profiles/README.md) |
| See examples at different risk levels | [Examples](../examples/README.md) |
| Review changes to RES | [Changelog](../CHANGELOG.md) |

## Contributing and checking RES itself

Start with [CONTRIBUTING.md](../CONTRIBUTING.md) and the repository's [AGENTS.md](../AGENTS.md). With Python 3.10 or newer, run from the repository root:

```sh
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py'
```

[GitHub Actions](https://github.com/CodebyRonin/ronin-engineering-standards/actions/workflows/validate.yml) checks repository structure, rule IDs, version consistency and local Markdown paths. These checks do not certify an application's compliance, prove every AI tool loads instructions, or measure token savings.

## Licensing

RES remains a draft for owner acceptance. Its standards, documentation, templates and supporting code use the [MIT License](../LICENSE). You can use, adapt and share them, including commercially; keep the copyright and license notice with copies or substantial portions. The license includes warranty and liability disclaimers. Your project's own license remains a separate choice. See [status and licensing](../README.md#status-and-licensing).
