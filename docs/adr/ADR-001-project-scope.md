# ADR-001: Project Scope

**Status:** Accepted  
**Date:** 2026-07-23

## Context

A broad multi-stack autonomous QA platform would dilute the 14-day vertical slice.

## Decision

Limit MVP to a single authorized web stack, one demo repository, one seeded functional defect, and human-controlled merge/deploy.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Support more stacks only after the core loop reaches the benchmark thresholds.

## Risks

Scope may underrepresent the long-term product.

## Revisit trigger

Revisit after the end-to-end closed-loop rate reaches 60% on at least 30 seeded cases.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
