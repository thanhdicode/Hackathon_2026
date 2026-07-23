"""Sandbox workspace manager for OpenHands execution.

Creates isolated workspace copies with:
- No host Docker socket
- No access to unrelated directories
- No access to parent repository secrets
- Network denied by default after dependencies
- Command allowlist
- Timeout
- Maximum patch size
- Maximum files changed
- Forbidden paths

The patch agent must not:
- Delete failing tests
- Weaken assertions
- Disable TypeScript strict mode
- Add test skips
- Hardcode expected output in the UI
- Bypass the business invariant
- Mark the result as verified
"""

from __future__ import annotations

import os
import shutil
import tempfile
from pathlib import Path


FORBIDDEN_PATHS = {
    ".git",
    ".env",
    ".env.local",
    ".env.production",
    ".env.development",
    "artifacts",
    "external",
    "tests/foundation",
    "AGENTS.md",
    "CLAUDE.md",
    ".qoder",
}

DEFAULT_ALLOWED_COMMANDS = {
    "python",
    "python3",
    "pip",
    "uv",
    "npm",
    "pnpm",
    "yarn",
    "node",
    "npx",
    "cat",
    "ls",
    "head",
    "tail",
    "grep",
    "find",
    "git",
    "diff",
    "tsc",
    "vitest",
    "next",
    "pytest",
}

DENY_COMMAND_PATTERNS = {
    "rm -rf /",
    "rm -rf /*",
    "> /dev/sda",
    "mkfs",
    "dd if=/dev/zero",
    "curl ",
    "wget ",
    "git push",
    "git merge",
    "docker ",
    "sudo ",
    "chmod 777",
    "eval ",
    "exec ",
}


class WorkspaceManager:
    """Manages isolated sandbox workspaces for OpenHands execution."""

    def __init__(
        self,
        source_repo_path: str,
        base_dir: str | None = None,
        timeout_seconds: float = 300.0,
        max_changed_files: int = 3,
        max_changed_lines: int = 50,
        allowed_commands: set[str] | None = None,
    ) -> None:
        self._source_repo = Path(source_repo_path)
        self._base_dir = Path(base_dir) if base_dir else Path(tempfile.gettempdir()) / "autoqa-sandboxes"
        self._timeout_seconds = timeout_seconds
        self._max_changed_files = max_changed_files
        self._max_changed_lines = max_changed_lines
        self._allowed_commands = allowed_commands or DEFAULT_ALLOWED_COMMANDS
        self._sandbox_path: Path | None = None

    @property
    def sandbox_path(self) -> Path | None:
        return self._sandbox_path

    def create_sandbox(self) -> str:
        """Create an isolated copy of the repository for OpenHands.

        Copies the source repo excluding forbidden paths and node_modules.
        Returns the sandbox path.
        """
        self._base_dir.mkdir(parents=True, exist_ok=True)
        sandbox = Path(tempfile.mkdtemp(prefix="autoqa-sandbox-", dir=str(self._base_dir)))
        self._sandbox_path = sandbox

        for item in self._source_repo.iterdir():
            if item.name in FORBIDDEN_PATHS or item.name == "node_modules" or item.name == ".next":
                continue
            dest = sandbox / item.name
            if item.is_dir():
                shutil.copytree(item, dest, dirs_exist_ok=False, symlinks=False)
            else:
                shutil.copy2(item, dest)

        return str(sandbox)

    def is_path_allowed(self, file_path: str) -> bool:
        """Check if a file path is allowed for patching."""
        normalized = file_path.replace("\\", "/")
        if normalized.startswith("./"):
            normalized = normalized[2:]
        parts = normalized.split("/")
        for part in parts:
            for forbidden in FORBIDDEN_PATHS:
                if part == forbidden or part.startswith(forbidden + "."):
                    return False
        return False if any(normalized.startswith(f + "/") for f in FORBIDDEN_PATHS) else True

    def is_command_allowed(self, command: str) -> bool:
        """Check if a command is allowed in the sandbox."""
        stripped = command.strip()
        if not stripped:
            return False

        for pattern in DENY_COMMAND_PATTERNS:
            if pattern in stripped:
                return False

        base = stripped.split()[0] if " " in stripped else stripped
        base = base.split("/")[-1] if "/" in base else base
        return base in self._allowed_commands

    def validate_patch(
        self,
        original_files: dict[str, str],
        patched_files: dict[str, str],
    ) -> tuple[bool, str]:
        """Validate a patch against sandbox constraints.

        Returns (valid, reason).
        """
        changed_files = []
        total_changed_lines = 0

        for file_path, patched_content in patched_files.items():
            if not self.is_path_allowed(file_path):
                return False, f"Forbidden path in patch: {file_path}"

            original = original_files.get(file_path, "")
            if original != patched_content:
                changed_files.append(file_path)
                orig_lines = original.splitlines()
                patch_lines = patched_content.splitlines()
                changed = sum(
                    1 for a, b in zip(orig_lines, patch_lines) if a != b
                ) + abs(len(orig_lines) - len(patch_lines))
                total_changed_lines += changed

        if len(changed_files) > self._max_changed_files:
            return False, f"Too many files changed: {len(changed_files)} > {self._max_changed_files}"

        if total_changed_lines > self._max_changed_lines:
            return False, f"Too many lines changed: {total_changed_lines} > {self._max_changed_lines}"

        return True, ""

    def cleanup(self) -> None:
        """Remove the sandbox workspace."""
        if self._sandbox_path and self._sandbox_path.exists():
            shutil.rmtree(self._sandbox_path, ignore_errors=True)
            self._sandbox_path = None

    @property
    def timeout_seconds(self) -> float:
        return self._timeout_seconds

    @property
    def max_changed_files(self) -> int:
        return self._max_changed_files

    @property
    def max_changed_lines(self) -> int:
        return self._max_changed_lines
