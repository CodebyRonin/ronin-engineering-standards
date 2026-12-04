# New project

This workflow takes a new project from its initial idea toward a verified launch. Existing projects use the [baseline assessment](project-assessment.md) and fill gaps without restarting completed work.

**Assess the idea → agree a plan → set up → build a useful slice → verify → launch.**

For a person new to development, use [the beginner guide](../docs/getting-started.md) to explain this path one step at a time. [GitHub basics](../docs/github-basics.md) supplies an optional project-home walkthrough; reuse existing tools and history. These guides explain the workflow without adding mandatory tools or another planning record.

1. Follow the [project assessment workflow](project-assessment.md) before implementation. Agree the creator's intended outcome, users, feasibility, constraints, smallest useful launch, non-goals and success criteria; record material unknowns and the authorized next step.
2. Inspect existing version sources and release history. Use the project's chosen version policy; when LIFE is adopted, initialize to `0.0.1` only if no version is established. Preserve existing identity; keep the product version distinct from RES and independent schema/components.
3. Classify risk using [governance](../foundation/governance.md), identify data and trust boundaries, and document important failure modes. Evaluate realistic architectures and existing services; record consequential choices in a [design decision record](../templates/architecture-decision.md).
4. Follow the [adoption guide](../docs/adoption.md): complete the [project contract](../templates/PROJECT.md), pin the RES revision, select profiles and configure shared agent instructions. Map the current handoff and [verification plan](../templates/verification-plan.md); verify a fresh agent session can find and explain the relevant instructions.
5. Create or reuse one [launch plan](../templates/launch-plan.md): ordered milestones, dependencies, acceptance, required gates, blockers, owners and deferred scope. Reuse decisions and authority already given; do not treat the roadmap as blanket implementation or deployment authorization.
6. Initialize version control, ignore secrets, configure local setup and environment separation, and add the appropriate tests, dependency checks, review and CI gates.
7. Deliver a small useful path that works from start to finish before expanding scope. Verify acceptance with realistic inputs, preserve evidence and update the next focused step. Near launch, protect accepted behavior and prioritize necessary corrections.
8. Proceed through the [release workflow](release.md). When LIFE is adopted, keep final `1.0.0` reserved for completed initial launch, passed applicable required gates, resolved blockers, post-launch checks and owner acceptance.
