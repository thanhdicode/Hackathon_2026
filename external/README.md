# External reference repositories

This directory holds **shallow reference clones** of third-party repositories used for source intelligence and adapter development only.

- Do not commit the contents of subdirectories into the AutoQA Git history.
- Do not execute setup or installation scripts from these repositories automatically.
- Do not copy source code from these repositories into product packages.
- All runtime integration goes through AutoQA adapter interfaces.

Subdirectories:

- `browser-use/` — reference for browser agent/session lifecycle, tool registration, and observations.
- `openhands/` — reference for agent runtime, sandbox model, command execution, and resolver concepts.
- `uxagent/` — reference for persona, task scenario, questionnaire, and usability methodology.
- `stagehand/` — reference for deterministic `act`/`extract`/`observe`, caching, and replay.

The authoritative lock file is `external/REFERENCE_LOCK.json`.
