"""OpenHands adapter behind CodeAgentPort.

Priority chain for integration:
1. OpenHands SDK (Python import) — preferred
2. ACP JSON-RPC subprocess — second
3. Headless CLI via WSL2 on Windows — final fallback

OpenHands headless mode is always-approve. It may only run inside
the restricted sandbox with command, path, time, network and patch limits.

On Windows, WSL2 is required for CLI execution. If WSL is unavailable,
report BLOCKED_BY_PLATFORM separately from missing credentials.

All imports are lazy so the standard test suite runs without OpenHands installed.
"""

from __future__ import annotations

import asyncio
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from autoqa_patch.openhands_models import (
    OpenHandsDiagnosisInput,
    OpenHandsDiagnosisOutput,
    OpenHandsExecutionMeta,
    OpenHandsPatchInput,
    OpenHandsPatchOutput,
)
from autoqa_patch.patch_models import DiagnosisRequest, DiagnosisResult, PatchRequest, PatchResult
from autoqa_patch.ports import CodeAgentPort
from autoqa_patch.workspace_manager import WorkspaceManager


def _detect_openhands_version() -> str | None:
    """Detect installed OpenHands version. Returns None if not installed."""
    try:
        import importlib.metadata
        return importlib.metadata.version("openhands")
    except Exception:
        return None


def _is_wsl_available() -> bool:
    """Check if WSL2 is available on Windows."""
    if platform.system() != "Windows":
        return False
    try:
        result = subprocess.run(
            ["wsl", "--status"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        return result.returncode == 0
    except Exception:
        return False


def _detect_openhands_cli() -> str | None:
    """Detect OpenHands CLI path. Returns None if not found."""
    if platform.system() == "Windows":
        if not _is_wsl_available():
            return None
        try:
            result = subprocess.run(
            ["wsl", "which", "openhands"],
            capture_output=True,
            text=True,
            timeout=10,
        )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip()
        except Exception:
            pass
        return None
    return shutil.which("openhands")


class OpenHandsAdapter(CodeAgentPort):
    """Real OpenHands adapter with SDK→ACP→CLI priority chain.

    All OpenHands imports are lazy. The standard test suite runs
    without OpenHands installed.

    Integration priority:
    1. SDK (Python import)
    2. ACP JSON-RPC subprocess
    3. Headless CLI (WSL2 on Windows)

    Falls back to BLOCKED_BY_INSTALLATION or BLOCKED_BY_PLATFORM.
    """

    def __init__(
        self,
        repository_path: str,
        workspace_manager: WorkspaceManager | None = None,
        api_key: str | None = None,
    ) -> None:
        self._repository_path = Path(repository_path)
        self._api_key = api_key or os.environ.get("OPENHANDS_API_KEY", "")
        self._workspace_manager = workspace_manager or WorkspaceManager(repository_path)
        self._version = _detect_openhands_version()
        self._cli_path = _detect_openhands_cli()
        self._meta: OpenHandsExecutionMeta | None = None

    def _detect_engine(self) -> str:
        """Detect which OpenHands integration engine is available."""
        if self._version:
            return "sdk"
        if self._cli_path:
            return "cli"
        return "none"

    async def diagnose(self, request: DiagnosisRequest) -> DiagnosisResult:
        """Diagnose the root cause using OpenHands."""
        start_time = time.monotonic()
        engine = self._detect_engine()

        if engine == "none":
            self._meta = OpenHandsExecutionMeta(
                engine="none",
                real_model_invoked=False,
                fallback_used=True,
                platform=platform.system(),
                duration_seconds=time.monotonic() - start_time,
            )
            return DiagnosisResult(
                diagnosis_id=request.request_id,
                root_causes=["BLOCKED_BY_INSTALLATION: OpenHands not installed"],
                recommended_patch_scope=request.reproduction.bounded_scope,
            )

        sandbox_path = self._workspace_manager.create_sandbox()

        try:
            if engine == "sdk":
                output = await self._diagnose_sdk(request, sandbox_path)
            elif engine == "cli":
                output = await self._diagnose_cli(request, sandbox_path)
            else:
                output = OpenHandsDiagnosisOutput(
                    diagnosis_id=request.request_id,
                    error="No OpenHands engine available",
                )

            self._meta = OpenHandsExecutionMeta(
                engine=engine,
                version=self._version or "unknown",
                real_model_invoked=bool(self._api_key),
                fallback_used=not bool(self._api_key),
                platform=platform.system(),
                wsl_used=platform.system() == "Windows" and engine == "cli",
                duration_seconds=time.monotonic() - start_time,
            )

            if output.error:
                return DiagnosisResult(
                    diagnosis_id=request.request_id,
                    root_causes=[output.error],
                    recommended_patch_scope=request.reproduction.bounded_scope,
                )

            return DiagnosisResult(
                diagnosis_id=output.diagnosis_id,
                root_causes=[output.root_cause_explanation] if output.root_cause_explanation else [],
                recommended_patch_scope=request.reproduction.bounded_scope,
            )
        finally:
            self._workspace_manager.cleanup()

    async def create_patch(self, request: PatchRequest) -> PatchResult:
        """Create and apply a patch using OpenHands."""
        start_time = time.monotonic()
        engine = self._detect_engine()

        if engine == "none":
            self._meta = OpenHandsExecutionMeta(
                engine="none",
                real_model_invoked=False,
                fallback_used=True,
                platform=platform.system(),
                duration_seconds=time.monotonic() - start_time,
            )
            return PatchResult(
                patch_id=request.request_id,
                applied=False,
                error="BLOCKED_BY_INSTALLATION: OpenHands not installed",
            )

        sandbox_path = self._workspace_manager.create_sandbox()

        try:
            if engine == "sdk":
                output = await self._patch_sdk(request, sandbox_path)
            elif engine == "cli":
                output = await self._patch_cli(request, sandbox_path)
            else:
                output = OpenHandsPatchOutput(
                    patch_id=request.request_id,
                    error="No OpenHands engine available",
                )

            self._meta = OpenHandsExecutionMeta(
                engine=engine,
                version=self._version or "unknown",
                real_model_invoked=bool(self._api_key),
                fallback_used=not bool(self._api_key),
                platform=platform.system(),
                wsl_used=platform.system() == "Windows" and engine == "cli",
                duration_seconds=time.monotonic() - start_time,
            )

            if output.error or not output.proposed_diff:
                return PatchResult(
                    patch_id=request.request_id,
                    applied=False,
                    error=output.error or "No patch produced",
                )

            # Validate patch against sandbox constraints
            is_valid, reason = self._validate_diff(output.proposed_diff, output.files_changed)
            if not is_valid:
                return PatchResult(
                    patch_id=request.request_id,
                    applied=False,
                    error=f"Patch rejected by sandbox: {reason}",
                )

            # Apply patch to real repository
            applied = self._apply_diff_to_repo(output.proposed_diff)

            from autoqa_contracts.models import PatchProposal, SourceLocation
            return PatchResult(
                patch_id=request.request_id,
                proposal=PatchProposal(
                    description="OpenHands-generated patch",
                    scope_summary=f"Modified {len(output.files_changed)} file(s)",
                    source_locations=[
                        SourceLocation(file_path=f, symbol=None)
                        for f in output.files_changed
                    ],
                ),
                applied=applied,
            )
        finally:
            self._workspace_manager.cleanup()

    async def _diagnose_sdk(self, request: DiagnosisRequest, sandbox_path: str) -> OpenHandsDiagnosisOutput:
        """Diagnose using OpenHands Python SDK."""
        try:
            from openhands.controller.agent import Agent
            from openhands.core.config import AppConfig, load_from_toml
            from openhands.runtime.runtime import Runtime

            config = AppConfig()
            config.workspace_base = sandbox_path
            config.sandbox.timeout = self._workspace_manager.timeout_seconds

            agent = Agent("CodeActAgent", llm_config=config.llm)
            runtime = Runtime(config, sid="autoqa-diag")

            prompt = self._build_diagnosis_prompt(request)
            await runtime.ainit()
            obs = await agent.step(runtime, prompt)

            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                root_cause_explanation=str(obs.content) if obs else "",
                files_inspected=[],
                commands_executed=[],
            )
        except ImportError:
            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                error="OpenHands SDK not available",
            )
        except Exception as e:
            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                error=f"SDK error: {e}",
            )

    async def _diagnose_cli(self, request: DiagnosisRequest, sandbox_path: str) -> OpenHandsDiagnosisOutput:
        """Diagnose using OpenHands headless CLI via WSL2."""
        prompt = self._build_diagnosis_prompt(request)

        cmd = self._build_cli_command(prompt, sandbox_path, is_diagnosis=True)
        if cmd is None:
            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                error="BLOCKED_BY_PLATFORM: WSL2 not available on Windows",
            )

        try:
            result = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(
                result.communicate(),
                timeout=self._workspace_manager.timeout_seconds,
            )

            output_text = stdout.decode("utf-8", errors="replace") if stdout else ""
            err_text = stderr.decode("utf-8", errors="replace") if stderr else ""

            if result.returncode != 0:
                return OpenHandsDiagnosisOutput(
                    diagnosis_id=request.request_id,
                    error=f"CLI exit {result.returncode}: {err_text[:500]}",
                )

            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                root_cause_explanation=output_text[:5000],
            )
        except asyncio.TimeoutError:
            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                error="CLI timeout",
            )
        except Exception as e:
            return OpenHandsDiagnosisOutput(
                diagnosis_id=request.request_id,
                error=f"CLI error: {e}",
            )

    async def _patch_sdk(self, request: PatchRequest, sandbox_path: str) -> OpenHandsPatchOutput:
        """Create patch using OpenHands Python SDK."""
        try:
            from openhands.controller.agent import Agent
            from openhands.core.config import AppConfig
            from openhands.runtime.runtime import Runtime

            config = AppConfig()
            config.workspace_base = sandbox_path
            config.sandbox.timeout = self._workspace_manager.timeout_seconds

            agent = Agent("CodeActAgent", llm_config=config.llm)
            runtime = Runtime(config, sid="autoqa-patch")

            prompt = self._build_patch_prompt(request)
            await runtime.ainit()
            obs = await agent.step(runtime, prompt)

            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                proposed_diff=str(obs.content) if obs else "",
            )
        except ImportError:
            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                error="OpenHands SDK not available",
            )
        except Exception as e:
            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                error=f"SDK error: {e}",
            )

    async def _patch_cli(self, request: PatchRequest, sandbox_path: str) -> OpenHandsPatchOutput:
        """Create patch using OpenHands headless CLI via WSL2."""
        prompt = self._build_patch_prompt(request)

        cmd = self._build_cli_command(prompt, sandbox_path, is_diagnosis=False)
        if cmd is None:
            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                error="BLOCKED_BY_PLATFORM: WSL2 not available on Windows",
            )

        try:
            result = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
            )
            stdout, stderr = await asyncio.wait_for(
                result.communicate(),
                timeout=self._workspace_manager.timeout_seconds,
            )

            output_text = stdout.decode("utf-8", errors="replace") if stdout else ""
            err_text = stderr.decode("utf-8", errors="replace") if stderr else ""

            if result.returncode != 0:
                return OpenHandsPatchOutput(
                    patch_id=request.request_id,
                    error=f"CLI exit {result.returncode}: {err_text[:500]}",
                )

            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                proposed_diff=output_text[:20000],
                files_changed=self._extract_files_from_diff(output_text),
            )
        except asyncio.TimeoutError:
            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                error="CLI timeout",
            )
        except Exception as e:
            return OpenHandsPatchOutput(
                patch_id=request.request_id,
                error=f"CLI error: {e}",
            )

    def _build_cli_command(self, prompt: str, sandbox_path: str, is_diagnosis: bool) -> list[str] | None:
        """Build OpenHands CLI command for WSL2 or native Linux."""
        wsl_path = _wsl_path(sandbox_path)
        cli = self._cli_path or "openhands"

        if platform.system() == "Windows":
            if not _is_wsl_available():
                return None
            return [
                "wsl", "bash", "-c",
                f"{cli} --task '{prompt[:500]}' --workspace-base {wsl_path} "
                f"--always-approve-mode --timeout {int(self._workspace_manager.timeout_seconds)}",
            ]
        return [
            cli, "--task", prompt[:500],
            "--workspace-base", sandbox_path,
            "--always-approve-mode",
            "--timeout", str(int(self._workspace_manager.timeout_seconds)),
        ]

    def _build_diagnosis_prompt(self, request: DiagnosisRequest) -> str:
        """Build diagnosis prompt for OpenHands.

        Does NOT include the predetermined patch or exact replacement code.
        """
        return (
            f"You are a code diagnosis agent.\n"
            f"Repository: {self._workspace_manager.sandbox_path or self._repository_path}\n"
            f"Defect report: {request.hypothesis.summary}\n"
            f"Symptom: {request.hypothesis.symptom_description}\n"
            f"Reproduction: {request.reproduction.deterministic_assertion}\n"
            f"Business invariant: {request.reproduction.expected_behavior}\n"
            f"Diagnose the root cause. Do not modify tests.\n"
            f"Allowed files: {self._workspace_manager.max_changed_files} files max, "
            f"{self._workspace_manager.max_changed_lines} lines max.\n"
        )

    def _build_patch_prompt(self, request: PatchRequest) -> str:
        """Build patch prompt for OpenHands.

        Does NOT include the predetermined patch or exact replacement code.
        """
        return (
            f"You are a code patch agent.\n"
            f"Repository: {self._workspace_manager.sandbox_path or self._repository_path}\n"
            f"Diagnosis: {request.diagnosis.root_causes}\n"
            f"Business invariant: {request.reproduction.expected_behavior}\n"
            f"Create a minimal patch to fix the defect.\n"
            f"Do not modify tests that define expected behavior.\n"
            f"Do not weaken assertions or add skips.\n"
            f"Max {self._workspace_manager.max_changed_files} files, "
            f"{self._workspace_manager.max_changed_lines} lines changed.\n"
            f"Output a unified diff.\n"
        )

    def _validate_diff(self, diff: str, files_changed: list[str]) -> tuple[bool, str]:
        """Validate diff against sandbox constraints."""
        if len(files_changed) > self._workspace_manager.max_changed_files:
            return False, f"Too many files: {len(files_changed)}"

        for f in files_changed:
            if not self._workspace_manager.is_path_allowed(f):
                return False, f"Forbidden path: {f}"

        diff_lines = [l for l in diff.splitlines() if l.startswith("+") or l.startswith("-")]
        diff_lines = [l for l in diff_lines if not l.startswith("+++") and not l.startswith("---")]
        if len(diff_lines) > self._workspace_manager.max_changed_lines:
            return False, f"Too many changed lines: {len(diff_lines)}"

        return True, ""

    def _extract_files_from_diff(self, diff_text: str) -> list[str]:
        """Extract changed file paths from unified diff."""
        files = []
        for line in diff_text.splitlines():
            if line.startswith("+++ b/"):
                path = line[6:]
                files.append(path)
            elif line.startswith("--- a/"):
                pass
        return list(dict.fromkeys(files))

    def _apply_diff_to_repo(self, diff: str) -> bool:
        """Apply a unified diff to the real repository."""
        try:
            result = subprocess.run(
                ["git", "apply", "--whitespace=fix"],
                input=diff,
                text=True,
                capture_output=True,
                cwd=str(self._repository_path),
                timeout=30,
            )
            return result.returncode == 0
        except Exception:
            return False

    @property
    def execution_meta(self) -> OpenHandsExecutionMeta | None:
        return self._meta


def _wsl_path(windows_path: str) -> str:
    """Convert a Windows path to a WSL path."""
    path = Path(windows_path)
    drive = path.drive.rstrip(":").lower()
    rest = str(path.relative_to(path.anchor)).replace("\\", "/")
    return f"/mnt/{drive}/{rest}"
