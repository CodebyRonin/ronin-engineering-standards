# APIs and integrations

Use this file when software communicates with another component or service. An API is an agreed way for software to exchange requests and responses.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## API-001 — MUST — Contracts

For interfaces other software can call, define accepted inputs, expected outputs, errors, identity checks and permissions. Validate inputs where they enter the interface.

**Evidence:** API or integration contract and tests.

## API-002 — MUST — External failure

Set a time limit for calls to outside services. Limit retries and increase the delay between attempts where appropriate. Retry only operations that are safe to repeat, or prevent duplicate effects through idempotency. Handle incomplete responses and unavailable services explicitly.

**Evidence:** Failure-path and retry tests.

## API-003 — MUST — Callbacks

For incoming webhooks or callbacks (notifications from another service), verify the sender when supported. Protect against replayed or duplicate messages. When checking a signature, use the original, unmodified message body required by the signature scheme. Compare consequential external state with local records and resolve differences.

**Evidence:** Signature, replay and duplicate tests.

## API-004 — SHOULD — Compatibility

Keep supported consumers working when interfaces change. Prefer compatible additions; otherwise define version changes, retirement dates and a migration plan.

**Evidence:** Contract comparison and migration notes.

## API-005 — SHOULD — Bounded interfaces

Where applicable, limit request and response sizes, split large result sets into pages, and use consistent meanings for errors. Avoid exposing internal implementation or sensitive details.

**Evidence:** API review and boundary tests.

## API-006 — MUST — External effects

Use sandbox/test modes where possible for development; do not perform real charges, sends or destructive external effects without authorization and clear environment identification.

**Evidence:** Test configuration and authorization record.
