# Foundation Rollback

- All foundation work is isolated on branch `foundation/bootstrap`.
- Before changing Qoder configuration, create a commit or copy `.qoder` and `.mcp.json`.
- Disable an MCP server with `qodercli mcp remove <name>` or temporarily move `.mcp.json` outside the project.
- Remove Graphify only after reviewing the installed command help; do not execute purge automatically.
- Never use `git reset --hard` or recursive deletion automatically. Prefer a new branch or a reviewed revert commit.
