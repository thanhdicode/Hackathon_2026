.PHONY: check-prerequisites bootstrap graph graph-update graph-query validate-foundation validate-foundation-local docs-check skills-check agents-check mcp-check demo-install demo-start demo-test hero-demo hero-demo-reset hero-demo-report human-web-demo persona-evaluation-demo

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
