# APIs and integrations

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## API-001 � MUST � Contracts

Define input/output contracts, errors, identity and authorization requirements for exposed interfaces; validate at the boundary.

**Evidence:** API or integration contract and tests.

## API-002 � MUST � External failure

Set bounded timeouts and appropriate retries with backoff for remote dependencies; retry only safe operations or use idempotency; handle partial or unavailable responses explicitly.

**Evidence:** Failure-path and retry tests.

## API-003 � MUST � Callbacks

Authenticate incoming webhooks/callbacks when supported; protect against replay and duplicate delivery; verify signatures using the raw required payload; reconcile consequential external state.

**Evidence:** Signature, replay and duplicate tests.

## API-004 � SHOULD � Compatibility

Preserve supported consumers through additive evolution or an explicit version/deprecation and migration plan.

**Evidence:** Contract comparison and migration notes.

## API-005 � SHOULD � Bounded interfaces

Use limits, pagination and consistent error semantics where applicable; avoid leaking internal implementation or sensitive detail.

**Evidence:** API review and boundary tests.

## API-006 � MUST � External effects

Use sandbox/test modes where possible for development; do not perform real charges, sends or destructive external effects without authorization and clear environment identification.

**Evidence:** Test configuration and authorization record.
