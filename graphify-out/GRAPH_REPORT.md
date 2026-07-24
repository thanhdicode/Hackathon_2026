# Graph Report - .  (2026-07-24)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1585 nodes · 2637 edges · 148 communities (109 shown, 39 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 133 edges (avg confidence: 0.55)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `51c33a08`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- core.py
- autoqa_cognitive/__init__.py
- devDependencies
- builder.py
- properties
- ObservationSanitizer
- properties
- HumanWebDemoResult
- OpenHandsAdapter
- EvidenceCapture
- generate-architecture-code-part1.py
- devDependencies
- IntentGraph
- BudgetTracker
- ._run_impl
- CognitiveRouter
- autoqa_contracts/models.py
- api.py
- .validate
- HumanWebDemo
- ReplayCompiler
- compilerOptions
- credentialed_preflight.py
- PatchRequest
- WorkspaceManager
- compilerOptions
- FaultLocalizer
- ReproductionResult
- Artifact
- TestBenchmarkManifest
- TestCartUtilsBug
- LocalPatchAdapter
- autoqa_browser/__init__.py
- VerificationResult
- journey_planner.py
- OpenHandsDiagnosisOutput
- validate_foundation.py
- checkout/page.tsx
- autoqa_product_model/__init__.py
- run-remaining-apps-tests.py
- ._diagnose_cli
- LineageError
- browser_use_adapter.py
- test_openhands_real.py
- properties
- BrowserUseAdapter
- type
- verify-references.py
- RepositoryAnalyzer
- PatchGateResult
- ReproduceGuardResult
- _check_credentials
- BrowserAgentPort
- required
- run-adrs-docs.py
- restore_fixture.py
- _resolve_api_key
- test_passing_checkout.py
- run_mvp_benchmark.py
- .execute_journey
- test_browser_use_real.py
- web/src/app/page.tsx
- playwright
- enum
- ids.py
- test_qoder_permissions.py
- conftest.py
- _context
- test_failing_checkout.py
- BudgetTracker
- EscalationPolicy
- agent-result.schema.json
- intent.py
- confidence
- type
- hashing.py
- LocalizationSignalType
- CommandPolicy
- web/src/app/layout.tsx
- .eslintrc.json
- demo-app/src/app/layout.tsx
- duration_ms
- check
- run-services-docker.py
- clone-references.sh
- wsl-openhands.sh
- next.config.ts
- tailwind.config.ts
- next.config.mjs
- tailwind.config.mjs
- install-tools.sh script
- setup-graphify.sh script
- setup-qoder.sh script
- update-references.sh script
- final-demo.sh script
- build.sh script
- query.sh script
- update.sh script
- verify-all.sh script
- credentialed/__init__.py
- agent-protocol
- autoqa-browser-worker
- autoqa_control_plane
- autoqa_fault_localizer
- autoqa-foundation
- autoqa_orchestrator
- autoqa-patch-worker
- autoqa_repository_analyzer
- autoqa_verifier
- cognitive-runtime
- contracts
- evidence-schema
- product-intent-graph
- product-model
- shared
- usability.py

## God Nodes (most connected - your core abstractions)
1. `OpenHandsAdapter` - 43 edges
2. `HumanWebDemo` - 33 edges
3. `PatchRequest` - 30 edges
4. `ReproductionResult` - 26 edges
5. `HeroDemoOrchestrator` - 26 edges
6. `DiagnosisResult` - 26 edges
7. `WorkspaceManager` - 26 edges
8. `LocalPatchAdapter` - 24 edges
9. `DiagnosisRequest` - 23 edges
10. `TestOpenHandsAdapter` - 21 edges

## Surprising Connections (you probably didn't know these)
- `test_patch_adapter_uses_port_not_openhands_internals()` --indirect_call--> `CodeAgentPort`  [INFERRED]
  tests/architecture/test_adapter_boundaries.py → services/patch-worker/src/autoqa_patch/ports.py
- `HeroDemoOrchestrator` --uses--> `OrchestratorPhase`  [INFERRED]
  services/orchestrator/src/autoqa_orchestrator/hero_demo.py → packages/agent-protocol/src/autoqa_agent_protocol/state_machine.py
- `HeroDemoResult` --uses--> `OrchestratorPhase`  [INFERRED]
  services/orchestrator/src/autoqa_orchestrator/hero_demo.py → packages/agent-protocol/src/autoqa_agent_protocol/state_machine.py
- `HeroDemoOrchestrator` --uses--> `ReproduceGuard`  [INFERRED]
  services/orchestrator/src/autoqa_orchestrator/hero_demo.py → packages/contracts/src/autoqa_contracts/gates.py
- `HeroDemoResult` --uses--> `ReproduceGuard`  [INFERRED]
  services/orchestrator/src/autoqa_orchestrator/hero_demo.py → packages/contracts/src/autoqa_contracts/gates.py

## Import Cycles
- None detected.

## Communities (148 total, 39 thin omitted)

### Community 0 - "core.py"
Cohesion: 0.05
Nodes (46): datetime, AgentResponse, AgentState, AgentStatus, BaseModel, Enum, str, OrchestratorPhase (+38 more)

### Community 1 - "autoqa_cognitive/__init__.py"
Cohesion: 0.06
Nodes (36): EscalationPolicy, RoutingDecision, Escalation policy for the cognitive runtime., Record a failure for a task class. Returns the new failure count., Reset failure count for a task class after success., Check if failures warrant escalation., Determine if an independent critic is needed., Determine if independent verification is needed. (+28 more)

### Community 2 - "devDependencies"
Cohesion: 0.05
Nodes (40): eslint, eslint-config-next, dependencies, next, react, react-dom, devDependencies, autoprefixer (+32 more)

### Community 3 - "builder.py"
Cohesion: 0.11
Nodes (28): _extract_buttons(), _extract_inputs(), _extract_links(), _extract_text(), _extract_visible_text(), ProductIntentGraphBuilder, Any, Product Intent Graph builder.  Combines browser observations, visible labels, fo (+20 more)

### Community 4 - "properties"
Cohesion: 0.05
Nodes (39): additionalProperties, items, minItems, type, items, minItems, type, type (+31 more)

### Community 5 - "ObservationSanitizer"
Cohesion: 0.07
Nodes (32): gen_id(), ContentClassification, ObservationSanitizer, Any, BaseModel, Enum, str, Browser observation sanitizer and prompt-injection defense.  Treats all website (+24 more)

### Community 6 - "properties"
Cohesion: 0.05
Nodes (36): additionalProperties, type, type, type, type, items, type, type (+28 more)

### Community 7 - "HumanWebDemoResult"
Cohesion: 0.09
Nodes (31): ConfidenceLevel, FunctionalFinding, FunctionalJudge, FunctionalJudgeResult, HumanExperienceJudge, HumanExperienceJudgeResult, JudgeVerdict, Any (+23 more)

### Community 8 - "OpenHandsAdapter"
Cohesion: 0.10
Nodes (16): OpenHandsAdapter, Detect which OpenHands integration engine is available., Create and apply a patch using OpenHands., Create patch using OpenHands Python SDK., Create patch using OpenHands headless CLI via WSL2., Build patch prompt for OpenHands.          Does NOT include the predetermined, Validate diff against sandbox constraints., Extract changed file paths from unified diff. (+8 more)

### Community 9 - "EvidenceCapture"
Cohesion: 0.08
Nodes (26): BaseArtifact, EvidenceType, BaseModel, Enum, str, Base artifact contract shared by all evidence and result types., Classification of evidence provenance., Redaction state of an artifact. (+18 more)

### Community 10 - "generate-architecture-code-part1.py"
Cohesion: 0.12
Nodes (33): agent_protocol_models(), agent_protocol_state_machine(), cognitive_runtime_budget(), cognitive_runtime_escalation(), cognitive_runtime_models(), cognitive_runtime_policy(), cognitive_runtime_router(), contracts_gates() (+25 more)

### Community 11 - "devDependencies"
Cohesion: 0.06
Nodes (31): dependencies, next, react, react-dom, devDependencies, autoprefixer, postcss, tailwindcss (+23 more)

### Community 12 - "IntentGraph"
Cohesion: 0.08
Nodes (17): IntentEdge, IntentNode, GraphFreshness, GraphQuery, IntentGraph, BaseModel, Product Intent Graph data structure and query interface., Tracks when the graph was last built and its status. (+9 more)

### Community 13 - "BudgetTracker"
Cohesion: 0.08
Nodes (20): AgentMetrics, AgentResponse, AgentState, AgentStatus, Budget, BaseModel, Enum, str (+12 more)

### Community 14 - "._run_impl"
Cohesion: 0.11
Nodes (18): PatchAcceptanceContext, PatchAcceptanceGate, PlaywrightAdapter, Real Playwright adapter for deterministic browser automation.      Used for:, HeroDemoOrchestrator, HeroDemoResult, main(), Restore the buggy fixture before starting. (+10 more)

### Community 15 - "CognitiveRouter"
Cohesion: 0.11
Nodes (22): Confidence, CostEstimate, ModelCapability, BaseModel, Enum, str, RoutingDecision, TaskComplexity (+14 more)

### Community 16 - "autoqa_contracts/models.py"
Cohesion: 0.11
Nodes (24): AgentDecision, ApplicationTarget, BugHypothesis, CostEvent, Journey, JourneyStep, LocalizationSignal, MemoryRecord (+16 more)

### Community 17 - "api.py"
Cohesion: 0.09
Nodes (19): Workspace, get_run(), get_run_artifacts(), get_run_events(), Any, BaseModel, Minimum control-plane API for the hero demo.  Endpoints:     POST /api/runs, Get state transition events for a run. (+11 more)

### Community 18 - ".validate"
Cohesion: 0.13
Nodes (16): Persona, Validate a persona. Returns (valid, reasons)., Validate a set of personas., Tests for persona validation., All default demo personas should pass validation., A persona with vague success criteria should fail., A persona with no primary goal should fail., A persona with impossible constraints should fail. (+8 more)

### Community 19 - "HumanWebDemo"
Cohesion: 0.13
Nodes (16): _find_free_port(), HumanWebDemo, Any, Orchestrates the human web evaluation demo., Execute browser session. Tries browser-use first, falls back to Playwright., Extract checkout values from observations., Build action list from journey execution for replay compilation., Run the fault localizer. (+8 more)

### Community 20 - "ReplayCompiler"
Cohesion: 0.12
Nodes (23): AutonomousBrowserSession, DeterministicReplaySpec, Any, BaseModel, Exploration-to-Playwright replay compiler.  Converts an AutonomousBrowserSession, Generate Playwright Python code from a replay spec., Represents the output of an autonomous browser exploration session., Compiles autonomous browser sessions into deterministic replay specs. (+15 more)

### Community 21 - "compilerOptions"
Cohesion: 0.07
Nodes (26): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+18 more)

### Community 22 - "credentialed_preflight.py"
Cohesion: 0.13
Nodes (26): Path, check_browser_executable(), check_browser_use_credentials(), check_browser_use_installed(), check_graphify_graph_generated(), check_graphify_installed(), check_openhands_installed(), check_openhands_llm_configured() (+18 more)

### Community 23 - "PatchRequest"
Cohesion: 0.23
Nodes (14): FakeCodeAgent, Deterministic fake code agent for architecture tests., Restricted local patch adapter for the hero vertical slice.  This adapter sits b, OpenHands adapter behind CodeAgentPort.  Priority chain for integration: 1. O, DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult (+6 more)

### Community 24 - "WorkspaceManager"
Cohesion: 0.10
Nodes (10): Path, Create an isolated copy of the repository for OpenHands.          Copies the sou, Check if a file path is allowed for patching., Check if a command is allowed in the sandbox., Validate a patch against sandbox constraints.          Returns (valid, reason)., Remove the sandbox workspace., Manages isolated sandbox workspaces for OpenHands execution., WorkspaceManager (+2 more)

### Community 25 - "compilerOptions"
Cohesion: 0.08
Nodes (24): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+16 more)

### Community 27 - "FaultLocalizer"
Cohesion: 0.14
Nodes (16): FakeFaultLocalizer, FaultLocalizer, Real first-version localizer for the Next.js demo app.      Uses deterministic, Backward-compatible alias for the fault localizer., Integration test: localizer → ranked candidates., test_localizer_returns_ranked_candidates(), _hypothesis(), Unit tests for candidate ranking from the fault localizer. (+8 more)

### Community 28 - "ReproductionResult"
Cohesion: 0.19
Nodes (17): ReproduceGuard, ReproduceGuardResult, PatchProposal, ReproductionResult, Reproduce-before-patch guard.  A patch request must be rejected unless: 1. The s, _patch(), test_fully_satisfied_reproduction_is_allowed(), test_missing_reproduction_is_rejected() (+9 more)

### Community 29 - "Artifact"
Cohesion: 0.12
Nodes (17): Artifact, BrowserObservation, ScreenshotArtifact, AccessibilityEvidence, ConsoleEvidence, DOMEvidence, EvidenceEnvelope, NetworkEvidence (+9 more)

### Community 30 - "TestBenchmarkManifest"
Cohesion: 0.09
Nodes (6): Unit tests for the MVP benchmark manifest and runner., Tests for the benchmark runner script structure., Tests for the benchmark manifest structure and content., Ground-truth source must have _note indicating it's for scoring only., TestBenchmarkManifest, TestBenchmarkRunner

### Community 31 - "TestCartUtilsBug"
Cohesion: 0.10
Nodes (10): Unit tests for the second defect scenario (cart quantity bug).  Tests that: 1. T, Tests for the cart quantity defect scenario., The buggy version should NOT multiply price * quantity., The fixed version should multiply price * quantity., restore_fixture.py quantity-buggy should produce buggy cart-utils.ts., restore_fixture.py clean should produce fixed cart-utils.ts., restore_fixture.py coupon-buggy should leave cart-utils.ts in fixed state., Checkout page should have quantity increase/decrease buttons. (+2 more)

### Community 32 - "LocalPatchAdapter"
Cohesion: 0.14
Nodes (11): LocalPatchAdapter, Apply the fix to the source code.          Replaces the fixed-amount discount wi, Generate a unified diff string., Restricted local coding-agent adapter for the seeded demo defect.      Only modi, Diagnose the root cause from reproduction evidence., Create and apply a minimal patch to the discount function.          Replaces:, Unit tests for patch scope validation., _reproduction() (+3 more)

### Community 33 - "autoqa_browser/__init__.py"
Cohesion: 0.18
Nodes (13): Browser worker package., JourneyExecutionRequest, JourneyExecutionResult, BaseModel, Browser worker models., Request to execute a browser journey., Result of a browser journey execution., _parse_vnd() (+5 more)

### Community 34 - "VerificationResult"
Cohesion: 0.10
Nodes (15): BuildResult, RegressionResult, VerificationResult, Patch acceptance gate.  A patch must be rejected unless: 1. The original symptom, Journey, Protocol, ReplayPort, Journey (+7 more)

### Community 35 - "journey_planner.py"
Cohesion: 0.15
Nodes (15): JourneyPlan, JourneyPlanner, PlannedAction, BaseModel, Persona, Autonomous journey planner.  Converts a ProductIntentGraph + Persona + Goal into, Plans a journey from a ProductIntentGraph and Persona.      Discovers available, Generate a JourneyPlan from the PIG and persona. (+7 more)

### Community 36 - "OpenHandsDiagnosisOutput"
Cohesion: 0.15
Nodes (14): Diagnose the root cause using OpenHands., Diagnose using OpenHands Python SDK., OpenHandsDiagnosisInput, OpenHandsDiagnosisOutput, OpenHandsExecutionMeta, OpenHandsPatchInput, OpenHandsPatchOutput, BaseModel (+6 more)

### Community 37 - "validate_foundation.py"
Cohesion: 0.30
Nodes (17): check_agents(), check_docs_quality(), check_external(), check_json(), check_mcp(), check_required_docs(), check_rules(), check_secrets() (+9 more)

### Community 38 - "checkout/page.tsx"
Cohesion: 0.26
Nodes (10): CheckoutPage(), HomePage(), Product, PRODUCTS, calculateCartSubtotal(), CartItem, updateQuantity(), calculateDiscount() (+2 more)

### Community 39 - "autoqa_product_model/__init__.py"
Cohesion: 0.22
Nodes (13): Invariant, BaseModel, Journey, JourneyStep, BaseModel, default_demo_personas(), PersonaValidator, Persona engine.  Provides persona definitions and deterministic validation. Pers (+5 more)

### Community 40 - "run-remaining-apps-tests.py"
Cohesion: 0.24
Nodes (15): check_mcp(), main(), readme(), test_adapter_boundaries(), test_docker_config(), test_service_imports(), web_layout(), web_next_config() (+7 more)

### Community 41 - "._diagnose_cli"
Cohesion: 0.13
Nodes (11): _detect_openhands_cli(), _detect_openhands_version(), _is_wsl_available(), Diagnose using OpenHands headless CLI via WSL2., Build OpenHands CLI command for WSL2 or native Linux., Build diagnosis prompt for OpenHands.          Does NOT include the predetermi, Detect installed OpenHands version. Returns None if not installed., Convert a Windows path to a WSL path. (+3 more)

### Community 42 - "LineageError"
Cohesion: 0.24
Nodes (6): Exception, EvidenceLineage, LineageError, Evidence lineage tracker.  Enforces lineage rules: - Every bug hypothesis refere, Raised when evidence lineage is broken., Validates that evidence lineage rules are satisfied.

### Community 43 - "browser_use_adapter.py"
Cohesion: 0.21
Nodes (8): _detect_browser_use_version(), _get_allowed_origins(), _get_env_bool(), browser-use adapter.  Wraps browser-use as a pinned Python dependency behind the, Detect installed browser-use version. Returns None if not installed., Unit tests for browser-use adapter contract behavior.  Tests that: 1. Adapter re, Tests for browser-use version detection., TestVersionDetection

### Community 44 - "test_openhands_real.py"
Cohesion: 0.27
Nodes (10): Sandbox workspace manager for OpenHands execution.  Creates isolated workspace c, _has_openhands(), _has_openhands_key(), _make_hypothesis(), _make_reproduction(), Credentialed test: real OpenHands execution.  Only runs when OPENHANDS_API_KEY i, Execute a real OpenHands diagnosis session., Execute a real OpenHands patch creation session. (+2 more)

### Community 45 - "properties"
Cohesion: 0.18
Nodes (11): type, type, type, properties, agent_name, agent_step_id, decision, retryable (+3 more)

### Community 46 - "BrowserUseAdapter"
Cohesion: 0.35
Nodes (5): BrowserUseAdapter, Real adapter for browser-use exploratory browser agent.      All browser-use imp, _make_request(), Tests for adapter behavior without browser-use installed., TestAdapterBehavior

### Community 47 - "type"
Cohesion: 0.20
Nodes (10): items, type, items, type, type, artifact_refs, evidence_refs, uncertainties (+2 more)

### Community 48 - "verify-references.py"
Cohesion: 0.40
Nodes (9): _build_entry(), _check_only(), _commit(), _detect_license(), _is_cloned(), main(), _probe_remote(), Path (+1 more)

### Community 49 - "RepositoryAnalyzer"
Cohesion: 0.22
Nodes (6): FakeRepositoryAnalyzer, Path, Deprecated. Use RepositoryAnalyzer instead., Real repository analyzer using AST and file system inspection.      Does not u, Extract import statements from a Python file using AST., RepositoryAnalyzer

### Community 50 - "PatchGateResult"
Cohesion: 0.25
Nodes (7): PatchAcceptanceGate, PatchGateInput, PatchGateResult, BaseModel, Inputs to the patch acceptance gate., Result of the patch acceptance gate., Deterministic gate that blocks patch acceptance until all criteria pass.

### Community 51 - "ReproduceGuardResult"
Cohesion: 0.25
Nodes (7): BaseModel, Inputs to the reproduce guard., Result of the reproduce guard check., Deterministic guard that blocks patching before reproduction., ReproduceGuard, ReproduceGuardInput, ReproduceGuardResult

### Community 52 - "_check_credentials"
Cohesion: 0.33
Nodes (4): _check_credentials(), Check if LLM credentials are available. Returns (available, reason)., Tests for credential detection logic., TestCredentialDetection

### Community 53 - "BrowserAgentPort"
Cohesion: 0.22
Nodes (6): BrowserAgentPort, Protocol, Port for browser agent execution.      browser-use is the primary exploratory br, Execute a persona journey and return observations + evidence., test_browser_adapter_does_not_import_browser_use_internals(), test_patch_adapter_uses_port_not_openhands_internals()

### Community 54 - "required"
Cohesion: 0.25
Nodes (8): evidence_refs, required, agent_name, agent_step_id, confidence, retryable, run_id, status

### Community 55 - "run-adrs-docs.py"
Cohesion: 0.46
Nodes (7): adr_body(), adr_readme(), main(), project_memory(), repo_composition_plan(), risk_register(), write()

### Community 56 - "restore_fixture.py"
Cohesion: 0.46
Nodes (7): main(), Path, Fixture restoration script for the demo application.  Restores intentionally bug, restore_clean(), restore_coupon_buggy(), restore_quantity_buggy(), _write()

### Community 57 - "_resolve_api_key"
Cohesion: 0.36
Nodes (4): Resolve API key from env, checking provider-specific vars as fallback., _resolve_api_key(), Tests for API key resolution from provider-specific env vars., TestAPIKeyResolution

### Community 58 - "test_passing_checkout.py"
Cohesion: 0.29
Nodes (6): _parse_vnd(), patched_demo_server_url(), E2E test: passing checkout after patch.  This test patches the demo app's pricin, Apply the fix patch, then restore buggy state after test., The fixed checkout should show correct discount and total., test_passing_checkout_after_patch()

### Community 59 - "run_mvp_benchmark.py"
Cohesion: 0.43
Nodes (6): load_manifest(), main(), Any, MVP benchmark runner for multi-scenario defect detection and repair.  Runs the a, Run a single benchmark scenario and collect metrics., run_scenario()

### Community 60 - ".execute_journey"
Cohesion: 0.29
Nodes (5): _build_llm(), Any, Execute a journey using browser-use.          Creates a browser-use Agent with a, Build a persona-driven task prompt for browser-use.          The prompt guides t, Build an LLM instance from environment configuration.      Returns None if crede

### Community 61 - "test_browser_use_real.py"
Cohesion: 0.38
Nodes (6): _has_credentials(), Credentialed test: real browser-use execution.  Only runs when AUTOQA_LLM_API_KE, Execute a real browser-use session against the demo app.      This test requires, Verify that browser-use adapter records execution metadata., test_browser_use_real_session(), test_browser_use_records_execution_metadata()

### Community 62 - "web/src/app/page.tsx"
Cohesion: 0.47
Nodes (5): formatVnd(), HomePage(), RunEvent, RunStatus, trustBadge()

### Community 63 - "playwright"
Cohesion: 0.33
Nodes (5): graphify-mcp, npx, graphify, playwright, @playwright/mcp

### Community 64 - "enum"
Cohesion: 0.33
Nodes (6): HUMAN_REVIEW, status, enum, BLOCKED, FAILED, SUCCEEDED

### Community 65 - "ids.py"
Cohesion: 0.33
Nodes (5): new_id(), new_run_id(), ID generation utilities., Generate a new run ID with a prefix., Generate a new unique ID.

### Community 66 - "test_qoder_permissions.py"
Cohesion: 0.60
Nodes (5): _agent_tools(), test_fault_localizer_is_read_only(), test_patch_agent_has_mutation_tools(), test_repository_analyst_is_read_only(), test_verification_agent_no_edit_write()

### Community 67 - "conftest.py"
Cohesion: 0.47
Nodes (5): demo_server_url(), _find_free_port(), Shared pytest fixtures for AutoQA tests.  Provides a session-managed demo server, Start the demo Next.js app on a free port for the test session.      Restores th, _wait_for_health()

### Community 68 - "_context"
Cohesion: 0.60
Nodes (5): _build(), _context(), test_all_conditions_met_accepted(), test_missing_human_approval_rejected(), _verified_result()

### Community 69 - "test_failing_checkout.py"
Cohesion: 0.40
Nodes (4): _parse_vnd(), E2E test: failing checkout before patch.  This test runs the Playwright journey, The buggy checkout should show wrong discount and total., test_failing_checkout_before_patch()

### Community 72 - "agent-result.schema.json"
Cohesion: 0.40
Nodes (4): additionalProperties, $schema, title, type

### Community 73 - "intent.py"
Cohesion: 0.67
Nodes (3): Intent, BaseModel, UserGoal

### Community 74 - "confidence"
Cohesion: 0.50
Nodes (4): maximum, minimum, type, confidence

### Community 75 - "type"
Cohesion: 0.50
Nodes (4): stop_reason, type, null, string

### Community 76 - "hashing.py"
Cohesion: 0.50
Nodes (3): Hashing utilities for evidence integrity., Compute SHA-256 hex digest of the input., sha256_hex()

### Community 77 - "LocalizationSignalType"
Cohesion: 0.67
Nodes (3): LocalizationSignalType, Enum, str

### Community 82 - "duration_ms"
Cohesion: 0.67
Nodes (3): minimum, type, duration_ms

### Community 147 - "usability.py"
Cohesion: 0.67
Nodes (3): BaseModel, UsabilityEvaluation, UsabilityMetric

## Knowledge Gaps
- **205 isolated node(s):** `npx`, `@playwright/mcp`, `graphify-mcp`, `nextConfig`, `name` (+200 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **39 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CognitiveRouter` connect `CognitiveRouter` to `autoqa_cognitive/__init__.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Why does `RoutingPolicy` connect `autoqa_cognitive/__init__.py` to `CognitiveRouter`?**
  _High betweenness centrality (0.065) - this node is a cross-community bridge._
- **Why does `HumanWebDemo` connect `HumanWebDemo` to `core.py`, `LocalPatchAdapter`, `journey_planner.py`, `builder.py`, `ObservationSanitizer`, `autoqa_product_model/__init__.py`, `HumanWebDemoResult`, `BrowserUseAdapter`, `._run_impl`, `ReplayCompiler`, `FaultLocalizer`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `OpenHandsAdapter` (e.g. with `OpenHandsDiagnosisInput` and `OpenHandsDiagnosisOutput`) actually correct?**
  _`OpenHandsAdapter` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `HumanWebDemo` (e.g. with `ProductIntentGraphBuilder` and `JourneyPlanner`) actually correct?**
  _`HumanWebDemo` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 9 inferred relationships involving `PatchRequest` (e.g. with `HeroDemoOrchestrator` and `._run_impl()`) actually correct?**
  _`PatchRequest` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 2 inferred relationships involving `ReproductionResult` (e.g. with `.test_localizer_finds_cart_utils_with_quantity_keywords()` and `.test_localizer_finds_pricing_with_coupon_keywords()`) actually correct?**
  _`ReproductionResult` has 2 INFERRED edges - model-reasoned connections that need verification._