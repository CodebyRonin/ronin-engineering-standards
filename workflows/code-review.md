# Code review

This workflow helps a reviewer check a proposed change and identify what must be fixed. Use the actual code and evidence to support each finding.

**Read the change → check risks and evidence → record findings → resolve blockers.**

Review the actual proposed revision and its context, not just its summary. A useful finding names the impacted behavior, evidence, relevant rule ID, severity and requested outcome.

- Inspect scope, acceptance criteria, implementation and existing conventions. Check for duplicate logic, unrelated edits and unintentional compatibility changes.
- Evaluate authentication/authorization, privacy, inputs, persistence, migrations, failure paths and external effects when applicable. Check dependency and permission changes.
- Review tests for meaningful assertions and relevant failure coverage. Verify actual CI and manual evidence correspond to the revision under review. Inspect skipped, failed or waived checks.
- Check documentation, performance, UX and recovery in proportion to risk.
- Categorize findings: **blocker** (applicable MUST violation, unverified required gate, or unacceptable risk), **major** (material issue needing resolution or an explicit recorded decision), **minor** (nonblocking improvement), **question** (uncertainty). Do not confuse preference with a mandatory control.
- Record findings and how each was resolved or assigned. Resolve blockers, validate material revisions again, and obtain required human/independent approval. Do not claim approval from a review request or green CI alone.
