# ADR-017: Skyvern Exclusion

**Status:** Accepted  
**Date:** 2026-07-23

## Context

It duplicates browser automation capabilities and introduces AGPL obligations.

## Decision

Exclude Skyvern from MVP.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Simpler architecture and license posture.

## Risks

Potential validation/oracle capabilities are deferred.

## Revisit trigger

Revisit only with legal review and a specific gap not met by existing engines.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
