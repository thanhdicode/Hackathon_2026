# ADR-013: Observability Stack

**Status:** Proposed  
**Date:** 2026-07-23

## Context

Locking to a vendor before event schemas stabilize creates migration cost.

## Decision

Use OpenTelemetry-compatible traces plus PostgreSQL metadata and object artifacts; defer vendor selection.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Portable event contracts and measurable cost/latency.

## Risks

Initial dashboard must be built with generic data.

## Revisit trigger

Select a vendor after the first 20 full runs expose operational needs.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
