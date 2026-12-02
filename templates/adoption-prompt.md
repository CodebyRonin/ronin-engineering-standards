# Set up a project to use RES

For the owner or an authorized user, copy the request below into the AI tool working in the application repository. Replace inputs first. If the revision or risk tier is undecided, ask the agent to propose it before recording acceptance. This prompt does not grant a license or configure other projects automatically.

```text
Help this project adopt Ronin Engineering Standard (RES).

Project and purpose: [name and intended outcome]
Project repository/workspace: [intended project]
RES source: https://github.com/CodebyRonin/ronin-engineering-standards
Approved RES version and full commit ID: [version + commit, or selection pending]
Owner and release authority: [person or role]
Authorized setup scope: [local docs, tests/CI edits, branch/PR actions, as applicable]
Stop before: [actions not authorized]

Inspect existing instructions, working tree, architecture, test commands and deployment triggers first. Preserve existing work. Reuse authoritative documents instead of creating a competing governance system.

If the RES revision is not selected, propose one and obtain owner acceptance before recording adoption. Keep the chosen snapshot available locally, normally in docs/res/, and record its full commit ID. A link or version label is not proof of files actually read.

Before implementation, assess the creator's vision, users, problem, constraints, feasibility, risks, smallest useful launch, non-goals and observable success. Reuse an existing assessment; confirm only material unresolved decisions. Separate current truth, authorized work and future ideas. Preserve the creator's intent and record recommendations honestly.

Inspect product versions in manifests, tags and release history. Initialize to 0.0.1 only if none is established; do not reset existing versions. Keep product and RES versions separate. Create or reuse an ordered launch plan with required gates, evidence, blockers, owners and optional follow-ups. Reserve final 1.0.0 for a completed launch with applicable required gates passed, blockers resolved, post-launch checks complete and owner acceptance. Use a 0.x or explicitly marked prerelease candidate beforehand. Protect accepted behavior during stabilization and reopen it only for a material reason.

Adapt the project contract and shared AGENTS.md. Add small tool adapters only where useful. Establish one concise current-state/handoff record, reusing an existing file when suitable. Save decisions and evidence links so later sessions can resume without reading the full history. Never copy secrets, private production data or old approvals.

Propose the risk tier, profiles, real commands, required checks and approval boundaries. Fill verified details; ask only for consequential missing decisions. Create a verification plan with focused development checks and required release gates. Define when earlier evidence can be reused and what invalidates it. Check what a push or merge triggers before performing one.

Implement setup changes within the authorized scope. Prepare additional required configuration for review; do not silently weaken protections or claim documentation enforces them. Do not deploy, publish a release, change licensing or change permissions unless explicitly authorized.

Verify setup using available instruction-loading diagnostics and a read-only orientation. Report the tool/surface actually checked. Use real project checks; RES's validator does not test this application.

Finish with: changes, adopted revision or pending acceptance, creator decisions and launch scope, product version, risk tier, commands/gates, current-state location, actual verification, open gaps and next step. Stop when the authorized setup is complete.
```
