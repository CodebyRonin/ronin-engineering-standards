# Feature development

1. Establish scope, requirements, acceptance criteria, authorization and exclusions; inspect the existing code, contracts, tests and related functionality.
2. Identify applicable standards and risk. For material changes use the [implementation plan](../templates/implementation-plan.md); for small changes keep the plan brief. Identify affected roles, data, migration, integrations, UX and compatibility.
3. Implement the smallest coherent change. Reuse established mechanisms, protect existing behavior, and avoid unrelated edits. Add meaningful tests and update affected docs.
4. Run focused checks first; then broader required checks. Record the exact revision, commands, environments and actual results. Investigate failures rather than weakening checks.
5. Prepare a [PR](../templates/.github/pull_request_template.md) or equivalent change record. Review against relevant rule IDs. Resolve blockers and reassess the final revision.
6. Obtain required representative acceptance and owner approval. Release only under authorized policy. Close with a concise [handoff](../templates/handoff.md) and tracked follow-ups.
