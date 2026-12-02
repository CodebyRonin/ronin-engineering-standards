# Security engineering

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## SEC-001 � MUST � Secrets

Never commit credentials or expose secrets in prompts, logs, artifacts, URLs or client bundles. Use appropriate secret storage, scoped credentials and rotation; revoke exposed secrets and assess impact.

**Evidence:** Secret scan and configuration review.

## SEC-002 � MUST � Authorization

Enforce authentication where needed and server-side or trusted-boundary authorization for every protected operation and object; deny by default and test cross-user or cross-tenant access.

**Evidence:** Negative authorization tests and route/service review.

## SEC-003 � MUST � Untrusted input

Validate input types, sizes and allowed values at trust boundaries; use parameterized queries and context-appropriate output encoding; prevent injection and unsafe file/path handling.

**Evidence:** Boundary tests and review.

## SEC-004 � MUST � Least privilege

Grant users, services, CI and AI integrations only permissions required for their task; isolate production credentials and environments.

**Evidence:** IAM/role and workflow review.

## SEC-005 � MUST � Transport and identity

Use authenticated encrypted transport for sensitive remote traffic; validate certificates; use established password hashing, session management and cryptographic libraries instead of custom cryptography.

**Evidence:** Configuration review and authentication checks.

## SEC-006 � MUST � Abuse controls

For exposed endpoints, assess and apply appropriate request limits, CSRF defenses, replay protections, upload restrictions and abuse monitoring based on threat model.

**Evidence:** Threat review and negative tests.

## SEC-007 � MUST � Vulnerability response

Assess material security findings before release; block exploitable critical/high risks unless a lawful, specifically authorized time-bounded exception with compensating controls is valid.

**Evidence:** Scan results, triage and exception evidence.

## SEC-008 � MUST � No weakening safeguards

Never bypass authorization, validation, security checks, required approvals or actual permission boundaries to make a feature or test appear to work.

**Evidence:** Review of security-sensitive changes and release evidence.

## SEC-009 � SHOULD � Independent review

Have a reviewer not responsible for the implementation assess material security changes; use dedicated security expertise when risk warrants.

**Evidence:** Review record and resolved findings.
