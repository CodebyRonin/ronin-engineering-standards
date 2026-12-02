# Constitution

The goal is working, trustworthy software that solves an actual problem. Process supports delivery; it is not the deliverable.

## Foundational principles

1. **Purpose before implementation.** Define the user need, expected behavior, constraints and measurable acceptance criteria before choosing a solution.
2. **Security, privacy and integrity by design.** Protect trust boundaries, credentials, permissions and user data throughout their lifecycle. Do not trade critical safeguards for speed.
3. **Simplicity with intent.** Prefer the smallest understandable solution that meets requirements. Avoid speculative frameworks, dependencies, services and abstractions.
4. **Understand before changing.** Inspect the actual system; find root causes; reuse existing capabilities; preserve working behavior unless the change is intentional.
5. **Clear ownership and boundaries.** Give data and business rules authoritative homes. Separate concerns without fragmenting the system unnecessarily.
6. **Evidence over confidence.** A claim of success requires proportionate verification. Test realistic failure paths and disclose uncertainty. Passing tests do not establish complete correctness.
7. **Reliability and reversibility.** Anticipate faults, protect persistent data, design for recovery, and make high-risk changes reversible or explicitly recoverable.
8. **Human-centered design.** Prioritize usability, accessibility, clarity, meaningful defaults and an authentic experience. Avoid deceptive or unnecessary interactions.
9. **Resource stewardship.** Consider performance, infrastructure cost, developer time, CI minutes, AI consumption and maintenance. Optimize on evidence, not fashion.
10. **Automate wisely.** Automate repeatable safe work; retain meaningful human oversight for consequential decisions. Uncertain results must not become silent approvals.
11. **Accountability and traceability.** Make decisions, ownership, exceptions, changes, evidence and unresolved risks discoverable.
12. **Progress over perfection.** Ship coherent, verified increments. Defer nonessential refinements explicitly; never disguise incomplete or unsafe work as complete.
13. **Adaptability and a clear exit.** Let projects choose useful parts, extend them deliberately and remove integration cleanly. Keep one small entry point and explicit boundaries. Structure should support creativity without unnecessary machinery.

## Decision hierarchy

Respect applicable law, organizational obligations, tool/platform safety constraints and actual permissions. Within those boundaries, resolve conflicts in this order: mandatory controls within the explicitly adopted RES scope; valid owner-approved exceptions to those controls; stricter project obligations and requirements; applicable recommended practices; implementation preferences. An exception modifies only the explicitly identified control and scope. If mandatory requirements conflict, do not improvise authority; seek resolution. A project owner cannot authorize illegal conduct or bypass access restrictions.

All normative, auditable requirements are maintained in [standards/](../standards/README.md). The constitution guides interpretation but does not introduce an alternate set of rule IDs.
