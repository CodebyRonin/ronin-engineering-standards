# Security engineering

Use this file when work affects access, inputs, credentials or exposure to attacks. Authentication checks who someone is; authorization checks what they may do.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## SEC-001 — MUST — Secrets

Never commit credentials or expose secrets in prompts, logs, generated files, URLs or code sent to browsers. Use suitable secret storage, limited permissions and credential rotation. Revoke exposed secrets and assess the impact.

**Evidence:** Secret scan and configuration review.

## SEC-002 — MUST — Authorization

Authenticate users where needed. For every protected action and object, check permissions on the server or another trusted boundary. Deny access by default. Test that one user or customer organization cannot access another's protected resources.

**Evidence:** Negative authorization tests and route/service review.

## SEC-003 — MUST — Untrusted input

Where input crosses a trust boundary, check its type, size and allowed values. Use parameterized database queries and output encoding suited to where the value is displayed or used. Prevent injection and unsafe file or path handling.

**Evidence:** Boundary tests and review.

## SEC-004 — MUST — Least privilege

Give users, services, automated checks and AI integrations only the permissions their task needs. Keep production credentials and environments isolated.

**Evidence:** IAM/role and workflow review.

## SEC-005 — MUST — Transport and identity

For sensitive network traffic, use encrypted connections that verify the remote identity and validate certificates. Use established password hashing, session management and cryptographic libraries instead of inventing cryptography.

**Evidence:** Configuration review and authentication checks.

## SEC-006 — MUST — Abuse controls

For exposed endpoints (interfaces reachable by callers), assess likely attacks and apply suitable request limits, defenses against forged browser requests (CSRF), replay protection, upload restrictions and abuse monitoring.

**Evidence:** Threat review and negative tests.

## SEC-007 — MUST — Vulnerability response

Assess significant security findings before release. Block exploitable critical or high risks unless a lawful, specifically authorized exception is valid, has an expiry, and includes alternative safeguards.

**Evidence:** Scan results, triage and exception evidence.

## SEC-008 — MUST — No weakening safeguards

Never bypass authorization, validation, security checks, required approvals or actual permission boundaries to make a feature or test appear to work.

**Evidence:** Review of security-sensitive changes and release evidence.

## SEC-009 — SHOULD — Independent review

Have someone other than the implementer review significant security changes. Use specialist security expertise when the risk calls for it.

**Evidence:** Review record and resolved findings.
