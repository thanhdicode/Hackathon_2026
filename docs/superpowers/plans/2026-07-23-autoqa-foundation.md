# AutoQA Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build an AI-native, Qoder-ready engineering foundation for AutoQA Closed-Loop Product Tester without implementing product features.

**Architecture:** Use a Python modular monolith for the control plane and agent protocols, with isolated browser/patch/verifier worker entry points that can later run as separate containers. Use a Next.js dashboard as a thin presentation layer. Keep browser-use and OpenHands behind adapters; keep Product Intent Graph, fault localization, evidence mapping, patch gates, and adaptive routing as custom modules.

**Tech Stack:** Python 3.12+, FastAPI/Pydantic contracts, Node.js 22+/Next.js dashboard, Playwright, browser-use adapter, OpenHands adapter, Graphify, Qoder project Skills/Agents/Rules, Cloud Run target.

## Global Constraints

- Do not implement product features before the foundation acceptance gate passes.
- Reproduce every bug before patching it.
- Accept no patch without independent deterministic retest.
- Keep Skyvern out of the MVP unless an approved ADR changes the decision.
- Use project-level Qoder configuration and least-privilege custom agents.
- Record verified facts separately from assumptions.

---

### Task 1: Initialize the isolated repository and audit environment

**Files:**
- Create: `docs/research/FOUNDATION_AUDIT.md`
- Create: `docs/context/ASSUMPTIONS.md`
- Create: `docs/context/OPEN-QUESTIONS.md`

**Interfaces:**
- Consumes: uploaded master prompt and environment command output.
- Produces: verified tool matrix and constraints used by every later task.

- [ ] Capture OS, Git, Docker, Node, package manager, Python, uv, Qoder CLI, and Graphify states.
- [ ] Verify official Qoder Skills, Rules, Custom Agent, MCP, and Graphify paths and commands.
- [ ] Record unavailable tools as blocked rather than installed.
- [ ] Commit the audit.

### Task 2: Create product, architecture, data, security, testing, observability, deployment, roadmap, and demo source-of-truth documents

**Files:**
- Create: `docs/00-PROJECT-BRIEF.md` through `docs/12-HERO-DEMO-SPEC.md`
- Create: `docs/architecture/ADAPTIVE-COGNITIVE-RUNTIME.md`

**Interfaces:**
- Consumes: Task 1 audit.
- Produces: requirements and architecture contracts used by agents, ADRs, prompts, and validation.

- [ ] Define requirement IDs and testable acceptance criteria.
- [ ] Compare three architecture options and choose the modular-monolith-plus-workers approach.
- [ ] Define typed agent/evidence contracts and trust boundaries.
- [ ] Define 14/30/90-day milestones with acceptance and fallback criteria.
- [ ] Specify the exact hero demo and non-chatbot evidence.

### Task 3: Create ADRs and project memory

**Files:**
- Create: `docs/adr/README.md`
- Create: `docs/adr/ADR-001-*.md` through `ADR-020-*.md`
- Create: `docs/context/SOURCE-OF-TRUTH.md`
- Create: `docs/context/GLOSSARY.md`
- Create: `docs/context/DECISION-LOG.md`
- Create: `docs/context/PROJECT-MEMORY.md`
- Create: `docs/context/FAILURE-LEARNINGS.md`
- Create: `docs/context/DEPENDENCY-MAP.md`

**Interfaces:**
- Consumes: Task 2 architecture.
- Produces: stable decisions and compact AI memory.

- [ ] Write every ADR with status, context, decision, alternatives, consequences, risk, revisit trigger, and evidence.
- [ ] Link requirements, modules, tests, risks, and ADRs.
- [ ] Keep project memory concise enough for routine agent loading.

### Task 4: Configure Qoder Rules, Skills, Custom Agents, and project instructions

**Files:**
- Create: `AGENTS.md`
- Create: `CLAUDE.md`
- Create: `.qoder/rules/*.md`
- Create: `.qoder/skills/*/SKILL.md`
- Create: `.qoder/agents/*.md`

**Interfaces:**
- Consumes: Tasks 2–3.
- Produces: Qoder-discoverable constraints and least-privilege specialists.

- [ ] Keep active rules below Qoder's 100,000-character limit.
- [ ] Give every Skill valid YAML frontmatter and concrete pressure scenarios.
- [ ] Give each agent only necessary tools, Skills, and MCP servers.
- [ ] Separate discovery, judgment, localization, patching, and verification responsibilities.

### Task 5: Add MCP, Graphify, bootstrap, and operational runbooks

**Files:**
- Create: `.mcp.json`
- Create: `scripts/bootstrap/*`
- Create: `scripts/graph/*`
- Create: `scripts/verify-foundation/*`
- Create: `docs/runbooks/MCP-SETUP.md`
- Create: `docs/runbooks/SKILLS-VALIDATION.md`
- Create: `docs/runbooks/CLEAN-SETUP.md`
- Create: `docs/runbooks/ROLLBACK.md`

**Interfaces:**
- Consumes: official Qoder and Graphify command contracts.
- Produces: idempotent setup and verification entry points.

- [ ] Configure Playwright and Graphify MCP without embedding secrets.
- [ ] Build scripts that detect missing tools before installation.
- [ ] Treat unavailable Graphify as a blocking foundation status, not a fabricated graph.
- [ ] Provide Bash and PowerShell entry points.

### Task 6: Create Qoder execution prompts

**Files:**
- Create: `docs/prompts/00-QODER-FOUNDATION-BOOTSTRAP.md` through `09-QODER-RECOVERY-PROMPT.md`

**Interfaces:**
- Consumes: all source-of-truth documents.
- Produces: standalone execution prompts for foundation, vertical slice, localizer, patch/verify, security, demo, and expansion.

- [ ] Give every prompt role, inputs, constraints, workflow, output schema, verification, and stop conditions.
- [ ] Keep feature implementation out of the foundation prompt.

### Task 7: Add validation harness and manifests

**Files:**
- Create: `tests/foundation/validate_foundation.py`
- Create: `tests/foundation/skills-manifest.json`
- Create: `tests/foundation/agents-manifest.json`
- Create: `Makefile`

**Interfaces:**
- Consumes: generated repository.
- Produces: deterministic pass/fail report.

- [ ] Validate required files, JSON, Skill and Agent frontmatter, character budgets, forbidden placeholders, secrets, and Graphify status.
- [ ] Run validation and fix every controllable failure.
- [ ] Leave Graphify as an explicit external blocker if registry installation remains unavailable.

### Task 8: Produce completion report and distributable archive

**Files:**
- Create: `FILE_MANIFEST.md`
- Create: `FOUNDATION_COMPLETION_REPORT.md`
- Create: `/mnt/data/autoqa-foundation.zip`

**Interfaces:**
- Consumes: validation results.
- Produces: a transparent handoff package.

- [ ] Record commands, exit codes, generated artifacts, pass/fail, blockers, and exact next Qoder prompt.
- [ ] Verify the archive contains the repository and excludes secrets/cache.
