# Dependency Map

| Requirement | Component | Package/boundary | Primary tests | Risk/ADR |
|---|---|---|---|---|
| FR-002 | Product modeler | `src/autoqa/domain/product_intent` | contract + graph tests | ADR-008 |
| FR-003 | Browser explorer | browser-use adapter | browser integration | ADR-005 |
| FR-004 | Evidence collector | evidence contracts/store | golden/redaction | SEC-001, OBS-001 |
| FR-006 | Reproduction guard | Playwright adapter + domain gate | failing-before-patch | ADR-010 |
| FR-007 | Fault localizer | Graphify/AST/source-map adapters | top-1/top-3 benchmark | ADR-009 |
| FR-008 | Patch worker | OpenHands adapter | sandbox + scope tests | ADR-006, ADR-007 |
| FR-009 | Verifier | clean worker + Playwright | end-to-end replay | ADR-011 |
| FR-012 | Memory curator | memory store | provenance/redaction | ADR-012 |
| NFR-004 | Cost controller | adaptive runtime | routing/cost benchmark | ADR-018 |
| SEC-002 | Secret boundary | runtime secret adapter | leak/redaction tests | ADR-020 |
