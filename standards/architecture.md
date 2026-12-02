# Architecture and design

Apply these controls when their conditions are met. Evidence examples are guidance, not separate requirements.

## ARCH-001 � MUST � Scope and acceptance

Record the intended behavior, constraints, scope and acceptance criteria for material changes before implementation.

**Evidence:** Issue or implementation plan with observable criteria.

## ARCH-002 � SHOULD � Simplest adequate design

Prefer existing supported components, clear boundaries and the least complex design meeting requirements; justify new services, frameworks or shared abstractions.

**Evidence:** Design rationale and alternatives for significant decisions.

## ARCH-003 � MUST � Source of truth

Identify the authoritative owner of shared business rules, identity, permissions and persistent data; prevent inconsistent competing implementations.

**Evidence:** Architecture map, code paths and consistency tests.

## ARCH-004 � SHOULD � Boundaries and coupling

Separate UI, domain logic and persistence where useful; prefer explicit interfaces, cohesive modules and limited dependency direction.

**Evidence:** Design or code review.

## ARCH-005 � MUST � Material decisions

Record consequential architecture and integration decisions including rationale, alternatives, tradeoffs, migration impact and review conditions.

**Evidence:** ADR using the decision template.

## ARCH-006 � SHOULD � Design for change

Preserve public contracts by default; avoid speculative features and abstraction; support realistic extension points.

**Evidence:** Diff and compatibility analysis.

## ARCH-007 � MUST � Trust and failure boundaries

Identify trust boundaries, external dependencies and material failure modes for T2/T3 systems before release; threat-model T3 changes affecting those boundaries.

**Evidence:** System/data flow map and failure or threat analysis.
