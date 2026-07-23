from __future__ import annotations

from autoqa_contracts.models import RepositoryTarget


class FakeRepositoryAnalyzer:
    async def analyze(self, target: RepositoryTarget) -> dict[str, object]:
        return {
            "repository_url": target.repository_url,
            "languages": ["python"],
            "entrypoints": ["src"],
            "test_command": "pytest",
            "build_command": "python -m build",
        }
