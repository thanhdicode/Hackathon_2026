# ADR-014: Cloud Run Deployment

**Status:** Proposed  
**Date:** 2026-07-23

## Context

One service with broad privileges would weaken isolation and timeout control.

## Decision

Deploy the control plane as Cloud Run service and long-running isolated browser/patch/verifier work as separate services or Jobs based on measured duration.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Matches hackathon target and preserves least privilege.

## Risks

Cloud Run execution limits may not fit every repository.

## Revisit trigger

Accept after timing and sandbox tests on the target Google Cloud project.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
