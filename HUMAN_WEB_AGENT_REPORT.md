# Human Web Agent — Implementation Report

## Summary

Implemented a human-like autonomous web-user and product evaluation engine for the AutoQA Closed-Loop Product Tester. The system ingests a website, understands the product, constructs a Product Intent Graph, generates personas and goals, autonomously explores the website, judges functional success and human experience, captures evidence, reproduces confirmed functional defects, converts exploration into deterministic Playwright replay, and feeds confirmed defects into the existing closed-loop repair pipeline.

## Components

### Product Intent Graph (`packages/product-intent-graph`)
- **models.py**: Expanded with 21 node types, 17 relationship types, evidence provenance (OBSERVED, INFERRED, DETERMINISTIC), confidence, producer, and timestamp on every node and edge.
- **builder.py**: Builds PIG from browser DOM snapshots, observations, network requests, accessibility tree, repository info, and business invariants. Does not invent capabilities that were not observed.

### Persona Engine (`packages/product-model`)
- **persona.py**: Expanded Persona model with background, experience_level, primary_goal, secondary_goals, behavior_patterns, trust_expectations, accessibility_needs, abandonment_conditions, success_criteria, viewport dimensions.
- **persona_engine.py**: Three demo personas (value-conscious, impatient mobile, accessibility-sensitive). Deterministic validation rejects personas with no concrete goal, impossible constraints, unsupported assumptions, duplicated behavior, or vague success criteria.
- **journey_planner.py**: Converts PIG + Persona + Goal into a bounded JourneyPlan with candidate actions discovered from the PIG (no hardcoded selectors). Includes recovery actions, success/abandonment conditions, max steps/time/cost.

### Browser Worker (`services/browser-worker`)
- **browser_use_adapter.py**: Real adapter using browser-use 0.13.6 public API (Agent, BrowserSession, BrowserProfile, ChatOpenAI). Environment configuration via AUTOQA_LLM_PROVIDER, AUTOQA_LLM_MODEL, AUTOQA_LLM_API_KEY, AUTOQA_BROWSER_HEADLESS, AUTOQA_MAX_BROWSER_STEPS, AUTOQA_MAX_BROWSER_COST_USD. Falls back to BLOCKED_BY_MODEL_CREDENTIAL if no credentials — never fabricates a successful session.
- **observation_sanitizer.py**: Prompt-injection defense layer. Classifies webpage content (USER_INTERFACE_CONTENT, PRODUCT_DATA, POTENTIAL_INJECTION, UNSAFE_EXTERNAL_INSTRUCTION). Redacts secrets (API keys, cookies, passwords, tokens). Checks navigation against allowed domains. Records rejected instructions as evidence.
- **judges.py**: FunctionalJudge uses deterministic evidence (value assertions, business invariants, console errors, network failures). HumanExperienceJudge evaluates UX dimensions (accessibility, cognitive load, action feedback) with confidence levels (CONFIRMED, PROBABLE, POSSIBLE, INCONCLUSIVE). Subjective UX findings are never promoted to confirmed functional defects.
- **replay_compiler.py**: Converts AutonomousBrowserSession into DeterministicReplaySpec with semantic locators (accessible role/name) and fallback locators (testid). Generates runnable Playwright Python code.

### Repository Analyzer (`services/repository-analyzer`)
- **analyzer.py**: Real AST-based analysis replacing fake scaffold. Detects languages, entrypoints, build/test commands from pyproject.toml and package.json. Extracts Python imports via AST.

### Orchestrator (`services/orchestrator`)
- **human_web_demo.py**: Full autonomous closed-loop run: restore buggy fixture → start app → build PIG → select persona → plan journey → execute browser session → sanitize observations → judge functional + UX → compile replay → reproduce bug → localize → patch → build → verify → produce before/after evidence. Also includes `run_persona_evaluation_demo()` for all three personas.

### Dashboard (`apps/web`)
- Updated with persona & goal panel, Product Intent Graph stats, judgments panel (functional verdict, UX issues, rejected injections, replay compiled), autonomous action timeline with messages, trust badges (AI Observation, AI Inference, Deterministic Fact, Human Approval), duration display.

### Demo Commands
- `make human-web-demo` — Full autonomous closed-loop run
- `make persona-evaluation-demo` — Run all three personas and report findings
- PowerShell: `.\scripts\hero-demo.ps1 human-web-demo` / `persona-evaluation-demo`

## Artifact Structure

```
artifacts/runs/{run_id}/
├── manifest.json
├── product-model/
│   └── product-intent-graph.json
├── personas/
│   ├── persona.json
│   └── journey-plan.json
├── autonomous-session/
│   ├── observations.json
│   └── screenshots/
│       ├── before_patch.png
│       └── after_patch.png
├── judgments/
│   ├── functional.json
│   ├── human-experience.json
│   └── rejected-instructions.json
├── replay/
│   ├── replay-spec.json
│   └── reproduction-result.json
├── localization/
│   └── result.json
├── patch/
│   └── result.json
└── verification/
```

### Redaction Rules
- Cookies, auth headers, API keys, passwords, tokens, and private user data are redacted in all artifacts.
- Rejected injection text is truncated to 200 characters.

## Fallback Behavior

| Condition | Behavior |
|-----------|----------|
| No AUTOQA_LLM_API_KEY | browser-use adapter returns BLOCKED_BY_MODEL_CREDENTIAL, demo falls back to deterministic Playwright |
| Graphify unavailable | Repository analyzer uses AST and file system inspection |
| browser-use not installed | Adapter returns IMPORT_ERROR, demo falls back to Playwright |

## Test Results

```
94 passed, 0 skipped, 1 warning in 39.88s
```

### Test Coverage
- **E2E**: 2 tests (failing checkout, passing checkout) — session-managed demo server, zero skips
- **Unit**: 51 tests
  - Product Intent Graph builder (3 tests)
  - Persona validation (6 tests)
  - Browser policy / prompt injection (8 tests)
  - Judges (6 tests)
  - Replay compiler (5 tests)
  - Journey planner (3 tests)
  - Coupon invariant (existing)
  - Candidate ranking (existing)
  - Patch scope (existing)
  - Evidence hashing (existing)
  - Reproduce guard (existing)
- **Integration**: 5 tests (localizer, patch worker, verifier gate, control plane)
- **Foundation**: 1 test

## Commits

1. `test: make demo e2e server lifecycle deterministic`
2. `feat: add product intent graph builder`
3. `feat: add persona and autonomous journey planner`
4. `feat: integrate browser-use behind browser agent port`
5. `feat: add functional and human experience judges`
6. `feat: add exploration-to-playwright replay compiler`
7. `feat: add browser prompt-injection defenses`
8. `feat: add human web evaluation demo orchestrator and commands`
9. `test: add tests for product model, personas, browser policy, judges, replay, planner`
