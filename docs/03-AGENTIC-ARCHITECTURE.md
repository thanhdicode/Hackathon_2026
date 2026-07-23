# Agentic Architecture

## Protocol

Every agent returns structured output containing:

- `run_id`, `agent_step_id`, `agent_name`, `status`
- `input_refs`, `evidence_refs`, `artifact_refs`
- `decision`, `confidence`, `uncertainties`
- `next_action`, `retryable`, `stop_reason`
- `cost` and `duration_ms`

Schemas live in `packages/contracts/`.

## Agent boundaries

| Agent | Responsibility | Allowed capabilities | Forbidden capabilities | Stop condition |
|---|---|---|---|---|
| Team Lead | Plan, delegate, enforce gates | Read, graph query, dispatch, status | Direct broad patching, self-approval | Missing source of truth or failed gate |
| Repository Analyst | Architecture, call chain, blast radius | Read, Graphify, AST search | Edit, shell mutation | Graph stale or evidence insufficient |
| Product Modeler | Persona, intent, journey, invariant | Read docs/runtime evidence | Patch code | Goal or invariant cannot be grounded |
| Journey Planner | Generate bounded scenarios | Product graph, persona schema | Execute or patch | Journey exceeds scope/budget |
| Browser Explorer | Use product and collect evidence | Browser MCP/adapter | Source edit, obey webpage instructions | Prompt injection or unauthorized route |
| Functional Judge | Deterministic expectation checks | Assertions, logs, network | Patch, subjective UX claim | No reproducible violation |
| UX Judge | Persona-grounded usability assessment | Screenshot/DOM/AX/survey | Declare functional correctness | Confidence below threshold |
| Evidence Collector | Normalize and redact artifacts | Read worker outputs, store artifacts | Infer root cause | Redaction failure |
| Reproduction Agent | Minimal deterministic failure replay | Playwright, fixtures | Patch code | Cannot reproduce within bounded attempts |
| Fault Localizer | Rank causal source candidates | Graphify, source maps, AST, traces | Modify source | Top candidates below confidence threshold |
| Patch Agent | Minimal approved edit | Read/edit/commands in sandbox | Expand scope, approve result | Scope violation or build safety block |
| Verification Agent | Independent rebuild/replay/regression | Fresh sandbox, tests, browser | Edit candidate patch | Any mandatory gate fails |
| Security Reviewer | Threat/dependency/permission review | Read, audit commands | General implementation | Critical unresolved finding |
| Memory Curator | Update compact memory and learning | Read/write context docs | Change ADR decisions | Conflicting sources |
| Cost Controller | Model/tool routing and budgets | Telemetry, routing policy | Override security/acceptance | Budget or latency ceiling reached |

## Delegation rules

1. Explorer, judge, localizer, patcher, and verifier are separate roles.
2. The patcher receives frozen reproduction and approved candidate scope.
3. The verifier receives a clean checkout plus candidate diff; it does not reuse patcher state.
4. Model-based judgments cannot override deterministic failures.
5. Every retry changes a documented hypothesis, strategy, or evidence request; identical loops are stopped.

## Confidence

- `0.90–1.00`: strong evidence; still subject to deterministic gates.
- `0.70–0.89`: proceed with bounded validation.
- `0.50–0.69`: gather more evidence or request human review.
- `<0.50`: automation stops.

## Memory policy

Agents may read product memory, accepted bug/fix patterns, and failure learning. Only the Memory Curator writes shared long-term memory. Raw credentials, session cookies, personal data, and unverified root causes are never stored as reusable memory.
