# Add RES to a project

Paste this into the intended project's AI coding tool. It authorizes local setup within existing project restrictions; it does not grant a license or authorize publication or deployment.

```text
Help this project use RES:
https://github.com/CodebyRonin/ronin-engineering-standards

First ask whether I want weekly update checks (recommended), Off, or
daily/monthly. Keep any choice I already made. Wait for confirmation before
scheduling.

Read START_HERE.md from one verified RES revision and follow the setup path
that fits this project. Look at its current rules, version and launch
status. Keep what already works and add only what is missing. Read relevant
files instead of loading the whole repository.

Make only the local setup changes I have authorized. Check the result and
tell me what changed, which RES revision is used, and what still needs my
approval.

Do not deploy, publish, change permissions or licensing, or overwrite
unrelated work.
```

The agent begins with [START_HERE.md](../START_HERE.md), then reads setup details relevant to the observed project. Use the same source commit for all RES files. If access is unavailable, report it and use a verified local copy; never claim inaccessible material was read.

The result is a small, reviewable setup: selected revision and acceptance status, project stage and version, reused instruction/evidence sources, missing coverage, applicable checks and confirmed update preference. No new document is needed when an existing one serves the purpose.

Verify actual project checks and instruction discovery. For enabled updates, distinguish a registered background job from session-start checks; Off means neither. Prepare owner decisions still needed after completing safe, authorized work. Finish when setup is complete; do not use adoption as permission for a broad refactor or full historical audit.
