# Ronin Engineering Standard (RES)

**A practical playbook for building software you can understand, trust, maintain and safely release.**

## Add RES to your project with one prompt

Open your project's workspace in an AI coding tool and paste this:

```text
Add Ronin Engineering Standard (RES) to this project:
https://github.com/CodebyRonin/ronin-engineering-standards

First ask me: "Keep weekly RES update checks (recommended), turn them off, or choose daily/monthly?" Use weekly as the default selection. If I already gave a preference, use it without asking again. Wait for my answer before configuring checks; silence is not confirmation.

Read its README, adoption guide and relevant templates from one verified revision. Inspect this project, then create or adapt the governance, AI instructions, shared project memory, launch plan and verification setup it needs. Preserve existing work and use one authoritative set of instructions.

Align the setup with my vision and the project's risk. Pin the selected RES revision, identify any owner acceptance still needed, and make the local setup changes. Ask only for material decisions you cannot infer.

If checks are on, confirm the timing and configure my choice using a supported scheduler if available; otherwise explain the limitation and offer checks when an AI session starts. Off means no automatic checks; I can still request a one-off check. For enabled checks, report updates and prepare recommendations; keep the adopted rules unchanged until I approve an upgrade.

Verify the setup and report what changed, what is actually configured, and any gaps. Do not deploy, publish, change licensing or permissions, or overwrite unrelated work.
```

The AI needs read access to RES and access to edit your project. If it cannot open GitHub, provide a local copy of a verified RES revision. It should report inaccessible sources rather than pretend it read them. The [setup guide](templates/adoption-prompt.md) explains the expected result.

The first setup question offers **weekly checks by default**, **Off**, or a different cadence (**daily/monthly**). Nothing is scheduled until you confirm. Off disables automatic checks, including session-start checks; you can still request a one-off check. For enabled checks, setup confirms the time and timezone, where results appear, and whether a background schedule is actually active. New RES changes are proposed for review before your project adopts them. See [keeping RES current](workflows/res-updates.md).

For the owner and users with permission to reuse RES; see [status and licensing](#status-and-licensing).

**Version 0.2.2 · Draft for owner acceptance · CodeByRonin**

RES helps you answer the questions that matter on a software project: What are we building? Where does this code belong? How will we prove it works? What should the AI remember? Who can approve a production release?

It brings those answers together so you, another developer, and your AI tools can follow the same way of working. Use it for a small script, a desktop app, a website or a larger service. The amount of planning, testing and review scales with the risk.

## What this helps you do

- **Turn the idea into an achievable launch.** Assess the creator's vision, agree the smallest useful outcome, and identify risks and blockers before building.
- **Keep the code understandable.** Reuse existing functionality, give important logic one home, and avoid unnecessary complexity.
- **Build in security and reliability.** Protect data, handle failure, and plan how to recover from a bad release.
- **Make AI work more efficiently.** Save useful project knowledge, read relevant files, and avoid rediscovering the same answers every session.
- **Test with purpose.** Check affected behavior and required release gates without repeatedly running work that adds no evidence.
- **Stay in control.** Make ownership, approvals, exceptions and unfinished work visible. That is what “governance” means here.

RES provides instructions, templates and review practices. Your project still needs its own working tests, CI checks, permissions and release controls. A document cannot enforce those by itself or guarantee that an AI follows it.

## What the setup does

For CodeByRonin projects and other users with permission to reuse the materials, follow these steps. External users should read the licensing note below first.

1. **Choose the version you are adopting.** Keep a local copy of that exact RES revision, usually under `docs/res/`, and record its full commit ID. Everyone then has the same reference even when the upstream standard changes.
2. **Assess the idea and write the project's instructions.** Use the [project assessment](workflows/project-assessment.md) to agree the creator's vision, launch scope and next step. Start the product at `0.0.1` if no version exists; preserve existing versions. Start with [PROJECT.md](templates/PROJECT.md) for purpose, commands, risk and release rules, and [AGENTS.md](templates/AGENTS.md) for AI instructions. Fill in the blanks. Improve existing documents instead of creating competing copies.
3. **Give the next session a short starting point.** Use [PROJECT_STATE.md](templates/PROJECT_STATE.md), or your existing handoff, for current work, decisions, evidence and the next step. Keep detailed records elsewhere and link to them.
4. **Connect instructions to real checks.** Define which tests run during development and which are required before release. Set up the relevant CI and approval controls. Open a fresh AI session and verify that it finds the instructions and uses the documented commands.
5. **Choose when to check for improvements.** Confirm the default weekly checks, choose daily/monthly, or turn automatic checks off. Record and verify the chosen mechanism; review proposed updates before changing the project's pinned revision.

The [adoption guide](ADOPTION.md) walks through the setup and where each file goes. The [copyable setup prompt](templates/adoption-prompt.md) lets an AI help you do it. It is a request for a setup task, not an automatic installer.

For future projects, turn your completed, sanitized setup into a starter repository you own. Replace its project details, commands, risk assessment and release policy each time. Do not carry over secrets, old task status or past approvals. Cloning RES alone does not configure all your other projects.

## From an idea to a completed launch

**Understand the vision → assess feasibility and risk → agree the launch scope → build and verify small milestones → stabilize → launch and check the result → publish 1.0.0.**

A new project with no version starts at **`0.0.1`**. It stays in development or an explicitly marked release-candidate state until its initial launch is complete. **Final `1.0.0` means the applicable required launch gates passed, launch blockers are resolved, the actual rollout and post-launch checks are complete, and the owner accepted the result.** A green CI run or a planned launch date is not enough.

The [assessment workflow](workflows/project-assessment.md) helps a developer or AI understand the creator's intent and recommend a practical path. The [launch plan](templates/launch-plan.md) records ordered milestones, gates, evidence and remaining work. These can be short sections in existing documents; RES does not require a pile of new paperwork.

Keep one clear distinction throughout: what works today, what is approved next, and what is only a future idea. Near launch, use **fix → test → owner acceptance → freeze** for accepted areas. Reopen them when evidence or requirements justify it, and keep optional polish on an owned follow-up list.

Your product version is separate from the RES version it adopts. RES itself already has a version; this draft update does not reset it. Existing projects keep their release history.

## Use it with Claude, Codex, Copilot or another AI

Keep one shared set of project instructions. Start with the project `AGENTS.md`; add the small [Claude adapter](templates/CLAUDE.md) or [Copilot adapter](templates/.github/copilot-instructions.md) where useful. Point other tools' supported instruction mechanisms at the same documents. Verify discovery in the actual tool and workspace; support varies.

At the start of a session, the AI reads project instructions and current state, then opens the standards and code relevant to the task. At a meaningful handoff, it updates the short state record so the next session can continue. Saved notes guide investigation; current code, Git and deployment evidence establish what is true now.

The [AI session workflow](workflows/ai-session.md) explains the routine:

- Keep a short project summary instead of a growing transcript.
- Link to authoritative files instead of duplicating rules for every AI tool.
- Use targeted searches and recent handoffs instead of loading the entire history.
- Use focused checks during development and a clear final release checklist.
- Reuse valid evidence only when its inputs still match and project policy permits it.
- Finish once the authorized task and required checks are complete.

These practices aim to reduce repeated work, token use and CI time. Actual savings depend on the project and tool; measure them before claiming a percentage improvement.

## What a normal change looks like

**Understand the request → inspect the relevant code → make a focused change → verify it → review it → release when authorized → check the result.**

A wording correction may need a diff review and link check. An account-permission change needs authorization tests and review. A database migration needs representative testing and a recovery plan. Your [verification plan](templates/verification-plan.md) records which checks apply and why.

Before a production push, check the exact candidate, current evidence, deployment target, recovery readiness and authority. A push or merge may trigger deployment automatically. Passing tests does not itself authorize that deployment. After release, run required health checks. See the [release workflow](workflows/release.md).

## Find what you need

| Document | What it gives you |
|---|---|
| [Idea assessment](workflows/project-assessment.md) | A practical route from the creator's vision to an agreed launch plan |
| [Launch plan](templates/launch-plan.md) | Milestones, blockers, evidence and the final 1.0.0 decision |
| [RES update checks](workflows/res-updates.md) | Weekly by default, daily/monthly alternatives, or Off; reviewed upgrades |
| [Adoption guide](ADOPTION.md) | Steps for adding RES to a new or existing project |
| [Principles](PRINCIPLES.md) | The engineering values behind decisions |
| [Governance](GOVERNANCE.md) | Who decides, how risk changes the process, and how exceptions work |
| [Standards](standards/README.md) | Specific requirements with stable IDs for review and audits |
| [Workflows](workflows/README.md) | Practical steps for development, AI sessions, review and release |
| [Templates](templates/README.md) | Starting documents you adapt to your project |
| [Profiles](profiles/README.md) | Extra guidance for particular languages and platforms |
| [Examples](examples/README.md) | Illustrations at different risk levels |
| [Changelog](CHANGELOG.md) | What to review before upgrading |

In the standards, **MUST** means required when applicable, **SHOULD** means expected unless you record a good reason, and **MAY** means optional. A rule such as `AI-009` gives a reviewer a precise reference instead of vague feedback.

## Check this standards repository

Maintaining RES itself? Read the root [AGENTS.md](AGENTS.md). With Python 3.10 or newer, run:

```sh
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py'
```

No third-party Python packages are required. [GitHub Actions](https://github.com/CodebyRonin/ronin-engineering-standards/actions/workflows/validate.yml) runs these checks on pull requests and supports manual runs. They check RES structure, rule IDs, version consistency and local Markdown link targets. They do not audit your application's code, certify compliance, or measure AI token savings.

## Status and licensing

RES is a public draft at [CodebyRonin/ronin-engineering-standards](https://github.com/CodebyRonin/ronin-engineering-standards). It is not an accepted normative release. Projects adopt a specific revision deliberately; updates are reviewed, not silently applied.

No license has been selected. Public visibility is not a general permission to reuse or redistribute these materials; external reuse needs appropriate permission from CodeByRonin. See [GitHub's licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository). This setup guide does not grant a license.

Keep credentials, customer data and private project implementation details out of this standards repository.
