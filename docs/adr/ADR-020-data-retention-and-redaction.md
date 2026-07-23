# ADR-020: Data Retention And Redaction

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Raw browser and repository artifacts may contain personal or secret data.

## Decision

Default private recordings to seven days, redacted metadata to ninety days, synthetic benchmark artifacts indefinitely, and credentials to zero persistence.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Minimizes exposure while preserving auditability.

## Risks

Short retention can limit later investigation.

## Revisit trigger

Allow workspace-specific shorter policies; longer retention requires owner approval and legal basis.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
