# Model Provider Setup Runbook

This runbook documents how to configure the LLM providers used by AutoQA's real agents. It reflects the actual packages and CLI versions installed in this repository.

---

## Supported model providers

AutoQA supports the same providers that browser-use and OpenHands support through their respective SDKs/LiteLLM:

- **Google / Gemini** — `gemini-2.0-flash`, `gemini-1.5-pro`, etc.
- **OpenAI** — `gpt-4o`, `gpt-4o-mini`, etc.
- **Anthropic** — `claude-3-5-sonnet`, `claude-3-opus`, etc.
- **OpenAI-compatible endpoints** (Qwen, vLLM, LM Studio, etc.) via `LLM_BASE_URL`.

---

## Browser-use credential model

Browser-use is installed in an isolated Python 3.12 environment at `.venv-browser-use`. It uses the variables in `.env.example` under the `# Browser-use autonomous agent configuration` section.

### Required variables

| Variable | Purpose | Example |
|---|---|---|
| `AUTOQA_LLM_PROVIDER` | Provider name: `google`, `openai`, `anthropic` | `google` |
| `AUTOQA_LLM_MODEL` | Model name | `gemini-2.0-flash` |
| `AUTOQA_LLM_API_KEY` | Primary API key (preferred) | `your-key` |
| `AUTOQA_LLM_BASE_URL` | Optional base URL for OpenAI-compatible endpoints | `http://localhost:8080/v1` |
| `AUTOQA_ALLOWED_ORIGINS` | Comma-separated origins the browser may visit | `http://localhost:3111` |

### Provider-specific fallbacks

If `AUTOQA_LLM_API_KEY` is empty, the adapter falls back to provider-specific keys:

- `AUTOQA_LLM_PROVIDER=google` → `GEMINI_API_KEY`
- `AUTOQA_LLM_PROVIDER=openai` → `OPENAI_API_KEY`
- `AUTOQA_LLM_PROVIDER=anthropic` → `ANTHROPIC_API_KEY`

### Installation recap

```powershell
uv venv .venv-browser-use --python 3.12
uv pip install --python .venv-browser-use browser-use
.venv-browser-use\Scripts\browser-use.exe install
.venv-browser-use\Scripts\browser-use.exe doctor
```

Detected version in this environment: **browser-use 0.13.6**.

---

## OpenHands credential model

OpenHands is installed with `uv tool install openhands --python 3.12`. On Windows the CLI must be executed through **WSL2**.

### Important: `OPENHANDS_API_KEY` is not sufficient

The installed OpenHands CLI does **not** use `OPENHANDS_API_KEY` by default. It reads the variables below only when `--override-with-envs` is passed, or it uses a config written by `openhands login` for OpenHands Cloud.

### Required variables for local CLI execution

| Variable | Purpose | Example |
|---|---|---|
| `LLM_API_KEY` | API key for the selected model | `your-key` |
| `LLM_MODEL` | Model name in LiteLLM format | `gemini/gemini-2.0-flash` |
| `LLM_BASE_URL` | Optional base URL for OpenAI-compatible endpoints | `http://localhost:8080/v1` |
| `OPENHANDS_SUPPRESS_BANNER` | Optional: suppress startup banner | `1` |

### WSL2 usage

```powershell
# Verify WSL2 path
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands --version'
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands acp --help'

# Example headless task with env override (do not run paid tasks during preflight)
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin LLM_API_KEY=$env:LLM_API_KEY LLM_MODEL=$env:LLM_MODEL openhands --headless --yolo --override-with-envs -t "Fix bug"'
```

### OpenHands Cloud alternative

```powershell
wsl bash -lc 'PATH=/root/.local/bin:/usr/bin:/bin openhands login'
```

Cloud mode requires `openhands login` and uses `--cloud` / `--cloud-url` flags.

---

## Graphify

Graphify (`graphifyy` package, `graphify` CLI) is installed as a uv tool and does not require paid model calls for code-only graph extraction.

| Variable | Purpose |
|---|---|
| `GRAPHIFY_API_KEY` | Only required for shared HTTP / semantic LLM extraction |

```powershell
# Code-only graph extraction (no paid calls)
graphify extract . --code-only
graphify cluster-only .
```

---

## Validation

Run the preflight command to check all model-provider-related statuses without making paid model calls:

```powershell
make credentialed-preflight
```
