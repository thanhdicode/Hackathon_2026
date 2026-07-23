# ADR-007: Sandbox Isolation

**Status:** Proposed  
**Date:** 2026-07-23

## Context

Host execution is unacceptable for arbitrary repositories.

## Decision

Run untrusted repository commands in disposable non-root containers with restricted filesystem, process, network, and secret access.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Strong security and reproducibility boundary.

## Risks

Docker is unavailable in the current sandbox and must be validated on the owner machine.

## Revisit trigger

Move to Accepted after container escape, egress, cleanup, and credential isolation tests pass.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
