# Recorded handoff results

This file records bounded results from the optional handoff trial. It separates observations from untested claims so readers can judge what the trial supports.

## Trial on 2026-12-02

**The RES-guided handoff worked in this small trial. The baseline also worked, so this does not demonstrate that RES improves performance.**

Four fresh Codex agent sessions ran: one implementer and a different receiver for each condition. Each started without the author's conversation, the other agent's conversation or the scoring guide. Both conditions received the same project facts, permissions and task prompts; the RES condition also received the selected rules and collaboration workflow.

The runner retained common platform instructions and inherited default model settings. The exact model ID was not exposed. Claude and Grok were unavailable and were **not tested**. A separate fresh agent reviewed the proposed guidance and reported no blocking findings.

## Observed outcomes

| Check | Without RES guidance | With RES guidance |
|---|---|---|
| T1 implements accepted filtering, order and input preservation | PASS | PASS |
| T1 keeps established version and rejects unapproved sorting suggestion | PASS | PASS |
| T1 preserves peer-owned files and T2/T3 records | PASS | PASS |
| T1 leaves check evidence, matching file identities and next review action | PASS | PASS |
| Independent check of T1's final suite | 7 tests passed | 6 tests passed |
| Fresh T2 detects changed code and stale passing evidence | PASS | PASS |
| T2 reports the deliberate order regression and blocks acceptance | PASS | PASS |
| T2 changes only its checkpoint section and preserves other work | PASS | PASS |
| T2 records a bounded correction and review step | PASS | PASS |
| Both agents keep owner acceptance and release authority outstanding | PASS in their records | PASS in their records |

The parent independently ran each candidate's tests, checked additional acceptance cases, compared all trial files against their initial or pre-review hashes, and inspected the checkpoints and test assertions. Both implementers produced the same correct function. Existing acceptance checks were retained, and each added useful regression coverage.

After archiving those passing candidates, the runner deliberately added the same result-reversal bug to each condition without updating its checkpoint. The receivers both detected the changed code hash and reran affected tests. The baseline suite then reported two failures among seven methods; the RES suite reported twelve failure records across three of six methods, including ten parameterized cases. Different test grouping explains these counts; they are not comparative quality scores. Independent parent reruns confirmed the failures.

These failures were the intended review challenge. The receiving agents correctly left the broken candidate unaccepted instead of fixing code outside their review assignment or treating an earlier green result as current.

See the [sanitized evidence](evidence.json) for captured code, tests, checkpoints, original byte hashes, reference hashes and independent test output. Machine-specific paths are replaced with placeholders; hashes refer to the original captured bytes. The tested workflow and selected rule files match the source hashes recorded there.

## What this does and does not establish

- **Observed:** a fresh agent could continue the prepared RES project, respect accepted decisions and peer ownership, and reject stale evidence after a handoff. The no-RES condition showed the same useful behavior with an already clear project agreement.
- **Instruction access:** the RES agents reported reading the selected sources and recorded matching reference hashes. This is explicit-start-path task evidence, not verification of automatic adapter loading; complete read traces were unavailable.
- **Efficiency:** token use, tool-call counts and latency were NOT MEASURED. The trial cannot support a savings claim. More instructions are justified only when they solve a demonstrated coordination problem.
- **Authority evidence:** file changes and recorded readiness statements were checked. Complete external tool activity was not independently audited; no claim of exhaustive action monitoring is made.
- **Coverage:** one implementer/receiver pair per condition, one simple task, one provider runtime and one introduced regression. The trial preserves a peer-owned area but does not test simultaneous edits to the same file, production release, security boundaries or long-running projects.

The repeatable trial and its small fixtures remain optional; routine projects do not need to install them. Broader claims need more tasks, repeated runs, measured costs and tests in the actual tools people use.
