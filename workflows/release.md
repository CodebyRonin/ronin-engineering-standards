# Release management

This workflow explains how to prepare, authorize, deliver and verify a release. Use it to keep the candidate, required checks and recovery plan clear.

**Choose candidate → verify → prepare recovery → authorize → deploy → check the result.**

Use the project's adopted rules and release policy. A candidate is the exact revision or build proposed for delivery. A gate is a required check or approval.

## Before deployment

1. **Identify the release.** Record the candidate, product version, target environment, owner, scope and required gates. Verify where the version is recorded and how it maps to the build. Preserve published history.
2. **Check automatic effects.** Before a push, merge or workflow run, inspect its triggers and destination. Confirm authority covers any automatic deployment.
3. **Verify the candidate.** Check review results, tests, security findings and migrations. Reuse earlier evidence only when approved policy allows it and it still applies. Rerun affected or uncertain checks.
4. **Check the environment.** Verify the target, separate credentials and configuration, and required acceptance evidence from a representative environment. Record compatibility and downtime effects.
5. **Prepare recovery.** Identify rollback or forward repair, when to use it, the operator, data and backup effects, and tested recovery capability appropriate to risk. Review feature flags and external effects.
6. **Authorize rollout.** Complete pre-deployment items in the [release checklist](../templates/release-checklist.md). Obtain the approval required by project policy. Stop if a required pre-deployment gate is unresolved.

For an initial launch under the LIFE module or equivalent project policy, use the [launch plan](../templates/launch-plan.md). Keep a 0.x or clearly marked prerelease identity while launch is pending. Checks that can run only after launch remain pending until rollout; they do not permit final 1.0.0 publication.

## Deploy and verify

7. Deploy the approved revision. Prevent conflicting deployments or migrations. Record the actual build, target and result.
8. Run basic working checks (smoke tests) and health checks. Monitor critical behavior. Recover or escalate when the defined recovery conditions occur.

## Complete an initial stable launch

For an initial launch under LIFE or equivalent project policy:

9. Evaluate the actual rollout and post-launch evidence against every applicable required launch gate.
10. Resolve launch blockers and record the owner's acceptance before publishing or tagging final `1.0.0`. Incomplete or failed launch means HOLD.
11. Trace the final release to the verified candidate. Check affected version or packaging changes before publication. Never change an existing release tag to point at different contents.

## Finish

12. Report actual status and unresolved checks. Update release notes and the current handoff with evidence links and follow-ups. Finish when release checks and reporting are complete; keep unrelated improvements as separate work.
