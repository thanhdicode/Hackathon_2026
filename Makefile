.PHONY: check-prerequisites bootstrap graph graph-update graph-query validate-foundation validate-foundation-local docs-check skills-check agents-check mcp-check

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
