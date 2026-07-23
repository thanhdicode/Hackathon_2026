from __future__ import annotations

import ast
import os
from pathlib import Path
from typing import Any

from autoqa_contracts.models import RepositoryTarget


class RepositoryAnalyzer:
    """Real repository analyzer using AST and file system inspection.

    Does not use Graphify (which is externally blocked).
    Falls back to AST, repository search, import relationships, and Git metadata.
    """

    async def analyze(self, target: RepositoryTarget) -> dict[str, object]:
        repo_path = Path(target.repository_url) if target.repository_url else Path.cwd()
        if not repo_path.exists():
            return {
                "repository_url": str(repo_path),
                "languages": [],
                "entrypoints": [],
                "test_command": "pytest",
                "build_command": "",
                "error": "repository path does not exist",
            }

        languages: list[str] = []
        entrypoints: list[str] = []
        file_count = 0
        py_files = 0
        ts_files = 0
        js_files = 0

        for root, dirs, files in os.walk(repo_path):
            dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "__pycache__", ".next", "dist", ".venv")]
            for f in files:
                file_count += 1
                ext = Path(f).suffix.lower()
                if ext == ".py":
                    py_files += 1
                    if "python" not in languages:
                        languages.append("python")
                elif ext in (".ts", ".tsx"):
                    ts_files += 1
                    if "typescript" not in languages:
                        languages.append("typescript")
                elif ext in (".js", ".jsx"):
                    js_files += 1
                    if "javascript" not in languages:
                        languages.append("javascript")

            for f in files:
                if f in ("main.py", "app.py", "index.ts", "index.tsx", "index.js"):
                    entrypoints.append(str(Path(root) / f))

        build_command = ""
        test_command = "pytest"

        pyproject = repo_path / "pyproject.toml"
        if pyproject.exists():
            build_command = "python -m build"

        package_json = repo_path / "package.json"
        if package_json.exists():
            import json
            try:
                pkg = json.loads(package_json.read_text(encoding="utf-8"))
                scripts = pkg.get("scripts", {})
                if "build" in scripts:
                    build_command = scripts["build"]
                if "test" in scripts:
                    test_command = scripts["test"]
            except Exception:
                pass

        return {
            "repository_url": str(repo_path),
            "languages": languages,
            "entrypoints": entrypoints[:10],
            "test_command": test_command,
            "build_command": build_command,
            "file_count": file_count,
            "py_files": py_files,
            "ts_files": ts_files,
            "js_files": js_files,
        }

    def analyze_python_imports(self, file_path: Path) -> list[str]:
        """Extract import statements from a Python file using AST."""
        try:
            tree = ast.parse(file_path.read_text(encoding="utf-8"))
            imports: list[str] = []
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        imports.append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    if node.module:
                        imports.append(node.module)
            return imports
        except Exception:
            return []


class FakeRepositoryAnalyzer:
    """Deprecated. Use RepositoryAnalyzer instead."""

    async def analyze(self, target: RepositoryTarget) -> dict[str, object]:
        return {
            "repository_url": target.repository_url,
            "languages": ["python"],
            "entrypoints": ["src"],
            "test_command": "pytest",
            "build_command": "python -m build",
        }
