# Ronin Engineering Standard (RES)

**A shared playbook for turning software ideas into well-run projects.**

RES helps you, your developers and your AI tools agree on **what to build, how to check it, and when it is ready to launch**, based on a shared [set of standards](standards/README.md). Use it whether you are learning, building on your own, or working with a team.

Adapt the standards to your project's needs at any time. Keep changes clear and concise: **what changes, why, and how to check the result.** See [how to customize RES](docs/customization.md#adapt-the-standards-at-any-time).

**Open source, improved together.** Ideas, suggestions and constructive feedback are welcome. [Help improve RES](CONTRIBUTING.md).

[Get started](#get-started) · [How it helps](#how-res-helps) · [Read the full guide](docs/guide.md)

## Get started

**Open your project in an AI coding tool and paste this prompt.** The AI will read RES and help fit it to your project.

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

Your AI needs access to this repository and permission to edit your project. If it cannot open GitHub, you can provide a verified local copy. Prefer to set things up yourself? Follow the [setup guide](docs/adoption.md).

## How RES helps

| You want to… | RES helps you… |
|---|---|
| Turn an idea into a plan | Clarify the goal, choose a useful first release and spot risks early |
| Build with fewer surprises | Keep code understandable, protect data and check that changes work |
| Work across AI tools | Share goals, decisions and progress; give each agent only the context its task needs |
| Know when to launch | Define required checks, resolve blockers and confirm the result |
| Keep everyone aligned | Record decisions, responsibilities and who can approve changes |

That last part is **governance**: a clear agreement about how the project is run and who decides.

RES provides guidance and starting documents. Your project still needs real tests and working release controls; copying documents alone does not make it safe or complete.

## Keep different AI agents aligned

When you move between tools such as Claude, Codex or Grok, the next agent needs to know **what was agreed, what actually works and what to do next**. RES helps keep that knowledge in your project instead of only in a chat.

**One shared starting point → a clear task → checked work → a short handoff.**

Use existing project records. Keep accepted decisions, current progress, task ownership and launch boundaries easy to find. Agents working at the same time need separate assignments and someone responsible for combining their changes.

This does not create automatic shared memory or guarantee that a tool follows instructions. Verify each tool's access and try a fresh session. Read the optional [collaboration workflow](workflows/agent-collaboration.md) or [run the handoff trial](tests/agent-handoff/README.md).

## Why RES exists

RES aims to prevent **AI slop and cowboy coding**: software rushed out without clear intent, meaningful checks or responsibility for the result.

It helps people build with confidence and creativity while keeping work understandable, tested, focused and secure. Human and AI contributions both need clear instructions, sound judgment and evidence that the result works.

RES should improve through real experience. Share unclear wording, missing guidance, unnecessary complexity or a practice that helped your project. You do not need to write code to contribute an idea.

## Starting fresh or already building?

**Both are welcome.** Setup looks at what exists first.

For a new idea, RES helps define a practical path to launch. For an existing project, it preserves your version, release history and useful working practices, then identifies what is missing.

You do not need to start over or fill out every template. Small projects can keep their instructions in a few short sections.

## Choose the parts that fit

Setup first asks: **use full RES as provided (recommended), or choose only the parts you want?** Full RES includes all standard topics; each task still reads only what it needs.

One small **RES.md** file lists your chosen parts and points to existing project rules. The setup directs your AI to start there and read only enabled parts relevant to its task. Add your own practices as the project grows.

Use RES [inside a project or as a separate reference](docs/customization.md). It is also [removable](docs/removing-res.md): the uninstall prompt offers a risk assessment, skipping that assessment, or cancellation. Setup records its additions so removal can preserve project work.

Choosing a few modules does not mean the project follows the full standard. [See the organized library and how RES maintains itself](docs/maintaining.md).

## Stay current, on your terms

The next setup question offers **Weekly checks by default**, **Off**, or daily/monthly.

Your choice is confirmed before a schedule is created. Off means no automatic checks; you can still request a one-off check.

**Update → check your changes → compare, ignore or accept → verify → updated RES.**

Updates target RES-owned parts and **merge by default**, preserving your customizations. Compare the proposal, accept the merge, ignore a change, or explicitly overwrite the named area. Unchanged accepted or ignored decisions are remembered; only affected areas need review again. [How updates work](workflows/res-updates.md).

**Your project's history stays yours.** Updates, uninstalling and fresh reinstalls preserve progress records, decisions, completed audits and test evidence—even when RES created their templates. Only identified RES details may change in shared files; new templates do not replace existing records. [What stays protected](workflows/res-updates.md#protect-project-records).

## Go deeper when you need to

- **[Read the full guide](docs/guide.md)** — how the pieces fit together, versions, launch rules and efficient AI use.
- **[Set up a project](docs/adoption.md)** — practical instructions for developers and project owners.
- **[Explore the principles](foundation/principles.md)** — the reasoning behind RES.
- **[Browse the standards](standards/README.md)** — the detailed requirements.
- **[RES entry point](RES.md)** — a short route to the right setup instructions.

You do not need to read the whole repository to begin.

## Status and licensing

**Draft 0.5.1 · CodeByRonin**

RES is being developed and reviewed. Each project chooses a specific saved version; updates are deliberate.

RES's standards, documentation, templates and supporting code use the [MIT License](LICENSE). You can use, adapt and share them, including commercially. Keep the copyright and license notice with copies or substantial portions. The license includes warranty and liability disclaimers.

Your project's own license remains a separate choice. Ideas and contributions are welcome; see [Contributing](CONTRIBUTING.md).

[What's changed](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)
