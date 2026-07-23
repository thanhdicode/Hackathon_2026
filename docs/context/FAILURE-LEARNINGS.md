# Failure Learnings

## FL-001 — Graphify installation blocked

- **Symptom:** `uv tool install graphifyy` returned HTTP 503 from the sandbox package registry.
- **Root cause:** External/internal registry availability, not project configuration.
- **Bad approach:** Claiming Graphify is installed or generating synthetic graph artifacts.
- **Correct approach:** Record blocker, create verified bootstrap commands, and require strict validation on the owner machine.
- **Preventive rule:** Evidence before assertion.
- **Related test:** Foundation validator checks `graphify-out/STATUS.json` and requires real `graph.json` in strict mode.

## FL-002 — Git commit identity absent

- **Symptom:** Initial commit failed because user name/email were unset.
- **Root cause:** Fresh isolated repository in an ephemeral environment.
- **Correct approach:** Configure repository-local non-personal identity; never change global user configuration.
- **Preventive rule:** Bootstrap scripts inspect Git identity before committing.
