# Add RES to a project

Open the intended project in an AI coding tool and paste the prompt below. It authorizes local setup work in that project. Existing project restrictions still apply; publication and shared-environment actions need their own authority. This prompt does not grant a license to reuse RES.

## Copy this prompt

```text
Add Ronin Engineering Standard (RES) to this project:
https://github.com/CodebyRonin/ronin-engineering-standards

Read its README, adoption guide and relevant templates from one verified revision. Inspect this project, then create or adapt the governance, AI instructions, shared project memory, launch plan and verification setup it needs. Preserve existing work and use one authoritative set of instructions.

Align the setup with my vision and the project's risk. Pin the selected RES revision, identify any owner acceptance still needed, and make the local setup changes. Ask only for material decisions you cannot infer.

Ask me how often to check for RES updates: daily, weekly, monthly or manually. Configure my choice using a supported scheduler if available; otherwise explain the limitation and offer checks when an AI session starts. Check for updates and prepare recommendations; keep the adopted rules unchanged until I approve an upgrade.

Verify the setup and report what changed, what is actually configured, and any gaps. Do not deploy, publish, change licensing or permissions, or overwrite unrelated work.
```

## What the AI does with that request

Read [ADOPTION.md](../ADOPTION.md) and follow its steps. Resolve the source revision once, read its documents consistently, and report the full commit ID. If no revision has been accepted, prepare the setup and identify the specific owner decision still needed before claiming adoption. Respect actual permissions and existing task authority.

1. Inspect existing instructions, working tree, architecture, version sources, real check commands and deployment triggers. Reuse authoritative documents and preserve unrelated work.
2. Apply the [assessment workflow](../workflows/project-assessment.md) to the creator's vision and project baseline. Record material uncertainty, agreed launch scope and risk. Keep the product version separate from RES; initialize to `0.0.1` only if no version exists.
3. Adapt the [project contract](PROJECT.md), [shared agent instructions](AGENTS.md), current-state record and [launch plan](launch-plan.md), using existing equivalents where suitable. Add small tool adapters only where useful. Final `1.0.0` follows completed launch and the lifecycle gates.
4. Establish real commands and a [verification plan](verification-plan.md). Make appropriate local configuration changes within scope; prepare any additional permission or release-setting changes for review. Do not copy RES's validator and call that application testing.
5. Ask for the update cadence if not already given. Follow [RES update checks](../workflows/res-updates.md) and record the selected policy in the contract or [update-policy template](res-update-policy.md). Reuse an existing scheduler if available. Confirm missing scheduling details together; do not create duplicate jobs.
6. Verify actual instruction discovery, applicable project checks and the update mechanism. Report separately what was configured, tested, unavailable or awaiting approval. Do not claim a future background run happened because a reminder or workflow file was written.

Finish with the selected RES revision and acceptance status, creator/launch decisions, product version, created or adapted files, real commands, update cadence and mechanism, evidence, remaining gaps and next step. Stop when the authorized setup is complete.

If the AI cannot read GitHub, use a verified local copy and record its source. If it cannot edit the project, report that limitation and provide reviewable proposed changes. Unavailable access is not permission to bypass controls.
