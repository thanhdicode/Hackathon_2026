# ADR-004: Orchestration Model

**Status:** Accepted  
**Date:** 2026-07-23

## Context

A generic multi-agent graph framework could hide domain states and complicate debugging.

## Decision

Use an explicit durable state machine in the modular monolith; expose worker tasks through typed idempotent commands. Do not adopt a heavy orchestration framework until the vertical slice proves a need.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Domain states and gates remain visible and portable.

## Risks

Custom orchestration requires disciplined implementation.

## Revisit trigger

Revisit after three independent worker types require durable distributed scheduling.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
