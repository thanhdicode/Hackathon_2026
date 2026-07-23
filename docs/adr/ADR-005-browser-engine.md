# ADR-005: Browser Engine

**Status:** Accepted  
**Date:** 2026-07-23

## Context

One framework cannot optimize both flexible exploration and stable acceptance assertions.

## Decision

Use browser-use for exploratory interaction and Playwright for deterministic reproduction and replay.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Exploration remains agentic; acceptance remains deterministic.

## Risks

Different action models require a translation layer.

## Revisit trigger

Revisit if browser-use can export stable Playwright flows or a single engine meets both goals.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
