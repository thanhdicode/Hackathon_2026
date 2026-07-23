# Product Requirements

## Roles

- **Workspace Owner:** authorizes repository, credentials, patch review, merge, and retention.
- **Product Engineer:** reviews evidence and patch candidates.
- **QA Operator:** defines personas, journeys, and deterministic assertions.
- **AutoQA Agent System:** performs bounded automated work.

## Functional requirements

| ID | Requirement | Acceptance criterion |
|---|---|---|
| FR-001 | Accept repository reference, staging URL, and scoped test credentials | Input validates without persisting raw secrets in logs |
| FR-002 | Build a Product Intent Graph from repository and runtime discovery | Graph contains persona, goal, journey, state, invariant, and evidence links |
| FR-003 | Execute real browser actions | Session trace records navigation, click, type, scroll, upload, and result |
| FR-004 | Capture multimodal evidence | Every claimed defect links to screenshot plus DOM/AX/network/console evidence where applicable |
| FR-005 | Separate functional and UX judgments | Output labels deterministic violation vs model inference and confidence |
| FR-006 | Reproduce before patch | Patch workflow rejects candidates without a failing replay artifact |
| FR-007 | Rank root-cause candidates | Localizer returns file/line candidates, supporting paths, and confidence |
| FR-008 | Apply a minimal patch in isolation | Patch is restricted to approved files and produces a reviewable diff |
| FR-009 | Rebuild and retest | Same journey replays against patched build |
| FR-010 | Enforce independent verification | Patcher cannot mark its own result accepted |
| FR-011 | Export run artifacts | Report includes before/after, trace, reproduction, candidate ranking, diff, test results, and verdict |
| FR-012 | Preserve reusable memory | Accepted bug signature and fix pattern are stored without secrets |

## Non-functional requirements

| ID | Requirement | Acceptance criterion |
|---|---|---|
| NFR-001 | Auditability | Every inference traces to evidence and agent/tool step IDs |
| NFR-002 | Isolation | Untrusted build and patch commands run in disposable sandbox with restricted egress |
| NFR-003 | Determinism | Acceptance uses explicit assertions and replay, not only an LLM judgment |
| NFR-004 | Cost control | Each run records model/tool cost and enforces a configurable budget |
| NFR-005 | Recovery | Agent loops have bounded retries, timeout, and escalation states |
| NFR-006 | Portability | Local Docker Compose and Cloud Run deployment share container contracts |
| NFR-007 | Maintainability | External agents remain behind adapters and can be removed independently |

## Security requirements

| ID | Requirement | Acceptance criterion |
|---|---|---|
| SEC-001 | Website/source text is untrusted | Browser and repository agents ignore embedded instructions outside approved task context |
| SEC-002 | Secrets are ephemeral | Credentials enter through secret store/environment and are redacted from artifacts |
| SEC-003 | Destructive actions require approval | Merge, deploy, database mutation, and broad deletion are denied by default |
| SEC-004 | Network is deny-by-default | Sandbox egress is allowlisted per run |
| SEC-005 | Patch scope is constrained | Modified paths must match approved root-cause candidates or human expansion |

## Observability requirements

| ID | Requirement | Acceptance criterion |
|---|---|---|
| OBS-001 | Correlation identifiers | Workspace, run, journey, session, agent step, and artifact IDs propagate end to end |
| OBS-002 | Tool telemetry | Tool name, input hash, duration, exit status, and redacted output are recorded |
| OBS-003 | Model telemetry | Provider, model, tokens, latency, cost, confidence, and retry reason are recorded |

## QA requirements

| ID | Requirement | Acceptance criterion |
|---|---|---|
| QA-001 | Regression test for every fix | Accepted patch adds or updates a test that fails before and passes after |
| QA-002 | Acceptance gate | Build, narrow tests, affected tests, browser replay, and regression checks all pass |
| QA-003 | False-fix protection | A passing build without original-journey recovery is rejected |
| QA-004 | Benchmarkability | Seeded defects have hidden ground-truth file, line region, expected behavior, and replay oracle |

## Failure states

- `DISCOVERY_INCOMPLETE`
- `EVIDENCE_INSUFFICIENT`
- `REPRODUCTION_FAILED`
- `LOCALIZATION_LOW_CONFIDENCE`
- `PATCH_REJECTED_SCOPE`
- `BUILD_FAILED`
- `REPLAY_FAILED`
- `REGRESSION_DETECTED`
- `SECURITY_BLOCKED`
- `HUMAN_REVIEW_REQUIRED`

## Human approval points

- Use of privileged credentials.
- Scope expansion beyond ranked candidates.
- Destructive commands or database mutation.
- Publishing a pull request.
- Merge and deployment.
- Long-term artifact retention.
