# Security review

This workflow helps you review security risks and check the protections that address them. Use it for changes to sensitive data, permissions or boundaries between systems.

**Identify risks → inspect protections → test attacks and failures → fix → verify.**

1. Define what is being reviewed, what needs protection, who can interact with it, data sensitivity, permissions and outside interfaces. Identify trust boundaries: places where data or actions move between different levels of trust. For T3 boundary changes, document possible attacks and defenses.
2. Inspect authorization and ownership, input validation, output encoding, secrets, cryptography, authentication/session behavior, network boundaries, dependency integrity, CI privilege and logs as relevant.
3. Verify abuse, negative permission, cross-customer, replay, concurrency and failure scenarios where applicable. Use authorized test environments and approved test data; do not probe unauthorized systems.
4. Run relevant security/dependency scans; assess findings against actual deployment and exploitability. Review scanner limitations and coverage gaps.
5. Record findings with evidence and severity, fix blocking issues, retest, and obtain required review. Use the [exception record](../templates/exception.md) only for risks that may be waived and have approved alternative safeguards. Escalate active exposure promptly.
