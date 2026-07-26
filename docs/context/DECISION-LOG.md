# Decision Log

- **2026-07-23:** Selected AutoQA Closed-Loop Product Tester as the primary product direction.
- **2026-07-23:** Chose browser-use for exploration and Playwright for deterministic replay.
- **2026-07-23:** Chose a thin OpenHands adapter instead of embedding the full product.
- **2026-07-23:** Excluded Skyvern and deferred Stagehand in the MVP.
- **2026-07-23:** Chose modular monolith control plane plus isolated worker boundaries.
- **2026-07-23:** Made reproduce-before-patch and independent verification non-negotiable.
- **2026-07-23:** Added Graphify through manual Qoder Skill and MCP because direct Qoder auto-registration was not verified.
- **2026-07-23:** Recorded Docker, Qoder authentication, and Graphify installation as external blockers in the current sandbox.
- **2026-07-26:** Added `agentic-coding-workbench/` with OpenCode/OpenHands/Cline launchers and a free-LLM provider router (OpenRouter, Groq, Cerebras, Google AI Studio, GitHub Models, Mistral, Ollama) as a standalone, cloneable toolkit.
