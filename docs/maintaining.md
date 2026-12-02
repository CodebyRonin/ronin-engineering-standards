# How RES maintains itself

This guide explains how to maintain the RES library itself. Use it to place files correctly, write clear instructions and check a change before publishing it.

## How this repository works

- Purpose: help people build with confidence and creativity through structure, testing, focus and security.
- Product identity: [VERSION](../VERSION); public draft, no stable-release or full-conformance claim.
- Review scope: FULL standard for repository maintenance; use the [catalog](../standards/README.md), then read only task-relevant controls.
- Revision/evidence: the reviewed PR candidate, exact commit and automated-check run recorded in the PR; no second copied library of RES.
- Owner and authority: CodeByRonin and the specific authorized task; [governance](../foundation/governance.md) covers changes and exceptions.
- Risk: T2, maintained public engineering guidance with local validation tooling; no application deployment or production-data processing configured here.
- Current state: the active task/PR and actual Git/CI evidence; no duplicate permanent handoff.
- Extensions: none in this source tree; changes to RES are reviewed upstream changes.
- Updates: no separate self-update scheduler; proposed library changes arrive through PRs.

## Give each location one job

| Location | Purpose |
|---|---|
| Root entry and metadata files | Human overview, RES starting file, AI tool entry files, version/history and contribution entry |
| LICENSE | Standard MIT permission and disclaimer text; keep its wording intact |
| VERSION | The product's current version number; keep it machine-readable |
| foundation/ | Principles, scope and governance |
| standards/ | Numbered rules and topic catalog |
| workflows/ | Optional procedures for specific work |
| profiles/ | Optional technology guidance |
| templates/ | Copy only the starting records needed, including project RES.md |
| examples/ | Illustrations, not audited applications |
| docs/ | Adoption, explanation, customization, removal and maintenance guides |
| scripts/ | Dependency-free repository validation and its tests |
| tests/ | Repeatable agent behavior trials, synthetic fixtures and bounded results; optional for consuming projects |
| .github/ | This repository's automation and contribution configuration |

Prefer extending the correct existing file to creating another authority. Add a file only for a distinct purpose with an appropriate link. Keep copied install content separate from this source library and preserve the source revision.

## Write for people and AI

Use the simplest wording that preserves the meaning. Start each readable file with a human-readable summary of no more than three sentences: what the file does and, when useful, what the reader would change. For a procedure, prefer a short sequence such as **fix → test → owner acceptance → freeze**, then explain conditions that affect the result.

State who acts, when the instruction applies, what to do, and how the result is checked where those details matter. Define necessary technical terms where they appear. If judgment is needed, identify the decision, responsible role and record instead of leaving a vague “as appropriate.”

Keep one authoritative instruction; do not add a second simplified rulebook. Preserve exact rule IDs, requirement levels, exceptions and machine-readable syntax. Examples explain a rule and do not silently add requirements. Use supported comments or a module docstring for code and configuration summaries. Keep code and configuration as technical as they need to be. VERSION stays a machine-readable number, and LICENSE keeps the standard legal text; their purposes are explained in the repository map above.

Keep standalone licensing explanations at the bottom. Retain required notices and keep operational instructions about copying them with the relevant task.

Review every affected file for unclear references, long compound instructions and competing meanings. Keep existing concise wording when it already works. Do not rewrite published historical records just for style.

## Verification and publication

Use Python 3.10+:

```sh
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py'
```

Review meaningful changes, links, stable IDs, effects on the agreed scope, version/changelog consistency and preserved work. Structural checks do not prove every rule is met or that projects using RES comply.

The [workflow](../.github/workflows/validate.yml) runs on pull requests and manual invocation, with read-only contents access and no application deployment. Recheck actual triggers before consequential publication. Merge/release only within task authority; preserve history. Use a revert or forward correction to recover a repository change.

Test changes proportionately, record real evidence, and finish at the authorized outcome. Templates do not create real schedules or installations. Verify actual routing/removal in a project using RES before claiming runtime behavior. Never treat the library's product files as a removable installation.

For changes to handoff behavior, use the [agent trial](../tests/agent-handoff/README.md) when useful. Fresh test agents get only the assigned fixture, never the author's conversation or scoring key. Keep trials outside source files, use synthetic data and report unsuccessful or unavailable runs. The active task/PR remains RES's own checkpoint; name concurrent assignments and preserve the publishing boundary there.
