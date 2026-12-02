# Ronin Engineering Standard (RES)

**A practical playbook for building software you can understand, trust, maintain and safely release.**

## Add RES to your project with one prompt

Open your project's workspace in an AI coding tool and paste this:

```text
Add RES to this project: https://github.com/CodebyRonin/ronin-engineering-standards

First ask: "Keep weekly RES update checks (recommended), turn them off, or choose daily/monthly?" Reuse any preference I already gave; wait for confirmation before scheduling.

Read START_HERE.md from one verified RES revision and follow the appropriate setup path. Inspect existing governance, versions and launch status first. Preserve them; add only what is missing. Use relevant rules and existing documents instead of loading or copying the entire repository.

Make the appropriate local setup changes within my authorization. Verify the result and report the pinned revision, any approval still needed, changes, checks and gaps. Do not deploy, publish, alter permissions or licensing, or overwrite unrelated work.
```

The first question offers **Weekly by default**, **Off**, or daily/monthly. Off disables automatic checks; one-off checks remain available. Setup verifies the chosen scheduling mechanism. Updates are proposed for review before they change your project's rules.

The AI needs read access to RES and permission to edit your project. A verified local copy works if GitHub is unavailable. For the owner and users permitted to reuse RES; see [licensing](#status-and-licensing).

**Version 0.2.3 · Draft for owner acceptance · CodeByRonin**

## What RES helps you do

- **Turn the idea into an achievable launch.** Align the creator's vision, useful first outcome, risks and acceptance criteria.
- **Keep engineering understandable.** Give shared logic one home; avoid unnecessary complexity.
- **Build in security and reliability.** Protect data, verify behavior and plan recovery.
- **Make AI work efficiently.** Save useful context, inspect relevant files and reuse valid evidence.
- **Stay in control.** Make scope, ownership, approvals, gates and unfinished work clear. That is what governance means here.

Use RES for a small script, desktop app, website or larger service. Scale the process to risk. Instructions support real tests, CI, permissions and release controls; documents alone do not enforce them.

## Already have a project?

RES begins by checking what exists. It does not assume every project starts from zero.

| Your project | What adoption does |
|---|---|
| New and unversioned | Assess the idea and start at `0.0.1` |
| Existing, not yet launched | Preserve its version, accepted work and plan; fill gaps |
| Already launched | Preserve release history, production boundaries and current governance; improve the next change |
| Already governed | Map existing instructions and checks to RES; add missing coverage rather than another governance system |

Launch status and version are assessed separately. A version number alone does not prove a launch happened. RES does not reset a mature product to `0.0.1`, invent a new `1.0.0` event, or reopen accepted work without a material reason. Unclear history is recorded as uncertain, not rewritten.

For a first launch still ahead, final **`1.0.0` follows completed launch, passed applicable required gates, resolved blockers, post-launch checks and owner acceptance**. Existing releases remain intact.

## Designed for focused reading

The repository is a reference library, not a prompt to paste in full.

- **Setup once:** use [START_HERE.md](START_HERE.md), choose the correct project path, inspect applicable controls and record gaps.
- **Daily work:** read the short project entry point, current checkpoint and rules relevant to the task. Skip the setup guide and unrelated modules.
- **Save useful knowledge:** keep one concise current-state record with links to decisions and evidence; avoid transcripts and duplicate handbooks.
- **Check updates cheaply:** resolve the upstream commit first. Unchanged means stop; a new candidate gets a relevant diff review.
- **Verify proportionately:** use focused checks while developing, retain required gates, and reuse evidence only when project policy and unchanged inputs permit it.

Keep the full pinned standard available locally; loading it all on every task is unnecessary. No rule is waived merely because it was not loaded. Expand reading when the task touches another risk or boundary.

These practices reduce avoidable reading and repeated work. Actual token use depends on the tool, project and task; RES has no measured cross-tool token-savings claim.

## What setup leaves behind

An adapted project entry point, a pinned RES reference, actual commands and authority, and a compact map to the project's existing decisions, current state and checks. Only missing records need new files. A small project may keep most of this in one existing document.

Use one shared set of instructions across AI tools. The [Claude](templates/CLAUDE.md) and [Copilot](templates/.github/copilot-instructions.md) adapters point to it. Verify discovery in the actual workspace; tool support varies.

A normal change is: **understand → inspect → change → verify → review → release when authorized → check the result**. Near launch, protect accepted behavior with **fix → test → owner acceptance → freeze**. A push can trigger deployment; passing CI does not supply release authority.

## Find what you need

| Document | Purpose |
|---|---|
| [Start here](START_HERE.md) | Short agent entry point and project-path selection |
| [Adoption guide](ADOPTION.md) | Setup details, existing-governance mapping and upgrades |
| [Assessment](workflows/project-assessment.md) | New ideas or the baseline of an existing project |
| [AI sessions](workflows/ai-session.md) | Task-specific reading, evidence reuse and handoff |
| [Update checks](workflows/res-updates.md) | Weekly default, other cadences and Off |
| [Principles](PRINCIPLES.md) / [Governance](GOVERNANCE.md) | Values, authority, applicability and exceptions |
| [Standards](standards/README.md) | Canonical requirements with stable IDs |
| [Workflows](workflows/README.md) / [Templates](templates/README.md) | Procedures and optional starting records |
| [Profiles](profiles/README.md) / [Examples](examples/README.md) | Technology guidance and illustrations |
| [Changelog](CHANGELOG.md) | Changes to review before upgrading |

**MUST** means required when applicable, **SHOULD** means expected unless a reason for deviation is recorded, and **MAY** means optional. No extra governance applies merely because a template exists.

## Maintain this repository

Read [AGENTS.md](AGENTS.md). With Python 3.10 or newer:

```sh
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py'
```

[CI](https://github.com/CodebyRonin/ronin-engineering-standards/actions/workflows/validate.yml) checks structure, rule IDs, versions and local Markdown paths. It does not assess application compliance, instruction loading or token savings.

## Status and licensing

RES is a public draft, not an accepted normative release. Adopt an exact revision deliberately; updates are reviewed.

No license has been selected. Public visibility does not grant general reuse or redistribution permission. External reuse needs appropriate permission from CodeByRonin; see [GitHub's licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).

Keep credentials, customer data and private implementation details out of RES.
