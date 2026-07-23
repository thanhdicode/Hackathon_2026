# Risk register

| Risk | Probability | Impact | Detection signal | Mitigation | Contingency | Owner |
|---|---|---|---|---|---|---|
| Localizer not accurate enough | medium | high | low top-k scores | multi-signal ranking, Graphify fallback | human review | fault-localizer |
| Browser agent unstable | medium | high | flaky replays | Playwright deterministic layer | retry and escalation | browser-explorer |
| Website prompt injection | low | high | suspicious DOM/console | input redaction, sandbox | abort and report | security-reviewer |
| OpenHands integration too heavy | medium | medium | long cold start | constrained sandbox, optional fake agent | replace with subprocess adapter | patch-agent |
| Sandbox cold start | medium | medium | slow build times | pre-baked base images | warm pool | devops-agent |
| Cloud Run timeout | medium | high | function timeouts | split into jobs, explicit budgets | worker job retries | devops-agent |
| Token cost | high | medium | budget tracker alarms | cheap-model-first, strong model only for reasoning | request human | team-lead |
| False-positive UX judgment | medium | medium | inconsistent verdicts | persona threshold, evidence weighting | human override | ux-judge |
| Patch causes regression | medium | high | regression tests fail | independent verifier, replay tests | rollback | verification-agent |
| Graph becomes stale | low | medium | commit mismatch | CI freshness check, incremental update | fallback to AST/Git | repository-analyst |
| Qoder context too large | low | medium | token usage spikes | scoped Graphify queries, progressive disclosure | split context | team-lead |
| Demo internet failure | medium | high | network errors | recorded fallback, local fixtures | rehearse offline | hero-demo-readiness |
