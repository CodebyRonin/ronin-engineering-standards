# Understanding RES

[← Back to the overview](../README.md)

**Ronin Engineering Standard (RES) is a shared way of working for people and AI building software.** It connects the creator's goal to practical engineering decisions, useful checks and clear responsibility.

This guide is optional background reading. For an AI setup task, begin with [START_HERE.md](../START_HERE.md); for a routine task, use the project's own instructions.

[The building blocks](#the-building-blocks) · [Project setup](#what-happens-during-setup) · [Versions and launch](#versions-and-launch) · [AI efficiency](#using-ai-without-repeating-everything) · [Updates](#keeping-up-with-res) · [Repository map](#where-to-find-the-details)

## The building blocks

Think of RES as a reference library with four useful layers:

| Layer | What it answers | Where to read |
|---|---|---|
| Principles | What makes a good engineering decision? | [Principles](../PRINCIPLES.md) |
| Governance | Who decides, what is required, and how are exceptions handled? | [Governance](../GOVERNANCE.md) |
| Standards | What does this kind of work need to satisfy? | [Standards](../standards/README.md) |
| Workflows and templates | How do we put that into practice? | [Workflows](../workflows/README.md), [templates](../templates/README.md) |

The numbered standards are the authoritative requirements. Guides explain them; templates help record them. A template's existence does not require every project to create another file.

In the standards:

- **MUST** is required when applicable.
- **SHOULD** is expected; a deviation needs a recorded reason.
- **MAY** is optional.

Each rule has a stable label, such as `AI-009`, so a developer or reviewer can point to a specific requirement. Applicable requirements still matter even when they are not loaded into the current AI conversation.

## What happens during setup

The [setup prompt](../templates/adoption-prompt.md) asks about update frequency first. It then guides the AI through inspection, adaptation and verification within the user's authority.

1. **Understand the project.** Identify its purpose, current state, version, existing instructions and owners.
2. **Choose the RES reference.** Record the exact version and commit: the commit identifies the precise saved revision, including changes within a draft version.
3. **Reuse what works.** Connect existing instructions, decisions, tests and release procedures to RES. Add missing information where it belongs.
4. **Verify the result.** Check that people and AI can find the instructions, the commands work where tested, and unresolved gaps are visible.

A small project might keep its purpose, commands and approvals in one document plus a short current-work note. A larger team may already have a handbook, decision records and release checklists. RES can use either arrangement.

The outcome is a working set of references, not a pile of newly generated documents. Actual setup steps are in [ADOPTION.md](../ADOPTION.md).

### Existing projects keep their history

Assessment separates three questions: **Has it launched? Does it have a version? How is it governed?**

| Situation | RES's approach |
|---|---|
| New and unversioned | Assess the idea and initialize `0.0.1` within setup authority |
| Existing, launch still ahead | Preserve versions, accepted work and the current plan; address gaps |
| Already launched | Preserve releases and operating rules; assess current risks and the next change |
| Already governed | Map existing policies and evidence to RES, then fill missing coverage |
| Unclear history | Record uncertainty and resolve material questions without inventing evidence |

An existing project can fit more than one row. A version label alone does not prove that a launch happened, and a missing file with a particular name does not mean governance is absent.

RES adoption does not reset established versions or require an already launched product to launch again. See [project assessment](../workflows/project-assessment.md).

## Versions and launch

The **product's version** and the **RES version it uses** are separate. Updating documentation about RES does not automatically require a product release.

For a new project with no established version, the starting point is `0.0.1`. For a first launch still ahead, final `1.0.0` follows:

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

Keep the full adopted standard available, but do not automatically paste it into every prompt. Saved notes help an agent resume; they are not proof that old deployment state or approval is still current.

Use one shared instruction source across tools. The [Claude](../templates/CLAUDE.md) and [Copilot](../templates/.github/copilot-instructions.md) adapters help connect to it. Verify that instructions load in the actual workspace; support varies.

The [AI session workflow](../workflows/ai-session.md) gives the working routine. Actual token savings depend on the tool and task; RES does not claim a measured cross-tool reduction.

## Keeping up with RES

Setup presents **Weekly (recommended)** first, with **Off**, daily and monthly alternatives. Nothing is scheduled until the choice is confirmed.

For enabled checks, setup records the time, timezone and where results appear, then verifies the mechanism:

- A **background schedule** runs through a supported scheduling service.
- A **session-start check** runs when an AI session begins and the check is due. It cannot run while no session is active.

Off disables both automatic methods. One-off checks remain available on request.

An update check compares the upstream revision before reading a large amount of content. A new revision gets a relevant change review. Existing project rules remain in place until a specific upgrade is approved. Read [update checks](../workflows/res-updates.md) for failures, scheduling limitations and review behavior.

## Where to find the details

| Need | Start here |
|---|---|
| Add RES to a project | [Setup prompt](../templates/adoption-prompt.md), [adoption guide](../ADOPTION.md) |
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

RES remains a draft for owner acceptance. See the [status and licensing note](../README.md#status-and-licensing) before external reuse.
