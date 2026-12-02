# Working on the RES repository

This file governs maintenance of RES itself, not a consuming application. For adoption, see [the project AGENTS template](templates/AGENTS.md).

Read [PRINCIPLES.md](PRINCIPLES.md), [GOVERNANCE.md](GOVERNANCE.md), and the relevant [standards](standards/README.md) before changes. Use stable rule IDs. Keep normative controls only in the standards modules. Do not silently weaken obligations, repurpose IDs, or duplicate rules across adapters. Distinguish changes to requirement meaning from editorial fixes. Update the standards index, changelog and version when appropriate; owner approval is required for normative revision and publication. Do not put credentials or proprietary project details here.

Use focused changes. Run `python scripts/validate.py` and `python -m unittest discover -s scripts -p 'test_*.py'`. Report actual results, changed rules, compatibility impact, unresolved issues, and decisions. Never claim application-level compliance from these structural checks. Treat the current draft as unapproved until the owner accepts it.

For multi-session maintenance, follow [the AI session workflow](workflows/ai-session.md). Use the existing task/PR handoff as the current-state record unless a separate checkpoint is needed; do not generate duplicate governance. Read relevant files, preserve useful evidence with its revision, and stop after the requested outcome and applicable gates. Inspect workflow effects before pushing or merging.
