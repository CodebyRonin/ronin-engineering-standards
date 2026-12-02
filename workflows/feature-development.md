# Feature development

This workflow guides a feature from agreed requirements through implementation, checks and review. Use it when adding or changing project behavior.

**Agree the outcome → inspect → implement → verify → review → hand off or release.**

1. Resume from the current checkpoint using the [AI session workflow](ai-session.md) when applicable. Establish scope, requirements, acceptance criteria, authorization and exclusions; inspect the existing code, contracts, tests and related functionality.
2. Identify applicable standards and risk. For significant changes use the [implementation plan](../templates/implementation-plan.md); for small changes keep the plan brief. Identify affected roles, data, migration, integrations, UX and compatibility.
3. Implement the smallest coherent change. Reuse established mechanisms, protect existing behavior, and avoid unrelated edits. Add meaningful tests and update affected docs.
4. Run focused checks first; then broader required checks. Record the exact revision, commands, environments and actual results. Investigate failures rather than weakening checks. Reuse evidence only under the project policy, with a traceable applicability check; avoid repeating unchanged checks without a reason.
5. Prepare a [PR](../templates/.github/pull_request_template.md) or equivalent change record. Review against relevant rule IDs. Resolve blockers and reassess the final revision.
6. Obtain required representative acceptance and owner approval. Release only under authorized policy. Close with a concise [handoff](../templates/handoff.md), update the existing current-state record and track follow-ups. Stop once the authorized outcome and required checks are complete.
