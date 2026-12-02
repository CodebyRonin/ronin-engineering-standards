# Bug fix

This workflow guides you from a reported problem to a checked correction. Use it when actual behavior differs from the intended result.

**Reproduce → find the cause → fix → test → review → release when authorized.**

1. Record expected and observed behavior, affected revision/environment, impact and reproducible steps. Redact sensitive evidence. Escalate active incidents through the [incident workflow](incident-response.md).
2. Inspect the responsible layer and relevant tests. Reproduce with a failing regression test when feasible; otherwise capture reproducible evidence and explain the limitation.
3. Determine cause and affected scenarios. Distinguish confirmed cause from hypotheses. Implement a scoped correction, not a workaround that conceals the underlying failure.
4. Verify the original reproduction, neighboring behavior, relevant negative paths and applicable release gates. Add regression protection or a documented manual equivalent.
5. Review and release through the normal process (or approved emergency policy). Record cause, correction, results, remaining risk and any preventive work.
