# Ronin Engineering Standard (RES)

**A shared playbook for turning software ideas into well-run projects.**

RES helps you, your developers and your AI tools agree on **what to build, how to check it, and when it is ready to launch**. Use it whether you are learning, building on your own, or working with a team.

[Get started](#get-started) · [How it helps](#how-res-helps) · [Read the full guide](docs/guide.md)

## Get started

**Open your project in an AI coding tool and paste this prompt.** The AI will read RES and help fit it to your project.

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

Your AI needs access to this repository and permission to edit your project. If it cannot open GitHub, you can provide a verified local copy. Prefer to set things up yourself? Follow the [setup guide](ADOPTION.md).

## How RES helps

| You want to… | RES helps you… |
|---|---|
| Turn an idea into a plan | Clarify the goal, choose a useful first release and spot risks early |
| Build with fewer surprises | Keep code understandable, protect data and check that changes work |
| Work well with AI | Save useful progress and give each task only the context it needs |
| Know when to launch | Define required checks, resolve blockers and confirm the result |
| Keep everyone aligned | Record decisions, responsibilities and who can approve changes |

That last part is **governance**: a clear agreement about how the project is run and who decides.

RES provides guidance and starting documents. Your project still needs real tests and working release controls; copying documents alone does not make it safe or complete.

## Starting fresh or already building?

**Both are welcome.** Setup looks at what exists first.

For a new idea, RES helps define a practical path to launch. For an existing project, it preserves your version, release history and useful working practices, then identifies what is missing.

You do not need to start over or fill out every template. Small projects can keep their instructions in a few short sections.

## Stay current, on your terms

The first setup question offers **Weekly checks by default**, **Off**, or daily/monthly.

Your choice is confirmed before a schedule is created. Off means no automatic checks; you can still request a one-off check. When RES changes, the AI explains relevant updates for review before changing your project's adopted rules.

## Go deeper when you need to

- **[Read the full guide](docs/guide.md)** — how the pieces fit together, versions, launch rules and efficient AI use.
- **[Set up a project](ADOPTION.md)** — practical instructions for developers and project owners.
- **[Explore the principles](PRINCIPLES.md)** — the reasoning behind RES.
- **[Browse the standards](standards/README.md)** — the detailed requirements.
- **[AI entry point](START_HERE.md)** — a short route to the right setup instructions.

You do not need to read the whole repository to begin.

## Status and licensing

**Draft 0.2.4 · CodeByRonin**

RES is being developed and reviewed. Each project chooses a specific saved version; updates are deliberate.

No license has been selected. External reuse needs appropriate permission from CodeByRonin; public visibility alone does not grant general reuse rights. See [GitHub's licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository).

[What's changed](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)
