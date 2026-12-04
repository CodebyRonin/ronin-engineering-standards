# From idea to first working version

This guide helps you turn an idea into a small, clear plan and start building it with RES. Work through one step at a time, on your own, with a developer or with an AI assistant. You can start planning before creating an account or installing anything.

**Agree the idea → save the plan → set up → build → check → take the next step.**

Already have a project? Reuse its plan, files, version and working practices. Start with the next unfinished goal; use [existing-project setup](adoption.md) to add missing RES guidance without restarting.

## 1. Make the idea clear

Describe the problem in everyday words. You do not need to choose programming languages yet. Start with these questions:

- Who will use it, and what problem will it solve for them?
- What is the smallest useful result they should be able to achieve?
- What limits matter: your time, budget, devices, data or experience?

Ask your helper to reflect the idea back, point out important unknowns and suggest a manageable first version. For uncertain ideas, a small sketch or experiment may be the best first task. The [assessment workflow](../workflows/project-assessment.md) supplies the deeper checks when needed.

**Done when:** you agree on the intended user, useful outcome and what needs investigating.

## 2. Agree the first version

Keep one short plan in the project's existing README or planning record. If none exists yet, draft it in your conversation and save it when the project folder is ready. Include:

| Question | Example: a personal reading list |
|---|---|
| Who and why? | Help me remember which books I want to read |
| What can the first version do? | Add a book, list saved books and mark one as read |
| What will wait? | Accounts, sharing and recommendations |
| How will we know it works? | A saved book is still there after reopening; marking it read works |
| What comes first? | Save and reopen one book |
| What needs a decision? | Which device to build for and where the list will be stored |

Confirm the first version before implementation. Keep later ideas in a short “later” list. This is a starting agreement you can change: record the reason and effect on the plan before expanding the work. Keep existing accepted decisions unless there is a reason to revisit them.

**Done when:** the first result, checks and next task are clear, and the owner agrees.

## 3. Give the project a home

Use [GitHub basics](github-basics.md) to create an account, save your plan in your own repository and connect it to your coding tool. GitHub is the walkthrough used here; RES also works with an existing repository host or local reference setup. Planning does not need to wait for an account.

Keep tools simple: a place for project files, one editor or coding assistant, and the software needed to run this particular project. Ask your helper to recommend the smallest setup for the agreed plan, explain any costs and help you verify it works. A chat-only assistant can help plan, but file editing and running checks require suitable tool access or a developer.

**Done when:** you can find the plan, open the right project and identify the next setup or build action. Record missing access honestly.

## 4. Add the RES guidance you want

Planning above uses RES as a reference. When you start adopting it, the first setup questions remain:

1. **Use full RES, or choose parts?** Full RES is recommended; it makes all standard topics available while each task reads only what it needs.
2. **Check for updates weekly, turn checks Off, or choose daily/monthly?** Weekly is recommended. Nothing is scheduled until you confirm the choice and a working mechanism.

Keep answers already given. You can also keep using RES as a reference without installing it. Follow [setup details](adoption.md) to record the exact source version and connect one short project RES.md to the existing plan, instructions and checkpoint. **A checkpoint** is a short note saying what is done, what was checked and what comes next.

The adopted [standards](../standards/README.md) guide design, testing, security and release decisions as those topics arise. Copy only needed references and missing starter documents; do not turn the whole library into a required reading assignment. Project records remain protected through updates and removal.

**Done when:** the choices and source are recorded, your helper can find the relevant instructions, and gaps are visible. This does not certify the software or authorize a launch.

## 5. Build one useful step

Use the agreed plan to choose one task. For example: “Save a book and show that it is still there after reopening.” Ask the developer or AI to implement it within the agreed scope, run the relevant checks and explain the result in plain language.

Try it yourself where practical. Record what worked, failed or remains untested in the existing checkpoint. Resolve blockers before marking the task accepted. Then save the work and choose the next task. Use [feature development](../workflows/feature-development.md) for the detailed procedure when needed.

**Done when:** the task's acceptance conditions are met, evidence is saved and the next step is known. Extra features can wait.

## 6. Launch deliberately

Saving code on GitHub does not establish that it is ready for users. Follow the project's [release checks](../workflows/release.md), resolve launch blockers, confirm permission to release and check the actual result afterward. Version labels follow the [project's lifecycle policy](../standards/project-lifecycle.md); existing projects keep their version history.

After launch, use the same small-step cycle for improvements. For more background on choices, collaboration, updates or removal, read [the full guide](guide.md).

## For the AI or developer guiding setup

Use plain words and ask only the next question that changes the plan. Reuse known answers. Inspect existing work before adding files; planning does not silently adopt RES rules or register jobs. Complete the chosen stage, explain actual results and offer one next action within existing authority. A plan is not blanket permission to build every feature, spend money, publish code or deploy.
