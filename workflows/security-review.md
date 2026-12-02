# Security review

1. Define scope, assets, actors, data classification, permissions, external interfaces and trust boundaries. Use a threat model for T3 boundary changes.
2. Inspect authorization and ownership, input validation, output encoding, secrets, cryptography, authentication/session behavior, network boundaries, dependency integrity, CI privilege and logs as relevant.
3. Verify abuse, negative permission, cross-tenant, replay, concurrency and failure scenarios where applicable. Use authorized test environments and approved test data; do not probe unauthorized systems.
4. Run relevant security/dependency scans; assess findings against actual deployment and exploitability. Review scanner limitations and coverage gaps.
5. Record findings with evidence and severity, fix blocking issues, retest, and obtain required review. Use the [exception record](../templates/exception.md) only for waivable risks with approved compensating controls. Escalate active exposure promptly.
