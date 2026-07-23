# Foundation Audit

**Audit date:** 2026-07-23  
**Workspace:** `/mnt/data/autoqa-foundation`  
**Source prompt:** `docs/research/MASTER_PROMPT_SOURCE.md`

## Environment evidence

| Capability | Observed state | Decision |
|---|---|---|
| OS | Debian GNU/Linux 13, x86_64 | Supported for local foundation work |
| Git | 2.47.3 | Verified |
| Node.js | 22.16.0 | Verified; suitable for Qoder CLI and dashboard scaffolding |
| npm | 10.9.2 | Verified |
| pnpm | Missing | Bootstrap installs via Corepack when needed |
| Python | 3.13.5 | Verified; product floor remains Python 3.12+ |
| uv | 0.10.0 | Verified |
| Docker | Missing | External blocker for sandbox and browser worker validation |
| Qoder CLI | Missing | Bootstrap uses official `npm install -g @qoder-ai/qodercli`; login requires owner credentials |
| Graphify | Missing | Installation attempted with `uv tool install graphifyy`; internal package registry returned HTTP 503 |

## Official integration facts verified

- Qoder project Skills live at `.qoder/skills/{skill-name}/SKILL.md`; new CLI sessions load them, and `/skills reload` refreshes an active session.
- Qoder Custom Agents live at `.qoder/agents/<agentName>.md` and support independent tools, Skills, and MCP servers.
- Qoder project Rules live at `.qoder/rules`; official documentation states a 100,000-character total active-rule limit and recognizes `AGENTS.md` automatically.
- Qoder CLI binary is `qodercli`, not `qoder`. Official installation supports `npm install -g @qoder-ai/qodercli`.
- Qoder project MCP configuration may be committed as `.mcp.json`; MCP tools remain permission-controlled.
- Graphify installs from the PyPI package `graphifyy`, exposes the `graphify` CLI and `graphify-mcp` server, stores output in `graphify-out/`, and supports scoped graph queries.
- Graphify does not list Qoder among its confirmed auto-registration platforms in the reviewed official material; this project therefore uses a manually authored Qoder Skill plus MCP configuration instead of inventing a `--platform qoder` flag.

## Primary references

- Qoder Skills: https://docs.qoder.com/extensions/skills
- Qoder Custom Agents: https://docs.qoder.com/extensions/subagent
- Qoder Rules: https://docs.qoder.com/user-guide/rules
- Qoder CLI quick start: https://docs.qoder.com/en/cli/quick-start
- Qoder MCP: https://docs.qoder.com/en/cli/mcp-servers
- Graphify docs: https://graphify.com/docs
- Graphify CLI: https://graphify.com/docs/cli
- Graphify repository: https://github.com/safishamsi/graphify

## Integration classification

| Dependency | Method | Scope | Rationale |
|---|---|---|---|
| browser-use | Python adapter/package | Explorer only | Flexible discovery and multimodal action |
| OpenHands | SDK/service adapter | Diagnose/patch sandbox | Avoid embedding its full UI and enterprise surface |
| UXAgent | Method/schema reference | Persona and survey | Reimplement minimal schema; do not couple runtime |
| Playwright | Direct dependency | Deterministic replay and assertions | Stable test oracle |
| Stagehand | Optional adapter | Replay/caching only | Add only after browser-use vertical slice is stable |
| Skyvern | Excluded | None in MVP | Duplicate browser runtime and AGPL obligations |
| Graphify | CLI + MCP | Repository intelligence | Query graph instead of unrestricted grep for architecture work |

## Blockers

1. Docker is unavailable in this sandbox, so container isolation cannot be validated here.
2. Graphify installation is blocked by an internal package-registry 503 response; no graph output is fabricated.
3. Qoder CLI authentication requires the owner's Qoder account or personal access token and cannot be completed here.

The repository remains usable as a handoff foundation. Strict foundation completion requires resolving all three blockers on the owner's machine.
