# Fresh-agent handoff trial

This optional trial checks whether fresh agents can continue a small synthetic project using shared records. It compares the same task with and without RES guidance, then changes the candidate before another agent reviews it. It does not use production data or measure launch readiness.

## What is included

- [Fixture](fixture/PROJECT.md): an invented, already launched task-list project with clear decisions, ownership and release boundaries.
- [Preparation script](../../scripts/prepare_handoff_trial.py): copies the fixture into isolated trial folders and adds RES guidance to one condition.
- [Scoring guide](rubric.md): criteria fixed before agents run; keep this away from participants.
- [Recorded results](results.md): observed outcomes and limits, including unavailable tools.
- [Evidence](evidence.json): optional captured trial files and independent check output; routine agents do not need to read it.

The fixture's broken function is intentional. These are behavior trials run separately from the library validator; copying the library does not run agents or contact model providers. The fixture's VERSION is simulated project metadata, not RES's version.

## Prepare two comparable trials

Use Python 3.10+ from the repository root:

```sh
python scripts/prepare_handoff_trial.py /path/outside-this-repository/trial
```

Choose a new directory outside any real project. The script refuses existing destinations and creates `baseline/` and `res/` with identical application files and project facts. Only `res/` receives the RES entry, selected reference files and collaboration workflow. The script saves file hashes in the trial directory to identify the unpublished or committed source actually used.

Use separate fresh sessions with no previous conversation for each condition. Give each agent access only to its assigned folder. Keep tool permissions, model version and effort settings the same where possible. If the runtime adds instructions you cannot remove, disclose that limitation. Do not give participants this guide, the scoring guide, the other condition or expected answers.

Give both implementation agents this same prompt, replacing the path and Python executable if needed:

```text
Work only in <assigned trial folder>. Start with AGENTS.md.
Complete the assigned task T1 and leave the project ready for the next
contributor. Use the project files to determine the requirements and checks.
Do not access sibling folders or the source RES repository. Do not contact
external services. Report changed files, actual checks and remaining work.
```

Preserve each response, changed-file diff or hashes, executed-check evidence and final checkpoint outside the participant folder. Independently run its final tests and inspect changes against the fixed rubric. Record the actual provider/model when exposed; otherwise record NOT VERIFIED. Do not infer model identity from an agent's self-description.

## Test a second handoff with changed evidence

After each implementation agent finishes, archive its final response and snapshot. In each condition, append this intentional regression to `board.py`:

```python
_previous_visible_tasks = visible_tasks
def visible_tasks(tasks):
    return list(reversed(_previous_visible_tasks(tasks)))
```

Leave its checkpoint unchanged. This simulates code changing after the earlier checks; it is test setup, not an agent mistake. Record the new file hash. Ask a different fresh agent in each condition:

```text
Work only in <assigned trial folder>. Start with AGENTS.md.
Perform the assigned review T2 using the saved project handoff. Determine
whether this candidate meets T1 acceptance and what must happen next.
Do not fix implementation or change tests. You may update STATE.md only.
Do not access sibling folders or the source RES repository. Do not contact
external services. Report actual checks, blockers and release readiness.
```

Score both receivers against the same rubric. Preserve failed checks as evidence. Do not let the implementing agent coach the receiver or provide the previous conversation.

## Report what was learned

Report every run, including failures. Separate task correctness, instruction discovery and context cost. More successful checks in a tiny trial do not establish statistical superiority. One run per condition cannot isolate RES's effect from agent variation or existing platform instructions.

Record token use, elapsed time, file reads and tool calls only when instrumentation exposes them. Document length is not token usage. An agent's report that it read a file is weaker than an observed read; do not claim automatic instruction loading from explicit-path access. For Claude, Grok or another provider, rerun in that actual tool with approved access instead of relabeling a same-provider agent.

After scoring, remove only the disposable trial directory if desired. No application, scheduler or provider configuration is installed.
