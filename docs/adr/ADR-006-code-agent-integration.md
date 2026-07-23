# ADR-006: Code Agent Integration

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Embedding the full OpenHands product would import unnecessary UI and enterprise surfaces.

## Decision

Integrate OpenHands through a thin SDK/service adapter and constrain it to approved patch scope in a disposable workspace.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Preserves replaceability and reduces coupling.

## Risks

Adapter may expose less capability than the full product.

## Revisit trigger

Revisit when implementation proves a missing SDK capability is essential.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
