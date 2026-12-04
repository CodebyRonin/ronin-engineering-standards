# Plan and start a project with RES

This prompt helps a person or AI turn an idea into an agreed plan and the setup it needs. Use it for a new idea or an existing project; existing work stays in place. It requests planning and scoped local setup, not publication, deployment or changes to the project's license.

```text
Help me plan and start my project using RES:
https://github.com/CodebyRonin/ronin-engineering-standards

My idea or existing project: [describe it in a sentence or two]

Start at RES.md, then use docs/getting-started.md to guide me.
Ask one useful question at a time. Help me agree on the first useful
version and a short plan before coding. Preserve existing project work.
Explain setup as we need it, including GitHub if I am new to it.
Follow RES's setup choices and the standards we adopt.
Finish with the agreed plan, anything still undecided and one next step.
Do not publish or deploy without my authorization.
```

Start at [RES.md](../RES.md) using one verified source commit. For a new builder, use [the beginner guide](../docs/getting-started.md); for a project with an agreed plan and working tools, go to [adoption details](../docs/adoption.md) and skip completed stages. If the source is inaccessible, report that and use a verified local copy; do not claim unread instructions were followed.

Clarify the creator's goal, smallest useful first version, acceptance conditions and next task before implementation. Reuse accepted decisions and existing planning records. Preliminary planning is reference use, not automatic adoption of the standard.

When RES setup begins, first ask full RES or selected parts, then weekly update checks, Off or daily/monthly. Preserve existing answers and wait for missing choices. Keep selections and the exact source in one project entry point. Read only task-relevant selected guidance and copy only missing material; keep project history protected through updates and removal.

For GitHub setup, guide the person through the [account and repository steps](../docs/github-basics.md). Reuse existing repositories. Confirm the intended account, project and visibility before an authorized external write; do not change existing permissions or create accounts on the user's behalf. A saved plan is not permission for a release.

Finish with the agreed plan or unresolved decisions, the source used, actual setup and check results, and one useful next step. Distinguish a configured schedule from a verified run and source access from fresh-session loading. Do not claim automatic synchronization or compliance from copied files.

## Licensing

RES uses the [MIT License](../LICENSE). Keep its notice with copied material; the setup prompt does not authorize changing the project's own license.
