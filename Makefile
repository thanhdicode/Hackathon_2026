.PHONY: check-prerequisites bootstrap graph graph-update graph-query validate-foundation validate-foundation-local docs-check skills-check agents-check mcp-check demo-install demo-start demo-test hero-demo hero-demo-reset hero-demo-report human-web-demo persona-evaluation-demo final-demo final-demo-fallback final-demo-credentialed mvp-benchmark credentialed-tests credentialed-preflight

check-prerequisites:
	./scripts/bootstrap/check-prerequisites.sh

bootstrap:
	./scripts/bootstrap/install-tools.sh --all
	./scripts/bootstrap/setup-qoder.sh
	./scripts/bootstrap/setup-graphify.sh

graph:
	./scripts/graph/build.sh

graph-update:
	./scripts/graph/update.sh

graph-query:
	@test -n "$(Q)" || (echo 'Usage: make graph-query Q="question"' && exit 2)
	./scripts/graph/query.sh "$(Q)"

PYTHON := python

validate-foundation:
	$(PYTHON) tests/foundation/validate_foundation.py

validate-foundation-local:
	$(PYTHON) tests/foundation/validate_foundation.py --allow-external-blockers

docs-check:
	$(PYTHON) tests/foundation/validate_foundation.py --allow-external-blockers --only-docs

skills-check:
	$(PYTHON) tests/foundation/validate_foundation.py --allow-external-blockers --only-skills

agents-check:
	$(PYTHON) tests/foundation/validate_foundation.py --allow-external-blockers --only-agents

mcp-check:
	$(PYTHON) tests/foundation/validate_foundation.py --allow-external-blockers --only-mcp

demo-install:
	cd fixtures/demo-app && pnpm install

demo-start:
	cd fixtures/demo-app && pnpm dev

demo-test:
	cd fixtures/demo-app && npx vitest run

hero-demo:
	$(PYTHON) -m autoqa_orchestrator.hero_demo --approve-patch --approve-local-apply

hero-demo-reset:
	$(PYTHON) scripts/restore_fixture.py buggy

hero-demo-report:
	@echo "Hero demo report — check artifacts/runs/ for latest run"
	@ls -t artifacts/runs/ 2>/dev/null | head -1 | xargs -I{} cat artifacts/runs/{}/manifest.json 2>/dev/null || echo "No runs found"

human-web-demo:
	$(PYTHON) -m autoqa_orchestrator.human_web_demo --approve-patch

persona-evaluation-demo:
	$(PYTHON) -c "from autoqa_orchestrator.human_web_demo import run_persona_evaluation_demo; import json; print(json.dumps(run_persona_evaluation_demo(), indent=2))"

final-demo-fallback:
	$(PYTHON) scripts/restore_fixture.py $(SCENARIO)
	$(PYTHON) -m autoqa_orchestrator.human_web_demo --approve-patch --scenario $(SCENARIO) --mode fallback

final-demo-credentialed:
	$(PYTHON) scripts/restore_fixture.py $(SCENARIO)
	$(PYTHON) -m autoqa_orchestrator.human_web_demo --approve-patch --scenario $(SCENARIO) --mode credentialed

final-demo:
ifeq ($(AUTOQA_LLM_API_KEY)$(GEMINI_API_KEY)$(OPENAI_API_KEY)$(ANTHROPIC_API_KEY),)
	@echo "No API keys detected — using fallback mode"
	$(MAKE) final-demo-fallback SCENARIO=$(SCENARIO)
else
	@echo "API keys detected — using credentialed mode"
	$(MAKE) final-demo-credentialed SCENARIO=$(SCENARIO)
endif

mvp-benchmark:
	$(PYTHON) scripts/run_mvp_benchmark.py --mode $(MODE)

credentialed-tests:
	$(PYTHON) -m pytest tests/credentialed/ -v --tb=short

credentialed-preflight:
	$(PYTHON) scripts/credentialed_preflight.py
