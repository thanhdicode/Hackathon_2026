# Agentic Coding Workbench

A ready-to-clone, self-contained workbench that bundles the best open-source coding agents and a router for the strongest free LLM APIs. It is built as an answer to:

> *“I want one open-source coding-agent setup and a source of strong, free AI APIs.”*

The repo you are in (`thanhdicode/Hackathon_2026`) is the AutoQA closed-loop QA platform. This directory (`agentic-coding-workbench`) is a standalone workbench you can copy out into its own repo if you prefer.

---

## 1. What is inside

- `agentbench` CLI (Node, zero runtime dependencies)
- Pre-configured free LLM providers: OpenRouter, Groq, Cerebras, Google AI Studio, GitHub Models, Mistral, Ollama
- Launchers & config generators for **OpenCode**, **OpenHands**, **Cline**
- Docker Compose for **OpenHands + Ollama**
- Kimi Code comparison and migration notes

---

## 2. Quick start

```bash
cd agentic-coding-workbench
npm install -g .
agentbench init       # creates .env and a copy of providers.json
```

Edit `.env` with the API keys you have, then:

```bash
agentbench list      # see all providers and agents
agentbench doctor    # test every configured API key
agentbench best      # pick the healthiest / fastest provider
```

One-shot chat through the best provider:

```bash
agentbench chat "Write a Python function that flattens a nested list"
```

Generate an agent config and launch:

```bash
agentbench config opencode openrouter
# then
agentbench launch opencode

agentbench launch openhands     # starts OpenHands on http://localhost:3000
agentbench launch ollama-stack  # starts Ollama + pulls a small model
```

---

## 3. Why this workbench exists

### 3.1 What is `MoonshotAI/kimi-code`?

[Kimi Code](https://github.com/MoonshotAI/kimi-code) is Moonshot AI’s terminal-native coding agent. It is **MIT-licensed** but tied to Moonshot AI models/Kimi auth for full use. Strengths: polished TUI, video input, ACP editor integration, MCP, subagents, lifecycle hooks. Weaknesses: not provider-agnostic out of the box, requires a Kimi/Open Platform key for best experience.

### 3.2 Best open-source coding agents (2026)

| Agent | License | Stars | Interface | Best for |
|-------|---------|-------|-----------|----------|
| **OpenCode** | MIT | ~170k | Terminal + Desktop + IDE | **Default open-source Claude Code alternative; 75+ providers** |
| **OpenHands** | MIT | ~76k | Web UI + CLI + Docker | Autonomous ticket/feature work, sandboxed |
| **Cline** | Apache-2.0 | ~62k | VS Code + CLI | Editor-native, plan/act split |
| **Aider** | Apache-2.0 | ~45k | Terminal | Git-native pair programming |
| **Goose** | Apache-2.0 | ~48k | Terminal + MCP | General agentic automation |
| **Continue** | Apache-2.0 | ~33k | IDE | Open-source Cursor alternative |
| **Kimi Code** | MIT | ~10k | Terminal + ACP | Kimi ecosystem, video, MCP |

**Our recommendation:**
- Start with **OpenCode** for everyday terminal coding (fastest community growth, provider-agnostic).
- Use **OpenHands** when you want to delegate a whole task/issue and let it run in a sandbox.
- Keep **Cline** if you prefer to stay inside VS Code.

### 3.3 Free / strong LLM APIs

| Provider | Free tier | RPM/RPD | Best models | Credit card |
|----------|-----------|---------|-------------|-------------|
| **OpenRouter** | Permanent | 20 / 50 day (1k after $10 top-up) | `quasar-alpha`, `gemma-3-27b-it:free`, `llama-4-scout:free` | No |
| **Groq** | Permanent | 30 / 1,000 day | `llama-3.3-70b`, `mixtral-8x7b`, `gemma2-9b-it` | No |
| **Cerebras** | Permanent | 30 / ~1M tokens/day | `llama-3.3-70b` | No |
| **Google AI Studio** | Permanent | 5–15 / 20–1,500 day | `gemini-1.5-flash`, `gemini-1.5-pro` | No |
| **GitHub Models** | Permanent | 15 / 150–1,000 day | `gpt-4o`, `claude-3.5-sonnet` | No |
| **Mistral** | Experiment | variable / ~1B tokens/mo | `codestral`, `mistral-small` | No |
| **Ollama** | Local | unlimited | `qwen3.6:8b`, `llama3.2:3b`, `codellama:7b` | N/A |

**Strategy:**
1. Sign up for **OpenRouter** (one key, many free models).
2. Add **Groq** for raw speed and **Cerebras** for high daily volume.
3. Add **Google AI Studio** for long-context tasks.
4. Run **Ollama** locally for sensitive code or offline work.

---

## 4. CLI reference

```
agentbench init                          Copy .env.example and providers.json
agentbench list                          Show the provider & agent matrix
agentbench doctor                        Test every configured API key
agentbench best [speed|longcontext|local] Pick the best available provider
agentbench chat "<prompt>"               One-shot chat via best provider
agentbench config <agent> [provider]     Generate config for opencode|openhands|cline
agentbench launch <agent> [provider]     Launch opencode|openhands|ollama-stack
agentbench help                          Show help
```

---

## 5. Install individual agents

### OpenCode

```bash
# macOS / Linux
brew install anomalyco/tap/opencode

# npm (all platforms)
npm install -g opencode-ai@latest

# Windows
scoop install opencode
```

### OpenHands (Docker)

```bash
docker pull docker.io/allhands/openhands:0.33
# or use this repo's compose:
agentbench launch openhands
```

### Ollama

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# https://ollama.com/download/windows
```

---

## 6. Running the bundled stack

```bash
# OpenHands + optional Ollama local model server
docker compose -f docker/docker-compose.yml --profile ollama up -d
```

OpenHands UI: http://localhost:3000  
Ollama API: http://localhost:11434

---

## 7. Extras

- `configs/providers.json` is the single source of truth for providers. Edit it to add paid keys or private endpoints.
- `agentbench` picks the first model in a provider's `freeModels` list for chat. Reorder that list to change the default.
- Agent configs are generated into the current working directory so you can keep per-project settings.

---

## 8. License

MIT. See `LICENSE`.
