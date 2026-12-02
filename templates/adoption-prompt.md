# Add RES to a project

This prompt asks an AI coding tool to help add RES to your project. Paste it into the intended project's workspace. It permits local setup within existing restrictions, not publication, deployment or changes to the project's own license.

```text
Help this project use RES:
https://github.com/CodebyRonin/ronin-engineering-standards

First ask: use full RES as provided (recommended), or choose only parts?
Then ask: weekly update checks (recommended), Off, or daily/monthly?
Keep choices I already made. Wait for my answers before activating them.

Start at RES.md from one verified source revision. Inspect what this
project already has. Preserve its rules, versions and working practices.
Keep one short project RES.md for confirmed choices, source paths,
extensions and exact setup additions.

Keep populated project records through updates, uninstalling and reinstalls.
Never replace progress, decisions or test history with new templates.

Connect each AI tool to the same project instructions and checkpoint.
For shared work, record task ownership and verify a fresh agent can resume.

Read only included parts relevant to the task, even with full RES.
Use local copies or referenced sources. Add only the setup this project
needs. Make instructions clear for humans and AI: say when they apply,
what to do and how to check the result. Explain necessary technical terms.

Verify what works and report the revision, changes and gaps.
Do not deploy, publish, change permissions or licensing, or overwrite
unrelated work.
```

The agent begins with [RES.md](../RES.md), then reads setup details relevant to the observed project. Use the same source commit for all RES files. If access is unavailable, report it and use a verified local copy; never claim inaccessible material was read.

Keep selections in one entry file. Track exact setup additions for removal, and do not automatically load disabled modules or generate every template. Reference-only use needs no installation.

The result is a small, reviewable setup: selected revision and acceptance status, project stage and version, reused instruction/evidence sources, missing coverage, applicable checks and confirmed update preference. No new document is needed when an existing one serves the purpose.

Verify actual project checks and instruction discovery. For enabled updates, distinguish a registered background job from session-start checks; Off means neither. Prepare owner decisions still needed after completing safe, authorized work. Finish when setup is complete; do not use adoption as permission for a broad refactor or full historical audit.

## Licensing

RES uses the [MIT License](../LICENSE). Keep its notice with copied material; the setup prompt does not authorize changing the project's own license.
