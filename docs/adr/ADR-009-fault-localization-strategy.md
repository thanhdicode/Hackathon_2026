# ADR-009: Fault Localization Strategy

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Pure LLM search is ungrounded; any single static signal is incomplete.

## Decision

Rank candidates using DOM/component instrumentation, source maps, network-to-route mapping, runtime traces, Graphify paths, AST search, and recent diff/blame signals.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Multi-signal causal ranking is the core technical moat.

## Risks

Instrumentation may be unavailable in third-party builds.

## Revisit trigger

Revisit weighting after 30 seeded cases and publish top-1/top-3 calibration.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
