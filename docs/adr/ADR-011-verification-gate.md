# ADR-011: Verification Gate

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Model self-review or build success alone cannot establish a true fix.

## Decision

Require clean rebuild, narrow tests, affected tests, same browser replay, regression checks, security checks, and independent verifier approval.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Produces auditable verified candidates.

## Risks

The gate increases latency and compute cost.

## Revisit trigger

Revisit ordering only with benchmark evidence; never remove independent replay.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
