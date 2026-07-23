# ADR-002: Repository Structure

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Separate repositories would add coordination overhead before interfaces stabilize.

## Decision

Use a monorepo with a Python modular-monolith control plane, isolated worker entry points, a thin Next.js dashboard, contracts, docs, benchmarks, infrastructure, and project-level Qoder configuration.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Clear boundaries with low setup cost; later services can be extracted behind existing contracts.

## Risks

Monorepo can encourage accidental coupling.

## Revisit trigger

Revisit when a worker needs independent release cadence or security ownership.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
