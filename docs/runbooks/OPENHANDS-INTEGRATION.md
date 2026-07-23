# OpenHands Integration Runbook

This runbook describes how AutoQA integrates with OpenHands and reflects the actual `openhands` CLI installed in this repository.

---

## Package and installation

- **PyPI package:** `openhands` (do **not** install `openhands-ai`)
- **Install command:** `uv tool install openhands --python 3.12`
- **CLI name:** `openhands`
- **Installed version in this environment:** `openhands 1.16.0` (OpenHands SDK 1.21.0)
- **On Windows:** execute the CLI through **WSL2**. Native Windows CLI support is **not** documented or assumed.

### Installing in WSL2 (Windows)

If `uv` is not already present in WSL2, install it first:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv tool install openhands --python 3.12
```

Then verify:

```powershell
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --version'
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --help'
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands acp --help'
```

The WSL PATH may not include the uv tool bin directory by default, so `PATH=/root/.local/bin:/usr/bin:/bin` is set explicitly in these examples.

---

## LLM provider configuration

### Do not rely on `OPENHANDS_API_KEY` alone

The installed `openhands` CLI ignores environment variables by default. To use environment-based LLM credentials, pass `--override-with-envs`.

### Environment variables read with `--override-with-envs`

| Variable | Required | Purpose |
|---|---|---|
| `LLM_API_KEY` | Yes | API key for the selected model |
| `LLM_MODEL` | Yes | Model name in LiteLLM/ OpenHands format |
| `LLM_BASE_URL` | No | Custom base URL for OpenAI-compatible endpoints |
| `OPENHANDS_SUPPRESS_BANNER` | No | Suppress startup banner |

### Example local headless invocation

```powershell
$env:LLM_API_KEY="your-key"
$env:LLM_MODEL="gemini/gemini-2.0-flash"
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --headless --yolo --override-with-envs -t "Diagnose the pricing bug"'
```

### OpenHands Cloud

For cloud workspaces, authenticate first:

```powershell
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands login'
```

Then run with `--cloud`:

```powershell
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --cloud -t "Fix bug"'
```

`OPENHANDS_API_KEY` alone is not sufficient for either local CLI or cloud execution.

---

## ACP (Agent Client Protocol) server

The same installation exposes `openhands-acp` and the `openhands acp` subcommand.

```powershell
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands acp --help'
```

ACP mode can be used for JSON-RPC integration with the AutoQA patch worker.

---

## AutoQA adapter notes

- `services/patch-worker/src/autoqa_patch/openhands_adapter.py` implements `CodeAgentPort`.
- The adapter prefers the OpenHands Python SDK, then ACP, then WSL2 CLI.
- On Windows it routes the CLI through `wsl` and requires WSL2 to be available.
- Real model invocation is tracked in `OpenHandsExecutionMeta` using the actual LLM credentials (`LLM_API_KEY`), not a legacy single key.

---

## Verification

Run the preflight command to verify OpenHands installation and LLM configuration without making paid model calls:

```powershell
make credentialed-preflight
```
