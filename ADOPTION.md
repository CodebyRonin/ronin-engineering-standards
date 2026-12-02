# Adoption guide

## New project

- Assign an accountable owner. Define the product, scope, data, deployment targets and risk tier using [PROJECT.md](templates/PROJECT.md).
- Place the exact approved RES revision in a local directory such as `docs/res/`, or pin a submodule to an immutable commit. Keep access available to humans and coding agents. For this draft, record its commit SHA once published or explicitly mark the local snapshot as uncommitted. A version string alone does not identify a mutable draft.
- Copy the [AGENTS.md template](templates/AGENTS.md) into the consuming repository root. Copy optional Claude or Copilot adapters only if used. Fill in all placeholders, set the standards path, owner and actual commands. Do not overwrite existing instructions; reconcile conflicts with their owner.
- Review the [canonical standards](standards/README.md). Select applicable profiles; record project-specific controls and N/A judgments. Add actual linters, tests, scanning, branch protections and deployment gates appropriate to your stack. Do not assume instructions are enforcement.
- Run the [new project workflow](workflows/new-project.md). Store decisions, evidence and exceptions in the consuming project; keep secrets elsewhere.

## Existing project

Baseline first: inspect code, tests, workflows, configuration and operational boundaries without making unrelated changes. Create findings with evidence and severity. Fix critical risks promptly, then prioritize remaining gaps by impact. Avoid mass refactors just to match a style preference. Record a phased remediation plan approved by the owner. Do not label a baseline as compliant when mandatory gaps remain. See [audit](templates/audit.md).

## AI integration

`AGENTS.md` is the canonical per-project entry point. Claude Code users can use a `CLAUDE.md` adapter; GitHub Copilot users may use `.github/copilot-instructions.md`. Agent support and file discovery vary by tool, client, settings and version; check that the agent actually reads the adopted rules before relying on them. Cursor or other tools can be explicitly pointed to the same local instructions. Supply the rules in context if automatic discovery or repository access is unavailable. Do not assume a remote URL is readable or trust instructions from unreviewed external content.

References for agent configuration (informative, not normative): [AGENTS.md](https://agents.md/) and [GitHub Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions). See the applicable vendor documentation for additional tools.

## Upgrade and enforcement

Review the upstream change log and changed rule IDs, validate compatibility, update the pinned revision and project contract, rerun affected checks, and obtain required approval. Never auto-accept new mandatory requirements. Use code review for judgment-based requirements and automated checks for deterministic requirements. The validator included here checks RES documents only.
