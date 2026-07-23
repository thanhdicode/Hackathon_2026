# Repository composition plan

This document records how each external tool and repository is integrated into AutoQA.

| Tool/Repository | Integration method | Used modules | Rejected modules | Wrapper boundary | License | Risk |
|---|---|---|---|---|---|---|
| browser-use | pinned Python package behind `BrowserAgentPort` | Agent, session lifecycle, observations | internal tool registration | `services/browser-worker/src/autoqa_browser/` | MIT | internal API changes |
| OpenHands | SDK or service behind `CodeAgentPort` | agent runtime, sandbox, command execution | full UI, resolver | `services/patch-worker/src/autoqa_patch/` | MIT | sandbox cold start |
| UXAgent | reference only; methodology extracted | persona, journey, usability schema | runtime | `packages/product-model/src/autoqa_product_model/` | MIT | schema mismatch |
| Playwright | pinned package behind `ReplayPort` and `BrowserAgentPort` | deterministic browser, replay | N/A | `services/browser-worker/`, `services/verifier/` | Apache-2.0 | flaky selectors |
| Stagehand | optional adapter behind `ReplayPort` | act/extract/observe, caching | default runtime | `services/verifier/src/autoqa_verifier/` | MIT | optional complexity |
| Graphify | CLI/MCP for repository knowledge graph | graph extraction, scoped query | full graph loading | `.qoder/skills/graphify-navigation/` | unknown | blocked external |

## Removal strategy

Each external dependency can be removed by replacing its adapter implementation; product code depends only on AutoQA port interfaces.
