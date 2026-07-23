# MCP Setup Runbook

## Configured servers

### Playwright

Purpose: authorized browser navigation, inspection, snapshots, tracing, and deterministic replay support. Command verified from Qoder official documentation:

```bash
qodercli mcp add playwright -- npx -y @playwright/mcp@latest
```

The committed `.mcp.json` uses the same stdio command. Browser actions remain approval/permission controlled.

### Graphify

Purpose: scoped repository graph queries for architecture, paths, neighbors, and fault localization. Graphify official documentation exposes the console server:

```bash
graphify-mcp graphify-out/graph.json
```

The server is unavailable until a real graph exists.

## Reload and verify

```bash
qodercli mcp list
# In an active Qoder CLI session:
/mcp reload
```

Verify Playwright can list tools without navigating. Verify Graphify can return graph statistics and a scoped query with file:line citations.

## Permissions

Copy `.qoder/settings.example.json` to `.qoder/settings.local.json` and refine allow/ask/deny lists locally. Do not auto-allow write-capable browser actions for every agent.

## Failure fallback

- Playwright unavailable: run local Playwright tests directly and declare the MCP limitation.
- Graphify unavailable: stop cross-module implementation in strict mode; direct AST/source search is allowed only with a declared limitation and human approval.
