# Code review

Review the actual proposed revision and its context, not just its summary. A useful finding names the impacted behavior, evidence, relevant rule ID, severity and requested outcome.

- Inspect scope, acceptance criteria, implementation and existing conventions. Check for duplicate logic, unrelated edits and unintentional compatibility changes.
- Evaluate authentication/authorization, privacy, inputs, persistence, migrations, failure paths and external effects when applicable. Check dependency and permission changes.
- Review tests for meaningful assertions and relevant failure coverage. Verify actual CI and manual evidence correspond to the current revision. Inspect skipped, failed or waived checks.
- Check documentation, performance, UX and recovery in proportion to risk.
- Categorize findings: **blocker** (applicable MUST violation, unverified required gate, or unacceptable risk), **major** (material issue needing resolution or explicit disposition), **minor** (nonblocking improvement), **question** (uncertainty). Do not confuse preference with a mandatory control.
- Record findings and disposition. Resolve blockers, validate material revisions again, and obtain required human/independent approval. Do not claim approval from a review request or green CI alone.
