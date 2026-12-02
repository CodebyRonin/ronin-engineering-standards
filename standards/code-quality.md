# Code quality

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## CODE-001 � MUST � Scope discipline

Inspect related implementation and tests; preserve unrelated behavior and user changes; do not mix unrelated formatting, refactors or features into the change without approval.

**Evidence:** Focused diff and stated scope.

## CODE-002 � SHOULD � Readability

Use meaningful names, cohesive functions, predictable control flow and comments explaining non-obvious intent rather than restating code.

**Evidence:** Code review.

## CODE-003 � MUST � Conventions

Follow documented project formatting, linting and language conventions; resolve new violations or record a valid exception.

**Evidence:** Configured formatter/linter or review evidence.

## CODE-004 � SHOULD � Duplication

Reuse established behavior when it has the same responsibility; avoid both duplicated business logic and premature abstraction.

**Evidence:** Inspection of analogous components.

## CODE-005 � MUST � Configuration

Keep deployment-specific settings outside business logic and secrets outside source; validate required configuration at an appropriate startup or boundary.

**Evidence:** Config schema or startup check.

## CODE-006 � MUST � No concealed incompleteness

Do not present stubs, placeholders, disabled paths or fabricated results as functional behavior; track intentionally deferred work.

**Evidence:** Diff, acceptance tests and follow-up records.

## CODE-007 � SHOULD � Root cause

Reproduce defects where feasible, determine the cause and repair the responsible layer rather than adding brittle symptom-specific patches.

**Evidence:** Reproduction and regression test or documented alternative.
