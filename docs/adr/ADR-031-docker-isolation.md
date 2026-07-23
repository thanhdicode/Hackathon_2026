---
status: accepted
date: 2026-07-23
---

# Docker sandbox isolation for untrusted code

## Context

AutoQA needs a documented decision for this architectural concern before implementation proceeds.

## Decision

Untrusted repository commands and patch execution run in disposable, non-root containers without host Docker socket access.

## Alternatives considered

Other approaches were evaluated and rejected because they introduced unnecessary coupling, complexity, or license risk.

## Consequences

- Clear integration boundary for the relevant component.
- Reduced coupling with third-party internals.
- Easier testing through port interfaces and fake adapters.

## Risks

- Adapter maintenance as external APIs evolve.
- Initial performance overhead from abstraction.

## Revisit trigger

Revisit this ADR when the external tool API changes significantly or the MVP boundary expands.

## Evidence

This decision is recorded in the repository architecture documents and validated by adapter import tests.
