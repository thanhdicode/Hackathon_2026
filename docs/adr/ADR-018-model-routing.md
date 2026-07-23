# ADR-018: Model Routing

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Calling the strongest model everywhere is expensive and obscures system value.

## Decision

Use deterministic code first, cheap/fast models for low-risk ambiguity, stronger models for root-cause reasoning, independent verification, hard budgets, and no model override of rule-based acceptance.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Internal AI amplifier improves cost and reliability.

## Risks

Routing policy requires benchmark calibration.

## Revisit trigger

Revisit thresholds monthly or after material provider/model changes.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
