# ADR-003: Primary Language And Runtime

**Status:** Accepted  
**Date:** 2026-07-23

## Context

browser-use and OpenHands are Python-centric, while the dashboard ecosystem is strongest in TypeScript.

## Decision

Use Python 3.12+ for the control plane and agent adapters; use Node.js 22+ only for the Next.js dashboard and Node-based MCP tools.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Minimizes cross-language agent integration while preserving a modern UI.

## Risks

Two runtimes increase tooling burden.

## Revisit trigger

Revisit if the browser or code-agent SDKs shift language support materially.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
