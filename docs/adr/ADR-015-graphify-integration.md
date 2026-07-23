# ADR-015: Graphify Integration

**Status:** Accepted  
**Date:** 2026-07-23

## Context

Repeated grep and full-repository reads are inefficient and miss cross-module relationships.

## Decision

Use Graphify as local repository knowledge graph through CLI and MCP; query scoped subgraphs rather than loading graph.json into routine context.

## Alternatives

- Broader or more generic architecture without the stated constraint.
- A narrower manual workflow with fewer autonomous steps.
- Delaying the decision until implementation, which would permit architecture drift.

## Consequences

Improves architecture navigation and blast-radius analysis.

## Risks

Graph can become stale or contain inferred edges.

## Revisit trigger

Rebuild after structural changes and surface edge confidence; revisit if benchmark shows low value.

## Evidence

- `docs/research/FOUNDATION_AUDIT.md`
- `docs/01-PRODUCT-REQUIREMENTS.md`
- `docs/02-SYSTEM-ARCHITECTURE.md`
- `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`
