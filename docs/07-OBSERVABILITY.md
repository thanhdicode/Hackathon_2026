# Observability

## Correlation model

`workspace_id → run_id → journey_id → browser_session_id → agent_step_id → tool_call_id → artifact_id`

## Required events

- Run state transitions and approval events.
- Agent input/output references and confidence.
- Tool name, redacted arguments, duration, exit code, retry cause.
- Model provider/name, tokens, latency, cost, route decision.
- Browser action timeline and state hashes.
- Evidence, patch, build, replay, and verdict lineage.

## Error taxonomy

`CONFIG`, `AUTH`, `SANDBOX`, `NETWORK`, `BROWSER`, `EVIDENCE`, `REPRODUCTION`, `LOCALIZATION`, `PATCH`, `BUILD`, `TEST`, `REGRESSION`, `SECURITY`, `BUDGET`, `MODEL`, `HUMAN_REVIEW`.

## Dashboard views

- Run overview and current gate.
- Live/recorded browser timeline.
- Evidence explorer.
- Causal source path.
- Patch and test diff.
- Cost/latency breakdown.
- Retry and failure explanation.
- Retention/redaction status.

## Retention

Private recordings default to seven days, redacted metadata to ninety days, accepted synthetic benchmark artifacts indefinitely, and credentials never persist. Workspace policy may shorten retention.
