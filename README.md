# AutoQA Closed-Loop Product Tester — Engineering Foundation

AutoQA is an autonomous product-engineering system that uses a real web application, captures evidence, reproduces failures, localizes symptoms to source code, proposes a minimal patch, rebuilds, and independently replays the journey before accepting the fix.

## Product loop

`Discover → Use → Judge → Reproduce → Diagnose → Localize → Patch → Build → Retest → Verify → Remember`

## Current state

This repository contains the **foundation only**: architecture, requirements, ADRs, AI-agent instructions, Qoder Rules/Skills/Custom Agents, MCP configuration, Graphify integration scripts, execution prompts, and deterministic foundation validation. Product features are intentionally not implemented until the foundation gate passes.

## Architecture decision

The MVP uses a **Python modular monolith control plane with isolated worker entry points**, plus a thin Next.js dashboard. Browser-use and OpenHands stay behind adapters. The Product Intent Graph, evidence/causal model, symptom-to-source localizer, reproduce guard, behavioral diff, patch gate, adaptive runtime, and bug/fix memory remain custom IP.

## First commands

```bash
make check-prerequisites
make validate-foundation-local
```

On a machine with Qoder CLI, Graphify, Docker, and network access:

```bash
make bootstrap
make graph
make validate-foundation
```

Read in this order:

1. `docs/context/SOURCE-OF-TRUTH.md`
2. `docs/00-PROJECT-BRIEF.md`
3. `docs/01-PRODUCT-REQUIREMENTS.md`
4. `docs/02-SYSTEM-ARCHITECTURE.md`
5. `docs/03-AGENTIC-ARCHITECTURE.md`
6. `docs/09-ROADMAP-14-30-90.md`
7. `AGENTS.md`

## Important boundary

This project does not auto-merge patches in the MVP. A patch can reach **verified candidate** status only after deterministic replay and independent verification; a human controls merge and deployment.
