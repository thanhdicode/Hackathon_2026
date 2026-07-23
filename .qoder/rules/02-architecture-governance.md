# 02 Architecture Governance

**Recommended Qoder rule type:** Model Decision  
**Apply when:** Architecture, contracts, cross-module changes

- Use the modular-monolith control plane and isolated worker boundaries defined in ADR-002.
- External project types must not cross adapter boundaries into domain contracts.
- Architecture changes require an ADR update and affected contract tests.
- Do not create a new service unless isolation, scaling, or release ownership requires it.
