# ADR-019: Human Approval Boundaries

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Full autonomy at these boundaries creates unacceptable organizational and security risk.

## Decision

Require explicit human approval for privileged credentials, scope expansion, destructive commands, PR publication, merge, deployment, and extended retention.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Clear responsibility and safer demo/product posture.

## Risks

Reduces automation speed.

## Revisit trigger

Revisit only after audited enterprise controls and role-based policy exist.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
