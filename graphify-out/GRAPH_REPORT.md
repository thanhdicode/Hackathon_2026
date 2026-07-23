# Graph Report - .  (2026-07-23)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 1555 nodes · 2589 edges · 153 communities (112 shown, 41 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 133 edges (avg confidence: 0.55)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3272e2b1`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- autoqa_cognitive/__init__.py
- devDependencies
- properties
- builder.py
- ObservationSanitizer
- properties
- Artifact
- OpenHandsAdapter
- FaultLocalizer
- generate-architecture-code-part1.py
- devDependencies
- IntentGraph
- BudgetTracker
- CognitiveRouter
- autoqa_browser/__init__.py
- ReplayCompiler
- compilerOptions
- PatchRequest
- WorkspaceManager
- compilerOptions
- HumanWebDemoResult
- HumanWebDemo
- autoqa_orchestrator/__init__.py
- ._run_impl
- ReproductionResult
- TestBenchmarkManifest
- artifact.py
- TestCartUtilsBug
- core.py
- hero_demo.py
- autoqa_contracts/models.py
- LocalPatchAdapter
- verify-references.py
- OpenHandsDiagnosisOutput
- validate_foundation.py
- checkout/page.tsx
- HeroDemoOrchestrator
- run-remaining-apps-tests.py
- BrowserUseAdapter
- .validate
- ._diagnose_cli
- api.py
- VerificationResult
- patch_gate.py
- default_demo_personas
- test_openhands_real.py
- LineageError
- autoqa_agent_protocol/models.py
- properties
- type
- WorkspaceRepositoryPort
- Persona
- persona_engine.py
- .judge
- RepositoryAnalyzer
- ReproduceGuardResult
- _check_credentials
- human_web_demo.py
- required
- restore_fixture.py
- _resolve_api_key
- test_passing_checkout.py
- run_mvp_benchmark.py
- browser_use_adapter.py
- .execute_journey
- test_browser_use_real.py
- web/src/app/page.tsx
- playwright
- enum
- ids.py
- test_qoder_permissions.py
- conftest.py
- test_failing_checkout.py
- BudgetTracker
- EscalationPolicy
- agent-result.schema.json
- build_hero_journey
- test_control_plane.py
- confidence
- type
- hashing.py
- LocalizationSignalType
- CommandPolicy
- test_adapter_boundaries.py
- web/src/app/layout.tsx
- .eslintrc.json
- demo-app/src/app/layout.tsx
- duration_ms
- gen_id
- check
- run-services-docker.py
- clone-references.sh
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
- `test_browser_adapter_does_not_import_browser_use_internals()` --indirect_call--> `BrowserAgentPort`  [INFERRED]
  tests/architecture/test_adapter_boundaries.py → services/browser-worker/src/autoqa_browser/ports.py
- `test_patch_adapter_uses_port_not_openhands_internals()` --indirect_call--> `CodeAgentPort`  [INFERRED]
  tests/architecture/test_adapter_boundaries.py → services/patch-worker/src/autoqa_patch/ports.py
- `HeroDemoOrchestrator` --uses--> `OrchestratorPhase`  [INFERRED]
  services/orchestrator/src/autoqa_orchestrator/hero_demo.py → packages/agent-protocol/src/autoqa_agent_protocol/state_machine.py
- `HeroDemoResult` --uses--> `OrchestratorPhase`  [INFERRED]
  services/orchestrator/src/autoqa_orchestrator/hero_demo.py → packages/agent-protocol/src/autoqa_agent_protocol/state_machine.py
- `EvidenceCapture` --uses--> `EvidenceType`  [INFERRED]
  services/browser-worker/src/autoqa_browser/evidence_capture.py → packages/contracts/src/autoqa_contracts/artifact.py

## Import Cycles
- None detected.

## Communities (153 total, 41 thin omitted)

### Community 0 - "autoqa_cognitive/__init__.py"
Cohesion: 0.06
Nodes (36): EscalationPolicy, RoutingDecision, Escalation policy for the cognitive runtime., Record a failure for a task class. Returns the new failure count., Reset failure count for a task class after success., Check if failures warrant escalation., Determine if an independent critic is needed., Determine if independent verification is needed. (+28 more)

### Community 1 - "devDependencies"
Cohesion: 0.05
Nodes (40): eslint, eslint-config-next, dependencies, next, react, react-dom, devDependencies, autoprefixer (+32 more)

### Community 2 - "properties"
Cohesion: 0.05
Nodes (39): additionalProperties, items, minItems, type, items, minItems, type, type (+31 more)

### Community 3 - "builder.py"
Cohesion: 0.11
Nodes (27): _extract_buttons(), _extract_inputs(), _extract_links(), _extract_text(), _extract_visible_text(), ProductIntentGraphBuilder, Any, Product Intent Graph builder.  Combines browser observations, visible labels, fo (+19 more)

### Community 4 - "ObservationSanitizer"
Cohesion: 0.07
Nodes (31): ContentClassification, ObservationSanitizer, Any, BaseModel, Enum, str, Browser observation sanitizer and prompt-injection defense.  Treats all website, Sanitize a list of browser observations.          Classifies text content, rejec (+23 more)

### Community 5 - "properties"
Cohesion: 0.05
Nodes (36): additionalProperties, type, type, type, type, items, type, type (+28 more)

### Community 6 - "Artifact"
Cohesion: 0.08
Nodes (25): AccessibilityArtifact, Artifact, BrowserObservation, ConsoleArtifact, DOMArtifact, NetworkArtifact, ScreenshotArtifact, AccessibilityEvidence (+17 more)

### Community 7 - "OpenHandsAdapter"
Cohesion: 0.10
Nodes (16): OpenHandsAdapter, Detect which OpenHands integration engine is available., Create and apply a patch using OpenHands., Create patch using OpenHands Python SDK., Create patch using OpenHands headless CLI via WSL2., Build patch prompt for OpenHands.          Does NOT include the predetermined, Validate diff against sandbox constraints., Extract changed file paths from unified diff. (+8 more)

### Community 8 - "FaultLocalizer"
Cohesion: 0.09
Nodes (22): BugHypothesis, FakeFaultLocalizer, FaultLocalizer, Real first-version localizer for the Next.js demo app.      Uses deterministic, Backward-compatible alias for the fault localizer., Extract symptom keywords from the hypothesis and reproduction evidence., Localize the root cause using deterministic signals., FaultLocalizerPort (+14 more)

### Community 9 - "generate-architecture-code-part1.py"
Cohesion: 0.12
Nodes (33): agent_protocol_models(), agent_protocol_state_machine(), cognitive_runtime_budget(), cognitive_runtime_escalation(), cognitive_runtime_models(), cognitive_runtime_policy(), cognitive_runtime_router(), contracts_gates() (+25 more)

### Community 10 - "devDependencies"
Cohesion: 0.06
Nodes (31): dependencies, next, react, react-dom, devDependencies, autoprefixer, postcss, tailwindcss (+23 more)

### Community 11 - "IntentGraph"
Cohesion: 0.08
Nodes (17): IntentEdge, IntentNode, GraphFreshness, GraphQuery, IntentGraph, BaseModel, Product Intent Graph data structure and query interface., Tracks when the graph was last built and its status. (+9 more)

### Community 12 - "BudgetTracker"
Cohesion: 0.08
Nodes (20): AgentMetrics, AgentResponse, AgentState, AgentStatus, Budget, BaseModel, Enum, str (+12 more)

### Community 13 - "CognitiveRouter"
Cohesion: 0.11
Nodes (22): Confidence, CostEstimate, ModelCapability, BaseModel, Enum, str, RoutingDecision, TaskComplexity (+14 more)

### Community 14 - "autoqa_browser/__init__.py"
Cohesion: 0.12
Nodes (20): Browser worker package., JourneyExecutionRequest, JourneyExecutionResult, BaseModel, Browser worker models., Request to execute a browser journey., Result of a browser journey execution., _parse_vnd() (+12 more)

### Community 15 - "ReplayCompiler"
Cohesion: 0.12
Nodes (23): AutonomousBrowserSession, DeterministicReplaySpec, Any, BaseModel, Exploration-to-Playwright replay compiler.  Converts an AutonomousBrowserSession, Generate Playwright Python code from a replay spec., Represents the output of an autonomous browser exploration session., Compiles autonomous browser sessions into deterministic replay specs. (+15 more)

### Community 16 - "compilerOptions"
Cohesion: 0.07
Nodes (26): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+18 more)

### Community 17 - "PatchRequest"
Cohesion: 0.23
Nodes (14): FakeCodeAgent, Deterministic fake code agent for architecture tests., Restricted local patch adapter for the hero vertical slice.  This adapter sits b, OpenHands adapter behind CodeAgentPort.  Priority chain for integration: 1. O, DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult (+6 more)

### Community 18 - "WorkspaceManager"
Cohesion: 0.10
Nodes (10): Path, Create an isolated copy of the repository for OpenHands.          Copies the sou, Check if a file path is allowed for patching., Check if a command is allowed in the sandbox., Validate a patch against sandbox constraints.          Returns (valid, reason)., Remove the sandbox workspace., Manages isolated sandbox workspaces for OpenHands execution., WorkspaceManager (+2 more)

### Community 19 - "compilerOptions"
Cohesion: 0.08
Nodes (24): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+16 more)

### Community 20 - "HumanWebDemoResult"
Cohesion: 0.12
Nodes (23): ConfidenceLevel, FunctionalJudge, HumanExperienceJudge, JudgeVerdict, Enum, str, Functional and Human Experience judges.  FunctionalJudge uses deterministic evid, Human experience judge.      Evaluates navigational clarity, action feedback, wo (+15 more)

### Community 21 - "HumanWebDemo"
Cohesion: 0.15
Nodes (12): HumanWebDemo, Any, Orchestrates the human web evaluation demo., Build PIG using Playwright to observe the site., Execute browser session. Tries browser-use first, falls back to Playwright., Extract checkout values from observations., Build action list from journey execution for replay compilation., Run the fault localizer. (+4 more)

### Community 22 - "autoqa_orchestrator/__init__.py"
Cohesion: 0.15
Nodes (21): Reproduce the bug using deterministic Playwright., CheckoutValues, CouponInvariant, expected_discount(), expected_total(), expected_values(), format_vnd(), Business invariant for the SAVE10 coupon.  This is deterministic application cod (+13 more)

### Community 24 - "._run_impl"
Cohesion: 0.16
Nodes (17): PatchAcceptanceContext, PatchAcceptanceGate, BuildResult, SourceLocation, HeroDemoResult, PlaywrightReplay, Replays the hero journey using Playwright for independent verification.      T, _build() (+9 more)

### Community 25 - "ReproductionResult"
Cohesion: 0.19
Nodes (17): ReproduceGuard, ReproduceGuardResult, PatchProposal, ReproductionResult, Reproduce-before-patch guard.  A patch request must be rejected unless: 1. The s, _patch(), test_fully_satisfied_reproduction_is_allowed(), test_missing_reproduction_is_rejected() (+9 more)

### Community 26 - "TestBenchmarkManifest"
Cohesion: 0.09
Nodes (6): Unit tests for the MVP benchmark manifest and runner., Tests for the benchmark runner script structure., Tests for the benchmark manifest structure and content., Ground-truth source must have _note indicating it's for scoring only., TestBenchmarkManifest, TestBenchmarkRunner

### Community 27 - "artifact.py"
Cohesion: 0.11
Nodes (18): BaseArtifact, EvidenceType, BaseModel, Enum, str, Base artifact contract shared by all evidence and result types., Classification of evidence provenance., Redaction state of an artifact. (+10 more)

### Community 28 - "TestCartUtilsBug"
Cohesion: 0.10
Nodes (10): Unit tests for the second defect scenario (cart quantity bug).  Tests that: 1. T, Tests for the cart quantity defect scenario., The buggy version should NOT multiply price * quantity., The fixed version should multiply price * quantity., restore_fixture.py quantity-buggy should produce buggy cart-utils.ts., restore_fixture.py clean should produce fixed cart-utils.ts., restore_fixture.py coupon-buggy should leave cart-utils.ts in fixed state., Checkout page should have quantity increase/decrease buttons. (+2 more)

### Community 29 - "core.py"
Cohesion: 0.17
Nodes (13): datetime, Intent, BaseModel, UserGoal, Invariant, BaseModel, Journey, JourneyStep (+5 more)

### Community 30 - "hero_demo.py"
Cohesion: 0.18
Nodes (9): OrchestratorPhase, Enum, str, TransitionTable, Hero demo orchestrator — closed-loop vertical slice.  Connects the state machine, Orchestrator, test_failure_actions_available(), test_invalid_transition() (+1 more)

### Community 31 - "autoqa_contracts/models.py"
Cohesion: 0.16
Nodes (17): AgentDecision, ApplicationTarget, CostEvent, Journey, JourneyStep, LocalizationSignal, MemoryRecord, ModelInvocation (+9 more)

### Community 32 - "LocalPatchAdapter"
Cohesion: 0.14
Nodes (11): LocalPatchAdapter, Apply the fix to the source code.          Replaces the fixed-amount discount wi, Generate a unified diff string., Restricted local coding-agent adapter for the seeded demo defect.      Only modi, Diagnose the root cause from reproduction evidence., Create and apply a minimal patch to the discount function.          Replaces:, Unit tests for patch scope validation., _reproduction() (+3 more)

### Community 33 - "verify-references.py"
Cohesion: 0.20
Nodes (16): adr_body(), adr_readme(), main(), project_memory(), repo_composition_plan(), risk_register(), write(), _build_entry() (+8 more)

### Community 34 - "OpenHandsDiagnosisOutput"
Cohesion: 0.15
Nodes (14): Diagnose the root cause using OpenHands., Diagnose using OpenHands Python SDK., OpenHandsDiagnosisInput, OpenHandsDiagnosisOutput, OpenHandsExecutionMeta, OpenHandsPatchInput, OpenHandsPatchOutput, BaseModel (+6 more)

### Community 35 - "validate_foundation.py"
Cohesion: 0.30
Nodes (17): check_agents(), check_docs_quality(), check_external(), check_json(), check_mcp(), check_required_docs(), check_rules(), check_secrets() (+9 more)

### Community 36 - "checkout/page.tsx"
Cohesion: 0.26
Nodes (10): CheckoutPage(), HomePage(), Product, PRODUCTS, calculateCartSubtotal(), CartItem, updateQuantity(), calculateDiscount() (+2 more)

### Community 37 - "HeroDemoOrchestrator"
Cohesion: 0.15
Nodes (10): HeroDemoOrchestrator, main(), Restore the buggy fixture before starting., Start the Next.js demo app., Stop the demo app process., Run the demo app unit tests., Execute the complete hero demo flow., Entry point for: python -m autoqa_orchestrator.hero_demo (+2 more)

### Community 38 - "run-remaining-apps-tests.py"
Cohesion: 0.24
Nodes (15): check_mcp(), main(), readme(), test_adapter_boundaries(), test_docker_config(), test_service_imports(), web_layout(), web_next_config() (+7 more)

### Community 39 - "BrowserUseAdapter"
Cohesion: 0.22
Nodes (8): BrowserUseAdapter, Real adapter for browser-use exploratory browser agent.      All browser-use imp, _make_request(), Unit tests for browser-use adapter contract behavior.  Tests that: 1. Adapter re, Tests for adapter behavior without browser-use installed., Tests for browser-use version detection., TestAdapterBehavior, TestVersionDetection

### Community 40 - ".validate"
Cohesion: 0.17
Nodes (13): Persona, Validate a persona. Returns (valid, reasons)., Tests for persona validation., A persona with vague success criteria should fail., A persona with no primary goal should fail., A persona with impossible constraints should fail., A persona with duplicated behavior patterns should fail., A persona with unsupported assumptions should fail. (+5 more)

### Community 41 - "._diagnose_cli"
Cohesion: 0.13
Nodes (11): _detect_openhands_cli(), _detect_openhands_version(), _is_wsl_available(), Diagnose using OpenHands headless CLI via WSL2., Build OpenHands CLI command for WSL2 or native Linux., Build diagnosis prompt for OpenHands.          Does NOT include the predetermi, Detect installed OpenHands version. Returns None if not installed., Convert a Windows path to a WSL path. (+3 more)

### Community 42 - "api.py"
Cohesion: 0.21
Nodes (13): get_run(), get_run_artifacts(), get_run_events(), Any, BaseModel, Minimum control-plane API for the hero demo.  Endpoints:     POST /api/runs, Get state transition events for a run., Get artifact listing for a run. (+5 more)

### Community 43 - "VerificationResult"
Cohesion: 0.15
Nodes (7): VerificationResult, Journey, Protocol, ReplayPort, Journey, StagehandReplay, VerificationGate

### Community 44 - "patch_gate.py"
Cohesion: 0.21
Nodes (9): RegressionResult, PatchAcceptanceGate, PatchGateInput, PatchGateResult, BaseModel, Patch acceptance gate.  A patch must be rejected unless: 1. The original symptom, Inputs to the patch acceptance gate., Result of the patch acceptance gate. (+1 more)

### Community 45 - "default_demo_personas"
Cohesion: 0.23
Nodes (11): JourneyPlanner, Plans a journey from a ProductIntentGraph and Persona.      Discovers available, default_demo_personas(), Return the three demo personas for the checkout application., Tests for journey planner., The planner should discover actions from the PIG, not from hardcoded selectors., The planner should not reference pricing.ts or calculateDiscount., The plan should include success and abandonment conditions. (+3 more)

### Community 46 - "test_openhands_real.py"
Cohesion: 0.27
Nodes (10): Sandbox workspace manager for OpenHands execution.  Creates isolated workspace c, _has_openhands(), _has_openhands_key(), _make_hypothesis(), _make_reproduction(), Credentialed test: real OpenHands execution.  Only runs when OPENHANDS_API_KEY i, Execute a real OpenHands diagnosis session., Execute a real OpenHands patch creation session. (+2 more)

### Community 47 - "LineageError"
Cohesion: 0.25
Nodes (6): Exception, EvidenceLineage, LineageError, Evidence lineage tracker.  Enforces lineage rules: - Every bug hypothesis refere, Raised when evidence lineage is broken., Validates that evidence lineage rules are satisfied.

### Community 48 - "autoqa_agent_protocol/models.py"
Cohesion: 0.25
Nodes (8): AgentResponse, AgentState, AgentStatus, BaseModel, Enum, str, test_response_structure(), test_state_has_required_fields()

### Community 49 - "properties"
Cohesion: 0.18
Nodes (11): type, type, type, properties, agent_name, agent_step_id, decision, retryable (+3 more)

### Community 50 - "type"
Cohesion: 0.20
Nodes (10): items, type, items, type, type, artifact_refs, evidence_refs, uncertainties (+2 more)

### Community 51 - "WorkspaceRepositoryPort"
Cohesion: 0.29
Nodes (5): Workspace, Any, Protocol, RunEventSinkPort, WorkspaceRepositoryPort

### Community 52 - "Persona"
Cohesion: 0.29
Nodes (8): JourneyPlan, PlannedAction, BaseModel, Persona, Autonomous journey planner.  Converts a ProductIntentGraph + Persona + Goal into, Generate a JourneyPlan from the PIG and persona., Persona, BaseModel

### Community 53 - "persona_engine.py"
Cohesion: 0.27
Nodes (7): PersonaValidator, Persona engine.  Provides persona definitions and deterministic validation. Pers, Deterministic validation of persona definitions., Validate a set of personas., PersonaSet, All default demo personas should pass validation., test_valid_personas_pass()

### Community 54 - ".judge"
Cohesion: 0.27
Nodes (8): FunctionalFinding, FunctionalJudgeResult, HumanExperienceJudgeResult, Any, BaseModel, Judge human experience from observations., Judge functional correctness from deterministic evidence., UXIssue

### Community 55 - "RepositoryAnalyzer"
Cohesion: 0.22
Nodes (6): FakeRepositoryAnalyzer, Path, Deprecated. Use RepositoryAnalyzer instead., Real repository analyzer using AST and file system inspection.      Does not u, Extract import statements from a Python file using AST., RepositoryAnalyzer

### Community 56 - "ReproduceGuardResult"
Cohesion: 0.25
Nodes (7): BaseModel, Inputs to the reproduce guard., Result of the reproduce guard check., Deterministic guard that blocks patching before reproduction., ReproduceGuard, ReproduceGuardInput, ReproduceGuardResult

### Community 57 - "_check_credentials"
Cohesion: 0.33
Nodes (4): _check_credentials(), Check if LLM credentials are available. Returns (available, reason)., Tests for credential detection logic., TestCredentialDetection

### Community 58 - "human_web_demo.py"
Cohesion: 0.31
Nodes (7): _find_free_port(), _parse_vnd(), Human web evaluation demo orchestrator.  Runs the autonomous web-user flow: 1. R, Verify the fix using Playwright replay., Run all three personas against the demo application., run_persona_evaluation_demo(), _wait_for_health()

### Community 59 - "required"
Cohesion: 0.25
Nodes (8): evidence_refs, required, agent_name, agent_step_id, confidence, retryable, run_id, status

### Community 60 - "restore_fixture.py"
Cohesion: 0.46
Nodes (7): main(), Path, Fixture restoration script for the demo application.  Restores intentionally bug, restore_clean(), restore_coupon_buggy(), restore_quantity_buggy(), _write()

### Community 61 - "_resolve_api_key"
Cohesion: 0.36
Nodes (4): Resolve API key from env, checking provider-specific vars as fallback., _resolve_api_key(), Tests for API key resolution from provider-specific env vars., TestAPIKeyResolution

### Community 62 - "test_passing_checkout.py"
Cohesion: 0.29
Nodes (6): _parse_vnd(), patched_demo_server_url(), E2E test: passing checkout after patch.  This test patches the demo app's pricin, Apply the fix patch, then restore buggy state after test., The fixed checkout should show correct discount and total., test_passing_checkout_after_patch()

### Community 63 - "run_mvp_benchmark.py"
Cohesion: 0.43
Nodes (6): load_manifest(), main(), Any, MVP benchmark runner for multi-scenario defect detection and repair.  Runs the a, Run a single benchmark scenario and collect metrics., run_scenario()

### Community 64 - "browser_use_adapter.py"
Cohesion: 0.38
Nodes (5): _detect_browser_use_version(), _get_allowed_origins(), _get_env_bool(), browser-use adapter.  Wraps browser-use as a pinned Python dependency behind the, Detect installed browser-use version. Returns None if not installed.

### Community 65 - ".execute_journey"
Cohesion: 0.29
Nodes (5): _build_llm(), Any, Execute a journey using browser-use.          Creates a browser-use Agent with a, Build a persona-driven task prompt for browser-use.          The prompt guides t, Build an LLM instance from environment configuration.      Returns None if crede

### Community 66 - "test_browser_use_real.py"
Cohesion: 0.38
Nodes (6): _has_credentials(), Credentialed test: real browser-use execution.  Only runs when AUTOQA_LLM_API_KE, Execute a real browser-use session against the demo app.      This test requires, Verify that browser-use adapter records execution metadata., test_browser_use_real_session(), test_browser_use_records_execution_metadata()

### Community 67 - "web/src/app/page.tsx"
Cohesion: 0.47
Nodes (5): formatVnd(), HomePage(), RunEvent, RunStatus, trustBadge()

### Community 68 - "playwright"
Cohesion: 0.33
Nodes (5): graphify-mcp, npx, graphify, playwright, @playwright/mcp

### Community 69 - "enum"
Cohesion: 0.33
Nodes (6): HUMAN_REVIEW, status, enum, BLOCKED, FAILED, SUCCEEDED

### Community 70 - "ids.py"
Cohesion: 0.33
Nodes (5): new_id(), new_run_id(), ID generation utilities., Generate a new run ID with a prefix., Generate a new unique ID.

### Community 71 - "test_qoder_permissions.py"
Cohesion: 0.60
Nodes (5): _agent_tools(), test_fault_localizer_is_read_only(), test_patch_agent_has_mutation_tools(), test_repository_analyst_is_read_only(), test_verification_agent_no_edit_write()

### Community 72 - "conftest.py"
Cohesion: 0.47
Nodes (5): demo_server_url(), _find_free_port(), Shared pytest fixtures for AutoQA tests.  Provides a session-managed demo server, Start the demo Next.js app on a free port for the test session.      Restores th, _wait_for_health()

### Community 73 - "test_failing_checkout.py"
Cohesion: 0.40
Nodes (4): _parse_vnd(), E2E test: failing checkout before patch.  This test runs the Playwright journey, The buggy checkout should show wrong discount and total., test_failing_checkout_before_patch()

### Community 76 - "agent-result.schema.json"
Cohesion: 0.40
Nodes (4): additionalProperties, $schema, title, type

### Community 77 - "build_hero_journey"
Cohesion: 0.40
Nodes (4): build_hero_journey(), Journey, Typed journey for the hero demo checkout flow.  Defines the deterministic steps, Build the typed hero journey for the checkout coupon test.

### Community 79 - "confidence"
Cohesion: 0.50
Nodes (4): maximum, minimum, type, confidence

### Community 80 - "type"
Cohesion: 0.50
Nodes (4): stop_reason, type, null, string

### Community 81 - "hashing.py"
Cohesion: 0.50
Nodes (3): Hashing utilities for evidence integrity., Compute SHA-256 hex digest of the input., sha256_hex()

### Community 82 - "LocalizationSignalType"
Cohesion: 0.67
Nodes (3): LocalizationSignalType, Enum, str

### Community 88 - "duration_ms"
Cohesion: 0.67
Nodes (3): minimum, type, duration_ms

## Knowledge Gaps
- **202 isolated node(s):** `npx`, `@playwright/mcp`, `graphify-mcp`, `nextConfig`, `name` (+197 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **41 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CognitiveRouter` connect `CognitiveRouter` to `autoqa_cognitive/__init__.py`?**
  _High betweenness centrality (0.071) - this node is a cross-community bridge._
- **Why does `RoutingPolicy` connect `autoqa_cognitive/__init__.py` to `CognitiveRouter`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Why does `HumanWebDemo` connect `HumanWebDemo` to `LocalPatchAdapter`, `builder.py`, `ObservationSanitizer`, `BrowserUseAdapter`, `FaultLocalizer`, `default_demo_personas`, `autoqa_browser/__init__.py`, `ReplayCompiler`, `HumanWebDemoResult`, `persona_engine.py`, `autoqa_orchestrator/__init__.py`, `gen_id`, `human_web_demo.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `OpenHandsAdapter` (e.g. with `OpenHandsDiagnosisInput` and `OpenHandsDiagnosisOutput`) actually correct?**
  _`OpenHandsAdapter` has 12 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `HumanWebDemo` (e.g. with `ProductIntentGraphBuilder` and `JourneyPlanner`) actually correct?**
  _`HumanWebDemo` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 9 inferred relationships involving `PatchRequest` (e.g. with `HeroDemoOrchestrator` and `._run_impl()`) actually correct?**
  _`PatchRequest` has 9 INFERRED edges - model-reasoned connections that need verification._
- **Are the 2 inferred relationships involving `ReproductionResult` (e.g. with `.test_localizer_finds_cart_utils_with_quantity_keywords()` and `.test_localizer_finds_pricing_with_coupon_keywords()`) actually correct?**
  _`ReproductionResult` has 2 INFERRED edges - model-reasoned connections that need verification._