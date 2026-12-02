# Engineering principles

RES helps people build useful, trustworthy software. These principles explain the reasoning behind its rules. Process should help the project move forward without creating unnecessary work.

## How we work

1. **Start with the purpose.** Agree who the software helps, what it should do, its limits and how to tell whether it works before choosing a solution.
2. **Protect people and their data.** Build security, privacy and reliable data handling into the work. Do not trade essential safeguards for speed.
3. **Keep the solution simple.** Use the smallest understandable design that meets the need. Add tools, services or shared code when there is a real reason.
4. **Understand before changing.** Inspect what exists, find the cause of problems and reuse working capabilities. Preserve behavior unless changing it is part of the task.
5. **Give each responsibility a clear home.** Make it clear which code or record owns each business rule, permission and piece of stored data. Avoid competing copies.
6. **Show how you know it works.** Run checks that fit the risk, including realistic failures. Report uncertainty. Passing tests are useful evidence, not proof of complete correctness.
7. **Plan for failure and recovery.** Protect stored data and prepare a way to undo or recover from consequential changes.
8. **Make the experience understandable.** Design for usability, accessibility and honest choices. Use clear language and sensible defaults.
9. **Respect time and resources.** Consider speed, running costs, developer effort, automated checks, AI usage and future maintenance. Improve what evidence shows needs improvement.
10. **Automate with care.** Automate repeatable work when it is safe. Keep meaningful human oversight for consequential decisions. Uncertainty is not approval.
11. **Keep responsibility visible.** Make decisions, owners, changes, exceptions, evidence and unresolved risks easy to find.
12. **Deliver useful, checked steps.** Finish coherent pieces of work. Record what can wait; never describe incomplete or unsafe work as complete.
13. **Allow choice and a clear exit.** Let projects choose parts, add their own practices and remove RES cleanly. Keep one small starting file. Structure should support creativity.

## When instructions disagree

Respect applicable law, organizational obligations, tool or platform safety limits, and actual access permissions.

Within those boundaries, apply the mandatory RES rules the project has chosen. A valid owner-approved exception changes only the named rule and agreed scope. Also keep stricter project requirements, then use applicable recommendations and implementation preferences.

If mandatory requirements conflict, ask the responsible owner to resolve the conflict. Do not invent permission. An owner cannot authorize illegal conduct or bypass access restrictions.

The numbered rules in [standards](../standards/README.md) are the requirements used for review. These principles help explain them; they do not create a second rulebook.
