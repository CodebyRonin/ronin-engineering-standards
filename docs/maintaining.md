# How RES maintains itself

RES follows the same ideas it recommends: one authority path, small changes, explicit scope, useful tests, preserved history and a clear handoff. This contract applies to the library itself.

## Working contract

- Purpose: help people build with confidence and creativity through structure, testing, focus and security.
- Product identity: [VERSION](../VERSION); public draft, no stable-release or full-conformance claim.
- Review scope: FULL standard for repository maintenance; use the [catalog](../standards/README.md), then read only task-relevant controls.
- Revision/evidence: the reviewed PR candidate, immutable commit and CI run recorded in the PR; no second vendored copy of RES.
- Owner and authority: CodeByRonin and the specific authorized task; [governance](../foundation/governance.md) covers changes and exceptions.
- Risk: T2, maintained public engineering guidance with local validation tooling; no application deployment or production-data processing configured here.
- Current state: the active task/PR and actual Git/CI evidence; no duplicate permanent handoff.
- Extensions: none in this source tree; changes to RES are reviewed upstream changes.
- Updates: no separate self-update scheduler; proposed library changes arrive through PRs.

## Give each location one job

| Location | Purpose |
|---|---|
| Root entry and metadata files | Human overview, RES routing, tool discovery, version/history and contribution entry |
| foundation/ | Principles, scope and governance |
| standards/ | Canonical numbered controls and module catalog |
| workflows/ | Optional procedures for specific work |
| profiles/ | Optional technology guidance |
| templates/ | Copy only the starting records needed, including project RES.md |
| examples/ | Illustrations, not audited applications |
| docs/ | Adoption, explanation, customization, removal and maintenance guides |
| scripts/ | Dependency-free repository validation and its tests |
| .github/ | This repository's automation and contribution configuration |

Prefer extending the correct existing file to creating another authority. Add a file only for a distinct purpose with an appropriate link. Keep copied install content separate from this source library and preserve provenance.

## Verification and publication

Use Python 3.10+:

```sh
python scripts/validate.py
python -m unittest discover -s scripts -p 'test_*.py'
```

Review meaningful changes, links, stable IDs, scope implications, version/changelog consistency and preserved work. Structural checks do not prove all controls or consuming projects comply.

The [workflow](../.github/workflows/validate.yml) runs on pull requests and manual invocation, with read-only contents access and no application deployment. Recheck actual triggers before consequential publication. Merge/release only within task authority; preserve history. Use a revert or forward correction to recover a repository change.

Test changes proportionately, record real evidence, and finish at the authorized outcome. Templates do not create real schedules or installations. Verify actual routing/removal in a consuming environment before claiming runtime behavior. Never treat the library's product files as a removable installation.
