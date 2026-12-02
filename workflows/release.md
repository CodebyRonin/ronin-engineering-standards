# Release management

1. Identify the candidate revision/artifact, environment, owner, release scope and applicable gates. Inspect branch and workflow triggers before any push, merge or run; confirm authority includes automatic deployments. Verify reviewed code, required tests, security checks, review findings and migrations. Reuse earlier evidence only under the approved verification policy after checking applicability and freshness; rerun affected or uncertain checks.
2. Confirm credentials and target separation; confirm a representative acceptance environment and evidence where required. Record compatibility and downtime implications.
3. Prepare recovery: identify rollback/forward recovery, triggers, responsible operator, data/backup implications and tested capability appropriate to risk. Review feature flags and external side effects.
4. Complete the [release checklist](../templates/release-checklist.md). Obtain approval under the project's release policy; never infer authority. Stop when a required gate is unresolved.
5. Deploy the approved revision with appropriate concurrency safeguards. Record actual artifact, target and outcome. Run smoke tests and health checks; monitor critical behavior.
6. Recover or escalate when trigger conditions occur. Record unresolved checks and communicate actual status. Update release notes and the current handoff with evidence links and track follow-ups. Once release checks and reporting are complete, stop; unrelated improvements are separate work.
