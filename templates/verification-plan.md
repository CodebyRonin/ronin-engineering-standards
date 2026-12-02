# Project verification plan

Record which checks run for each kind of change and when an earlier result can be reused. Verification means checking actual behavior against requirements.

> Complete for the actual stack and risk. This can be a PROJECT.md section for a small project. Examples are prompts to fill in, not permissions to skip checks.

- Owner / approved policy / review date: [ ]
- Supported runtimes and representative environment: [ ]
- Required CI checks and result source: [exact names and links]
- Full release gate: [checks, review, acceptance, target validation, recovery, authority]
- Evidence location and retention: [ ]

## Select checks by impact

| Change | During development | Before merge or release | Evidence that may be reused |
|---|---|---|---|
| Documentation only | [diff, links, examples or generated output affected] | [required docs/CI checks; confirm no runtime effect] | [explicit policy and applicability] |
| Application behavior | [focused behavior and regression tests] | [required suites, analysis, integrations and review] | [unchanged checks under the policy below] |
| Permissions, sensitive data, payments or dependencies | [negative/security/integration cases] | [review, relevant scans, required gates] | [freshness and environment limits] |
| Database, infrastructure or deployment | [representative environment, migration/recovery tests] | [release gate, approvals, external effects, recovery readiness] | [build identity, source history and time-sensitive checks] |

Remove irrelevant examples with a reason and add real commands. Preserve required coverage when using path filters, caches or fewer test-environment combinations. A skipped CI job is not proof its check passed.

## When earlier check results still apply

Record the original check, exact revision or build, relevant dependency/configuration versions, environment, observation time, outcome and evidence link. Compare with the candidate and explain why the result applies. Record who approved this policy; an agent cannot invent permission to skip a required check.

Rerun affected checks when relevant code, dependencies, test logic, configuration, runtime or environment changes; evidence expires under policy; findings or failures invalidate it; or coverage is uncertain. A new commit alone neither proves validity nor requires repeating unrelated checks. Required final-candidate gates run unless approved policy explicitly accepts evidence shown to cover the same relevant inputs.

## Retry limits and finishing

- Investigate failures; rerun after a relevant fix or with a documented reason to believe a failure was temporary. Do not retry until a failure happens to disappear.
- Finish once acceptance criteria and applicable gates are satisfied. Extra work needs a concrete unresolved risk, changed input or authorized scope.
- Before release, verify triggers, candidate, target, recovery and authority. After release, run required smoke/health checks.
- Preserve FAIL and NOT VERIFIED results honestly. Use documented exceptions only where permitted.
