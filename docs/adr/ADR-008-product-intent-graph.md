# ADR-008: Product Intent Graph

**Status:** Accepted  
**Date:** 2026-07-23

## Context

A sitemap or free-text product summary cannot drive verification or explain failures.

## Decision

Represent personas, goals, journeys, states, invariants, evidence, and source/runtime links in a typed Product Intent Graph separate from the repository graph.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Creates product-specific world state and evidence lineage.

## Risks

Graph modeling adds early design effort.

## Revisit trigger

Revisit schema after ten real products reveal recurring missing entities.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
