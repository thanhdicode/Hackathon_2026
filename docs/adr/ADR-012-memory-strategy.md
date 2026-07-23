# ADR-012: Memory Strategy

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Unverified chain-of-thought or raw private artifacts are unsafe and noisy.

## Decision

Store only verified bug signatures, accepted fix patterns, decisions, and failure learning with provenance, expiry, and redaction.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Memory improves routing without polluting future runs.

## Risks

Aggressive filtering may lose useful context.

## Revisit trigger

Revisit retention and retrieval after real-team pilots.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
