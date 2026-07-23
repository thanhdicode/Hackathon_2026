# ADR-010: Reproduce Before Patch

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Coding agents can “fix” correct code or optimize away visible symptoms without solving the behavior.

## Decision

Freeze a deterministic failing reproduction and evidence set before any patch agent receives edit permission.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Prevents agent slop and creates a measurable baseline.

## Risks

Some intermittent defects are difficult to reproduce deterministically.

## Revisit trigger

Allow a human-approved probabilistic reproduction mode only after reliability policy is defined.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
