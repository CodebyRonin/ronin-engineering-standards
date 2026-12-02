# Architecture and design

Use this file when planning or changing how a system is built. Architecture means how the parts fit together and where responsibilities belong.

Follow these rules when adopted and applicable. MUST means required; SHOULD means expected, with a recorded reason for a different approach. [Governance](../foundation/governance.md) explains scope and exceptions. **Evidence** suggests how to show a rule was met; equivalent evidence is allowed.

## ARCH-001 — MUST — Scope and acceptance

Before implementing a significant change, record what it should do, its limits, what is included, and observable conditions for accepting it.

**Evidence:** Issue or implementation plan with observable criteria.

## ARCH-002 — SHOULD — Simplest adequate design

Prefer existing supported components, clear boundaries and the least complex design meeting requirements; justify new services, frameworks or shared abstractions.

**Evidence:** Design rationale and alternatives for significant decisions.

## ARCH-003 — MUST — Source of truth

Identify which component or record is the authority for shared business rules, identity, permissions and stored data. Prevent separate implementations from giving conflicting answers.

**Evidence:** Architecture map, code paths and consistency tests.

## ARCH-004 — SHOULD — Boundaries and coupling

Separate the user interface, business rules and data storage where that helps. Give each module a clear responsibility and explicit interfaces. Keep dependencies between modules limited and understandable.

**Evidence:** Design or code review.

## ARCH-005 — MUST — Material decisions

For consequential design or integration decisions, record the choice, reason, alternatives, tradeoffs, effects on migration, and when to reconsider it.

**Evidence:** Architecture decision record (ADR) using the decision template.

## ARCH-006 — SHOULD — Design for change

Keep supported interfaces working by default. Avoid features or shared abstractions based only on speculation. Allow extensions where there is a realistic need.

**Evidence:** Diff and compatibility analysis.

## ARCH-007 — MUST — Trust and failure boundaries

Before releasing a T2 or T3 system, identify where data or actions cross a trust boundary, the outside services it depends on, and failures that could cause meaningful harm. A trust boundary separates components with different levels of trust or permission. For T3 changes affecting these boundaries, also assess possible attacks and defenses.

**Evidence:** System/data flow map and failure or threat analysis.
