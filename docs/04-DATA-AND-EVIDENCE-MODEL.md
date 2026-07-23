# Data and Evidence Model

## Evidence classes

1. **Raw evidence:** screenshot, DOM, accessibility snapshot, network/console events, command output, source file.
2. **Derived evidence:** normalized selector, timing span, source-map link, graph path, visual diff.
3. **Model inference:** persona hypothesis, UX judgment, root-cause ranking.
4. **Human assertion:** approved goal, allowed scope, expected business rule.
5. **Deterministic verification:** test result, replay assertion, build status, checksum.

Model inference never becomes deterministic evidence merely because multiple models agree.

## Core entities

| Entity | Key fields |
|---|---|
| Workspace | id, owner, retention, allowed repositories/domains |
| Repository | url, commit, branch, license, graph revision |
| ApplicationBuild | image/digest, environment, start command, health state |
| Persona | goals, constraints, expertise, accessibility needs |
| Journey | persona, goal, preconditions, steps, invariants, budget |
| JourneyStep | action, target, expected state, actual state, evidence refs |
| BrowserSession | browser version, viewport, auth scope, recording refs |
| Observation | timestamp, state hash, evidence refs, redaction state |
| BugHypothesis | symptom, severity, oracle class, confidence |
| Reproduction | deterministic script, fixture, failing assertion, checksum |
| RootCauseCandidate | file, symbol, line range, causal path, evidence, score |
| Patch | base commit, approved paths, diff, author agent, scope hash |
| VerificationResult | build, tests, replay, regression, security, verdict |
| MemoryItem | signature, verified fix pattern, provenance, expiry |
| AgentDecision | inputs, policy, alternatives, evidence, confidence |
| CostEvent | provider, model/tool, tokens, latency, currency amount |

## Lineage rules

- Every bug hypothesis references observations.
- Every reproduction references the hypothesis and frozen evidence set.
- Every source candidate references at least one runtime or graph path.
- Every patch references the reproduction and approved candidate set.
- Every acceptance verdict references a fresh build and independent replay.

## Storage rules

- Raw private artifacts are encrypted and retention-limited.
- Public benchmark artifacts use synthetic data only.
- Redacted metadata can outlive raw recordings.
- Evidence hashes make mutation visible.
