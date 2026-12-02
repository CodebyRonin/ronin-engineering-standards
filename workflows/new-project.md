# New project

1. Identify the owner, users, actual problem, non-goals, budget and acceptance criteria. Choose the smallest viable release.
2. Classify risk using [governance](../GOVERNANCE.md), identify data and trust boundaries, and document important failure modes.
3. Evaluate realistic architectures and existing services. Record consequential choices in an [ADR](../templates/architecture-decision.md).
4. Follow the [adoption guide](../ADOPTION.md): complete the [project contract](../templates/PROJECT.md), select standards/profiles, pin the RES revision and configure shared agent instructions. Map the current handoff and [verification plan](../templates/verification-plan.md); verify a fresh agent session can find and explain the relevant instructions.
5. Initialize version control, ignore secrets, configure local setup and environment separation, add the appropriate tests, dependency checks, review and CI gates.
6. Deliver a thin end-to-end path before expanding scope. Verify acceptance criteria with realistic inputs. Resolve applicable MUST failures before release.
7. Record remaining risks and ownership; proceed through the [release workflow](release.md) if applicable.
