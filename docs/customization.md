# Choose, extend and reuse RES

This guide explains how to choose, adapt and extend RES for your project. Use it when changing which standards apply or adding your own practices.

Use one small **RES.md** as the integration's entry point. It lists enabled parts and points to existing project rules. The AI reads that file, then only relevant enabled sources.

## Installed or reference-only

**Installed in a project:** use [the RES.md template](../templates/RES.md), add a small pointer from the project's normal AI instructions, and keep unchanged copies of adopted modules and needed references at one recorded commit. Full scope includes all standard modules; choosing parts includes only those modules. Add workflows, profiles and templates only when needed. Read only task-relevant files in either case.

**Reference-only:** keep RES wherever it is useful or read a selected source remotely. Record the task's selected sources and revision; no copied files, scheduler or persistent project changes are required. If continuity is useful, save one small entry file in the chosen workspace.

An already governed project may use one equivalent section instead of a new RES.md. Name its location in the AI entry point. Never keep competing selection lists.

## Select useful parts

Use the [catalog](../standards/README.md) to see module names without loading their contents. First offer full RES (recommended) or choosing parts. If choosing parts, recommend a suitable set and explain important gaps. Record the owner's confirmed choice; reference-only use is also available. Existing commitments remain until deliberately changed.

A selected rule keeps its meaning. Omitted rules are outside RES scope, not automatically passed or N/A. Check necessary dependencies and independent project obligations; report gaps instead of silently enabling other modules. See [governance](../foundation/governance.md#choose-the-adoption-scope).

Keep exact source paths and the revision they came from for selected copies. Leave project additions outside upstream files. Existing full snapshots can stay without enabling everything; trimming them is a deliberate owned-file change.

## Adapt the standards at any time

Your project's needs can change. You can add, remove or adapt standards at any stage, using the project's existing decision authority.

**Choose → explain → confirm → update → verify.**

1. **Choose** the rule or part to change and the project need it should serve.
2. **Explain** the change briefly: when it applies, what to do, why it helps and how to check the result. Note important effects on other rules or safeguards.
3. **Confirm** it under the project's existing authority. Reuse approval already given for that exact change; an AI cannot approve its own exception or silently change the agreed scope.
4. **Update** the existing project-owned rule and RES.md references together. Give new or changed local rules their own IDs, as described below. Keep one current instruction instead of competing copies.
5. **Verify** affected instructions, links and checks. Record the actual result and any remaining gaps in the existing change record.

Keep the record as short as the change allows. Use plain language and explain necessary technical terms. Preserve independent obligations and report custom rules as project policy; do not describe a changed rule as unchanged RES compliance.

## Extend without duplicating

Add project profiles, tool entry files or controls when useful. Put them in existing project-owned sources and list their paths in RES.md. Give new or changed controls distinct IDs, such as TEAM-001, and link their RES origin where useful.

Do not silently change an adopted rule's meaning under its original ID. Use the applicable exception process or declare the custom policy and its differences. Preserve independent obligations and disclose conflicts.

Tool entry files point to the same entry file; they do not copy the whole standard. No particular stack, file naming scheme for the rest of the project, service, or full set of templates is required.

## Keep customizations through updates

Core updates compare the original RES source, your current version and the proposed update. **Merge is the default.** New changes affecting your customizations get one focused choice: compare, accept the merge, ignore the change, or explicitly overwrite that area.

Accepted and ignored decisions are remembered until relevant content, dependencies or authority change. Your filled templates and project-owned rules are preserved. Keep the clean source and local additions distinguishable; modified rules remain identified as project policy.

See [the update workflow](../workflows/res-updates.md) for exact choices and partial-update records. An updater must check current local edits before writing; it cannot rely only on the last saved decision.

## Verify the routing

Read normal project authority, then the integration entry file. REMOVING/REMOVED stops RES-specific loading. Otherwise select relevant enabled rows and read their exact sources or rule sections. Do not traverse disabled modules from cross-links. Propose missing coverage before changing scope.

Ask the actual AI tool to identify enabled parts and sources used for a sample task. Inspect available context/tool diagnostics; a written answer alone does not prove it avoided extra loading. This is an instruction and file-layout convention, not a technical restriction on file access.

## Record the exit path

As setup changes files, instruction sections or external jobs, record their exact location, ownership and baseline in RES.md's additions table. Keep detailed evidence in the existing diff. Do not store secrets.

Users can disable selected parts or [remove RES](removing-res.md). The removal prompt offers an optional assessment of what the AI needs to keep working.

## Licensing

The [MIT License](../LICENSE) allows reuse and adaptation, including commercial use. Keep its copyright and license notice with copies or substantial portions, including RES material retained after removal.
