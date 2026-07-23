# 10 Agent Tool Boundaries

**Recommended Qoder rule type:** Always Apply  
**Apply when:** Agent delegation

- Grant least privilege; read-only agents must not receive Edit or Write.
- Explorer cannot patch, localizer cannot patch, patcher cannot self-verify, verifier cannot edit.
- MCP tools are allowed per agent, not globally trusted.
- Agent output must follow typed contracts and cite evidence references.
