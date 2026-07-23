# ADR-016: Stagehand Decision

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Stagehand overlaps browser-use and Playwright in the MVP.

## Decision

Do not include Stagehand in the initial vertical slice; add an adapter only if Playwright replay maintenance or caching becomes a measured bottleneck.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Reduces integration risk and runtime duplication.

## Risks

May miss convenient deterministic agent abstractions.

## Revisit trigger

Revisit after the first ten replay flows.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
