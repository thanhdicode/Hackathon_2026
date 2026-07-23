# System Architecture

## Options considered

| Option | Prototype speed | Isolation | Debuggability | Cloud Run | Cost/complexity | Decision |
|---|---:|---:|---:|---:|---:|---|
| Modular monolith | High | Medium unless workers are isolated | High | High | Low | Base control plane |
| Service-oriented workers | Medium | High | Medium | High | Medium | Use only at execution boundaries |
| Fully event-driven distributed | Low | High | Low during hackathon | High | High | Defer until scale requires it |

## Selected architecture

Use a **modular monolith control plane** with durable run state and typed internal contracts. Browser, repository-build, patch, and verifier operations execute through isolated worker entry points that can run as local subprocesses during development and separate containers/Cloud Run Jobs later. This keeps the MVP debuggable without weakening the sandbox boundary.

## Component responsibilities

- **Control Plane/API:** workspace, run lifecycle, approvals, budgets, artifact references.
- **Orchestrator:** state machine, retries, escalation, independent verifier routing.
- **Product Modeler:** Product Intent Graph and business invariants.
- **Browser Adapter:** browser-use for discovery; Playwright for deterministic replay.
- **Evidence Bus:** normalized screenshot, DOM, AX, console, network, trace, and source references.
- **Repository Analyzer:** Graphify plus AST/source-map adapters.
- **Fault Localizer:** causal ranking from UI symptom to source candidates.
- **Patch Adapter:** OpenHands or constrained coding agent inside disposable sandbox.
- **Verifier:** rebuild, narrow/affected tests, replay, visual/behavior diff, security gate.
- **Memory:** accepted bug signatures, fixes, decisions, and failure learning.
- **Artifact Store:** immutable, redacted run artifacts.
- **Dashboard:** read-oriented operator UI and approval surface.

## System context

```mermaid
flowchart LR
  Owner[Workspace Owner] --> UI[AutoQA Dashboard/API]
  UI --> CP[Control Plane]
  CP --> Target[Authorized Target App]
  CP --> Repo[Authorized Repository]
  CP --> Models[Model Providers]
  CP --> Store[Artifact and Metadata Stores]
```

## Container view

```mermaid
flowchart TB
  Web[Next.js Dashboard] --> API[Python Control Plane]
  API --> DB[(Run Metadata DB)]
  API --> Artifacts[(Artifact Store)]
  API --> Queue[Task Queue]
  Queue --> Browser[Browser Worker]
  Queue --> Analyzer[Repository Analyzer]
  Queue --> Patch[Patch Sandbox Worker]
  Queue --> Verify[Independent Verifier Worker]
  Analyzer --> Graph[(Graphify Graph)]
  Browser --> Target[Staging App]
  Patch --> RepoCopy[Disposable Repo Copy]
  Verify --> Patched[Patched Build]
```

## Custom-IP component view

```mermaid
flowchart LR
  Intent[Product Intent Graph] --> Planner[Journey Planner]
  Planner --> Evidence[Evidence Normalizer]
  Evidence --> Localizer[Symptom-to-Source Localizer]
  Localizer --> Guard[Reproduce-Before-Patch Guard]
  Guard --> Gate[Patch Acceptance Gate]
  Gate --> Memory[Bug/Fix Memory]
  Runtime[Adaptive Cognitive Runtime] --> Planner
  Runtime --> Localizer
  Runtime --> Gate
```

## Full closed-loop sequence

```mermaid
sequenceDiagram
  participant O as Orchestrator
  participant B as Browser Explorer
  participant E as Evidence Bus
  participant R as Reproduction Agent
  participant L as Fault Localizer
  participant P as Patch Agent
  participant V as Independent Verifier
  O->>B: Execute persona journey
  B->>E: DOM/AX/screenshot/network/console
  E-->>O: Normalized symptom evidence
  O->>R: Create deterministic failing replay
  R-->>O: Reproduction artifact
  O->>L: Rank source candidates
  L-->>O: Candidates + causal paths + confidence
  O->>P: Patch approved scope in sandbox
  P-->>O: Diff + build evidence
  O->>V: Rebuild and replay independently
  V-->>O: Accept, reject, or human-review verdict
```

## Data flow and trust boundaries

```mermaid
flowchart LR
  subgraph Trusted_Control
    O[Orchestrator]
    G[Acceptance Gate]
    M[Metadata]
  end
  subgraph Untrusted_Web
    W[Website Content]
  end
  subgraph Untrusted_Code
    C[Repository and Package Scripts]
  end
  subgraph Sandboxed_Execution
    BW[Browser Worker]
    PW[Patch/Build Worker]
  end
  W --> BW --> O
  C --> PW --> O
  O --> G --> M
```

## Deployment

```mermaid
flowchart TB
  User --> CR[Cloud Run Control Plane]
  CR --> PG[(Managed PostgreSQL)]
  CR --> CS[(Cloud Storage)]
  CR --> Tasks[Task Queue]
  Tasks --> BR[Cloud Run Browser Worker]
  Tasks --> PR[Isolated Patch Job]
  Tasks --> VR[Verifier Job]
  Secret[Secret Manager] --> CR
  Secret --> BR
  Secret --> PR
```

## Error handling

All worker results use typed terminal states. Retries are bounded by failure class. Security blocks, repeated reproduction failure, low localization confidence, and regression detection stop automation and require human review.
