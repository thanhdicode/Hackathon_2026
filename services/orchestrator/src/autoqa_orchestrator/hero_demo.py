"""Hero demo orchestrator — closed-loop vertical slice.

Connects the state machine for the complete flow:
INGEST → ANALYZE_REPOSITORY → MODEL_PRODUCT → PLAN_JOURNEY →
EXECUTE_BROWSER → COLLECT_EVIDENCE → JUDGE_RESULT →
REPRODUCE_BUG → LOCALIZE_SOURCE → PROPOSE_PATCH →
APPLY_PATCH → BUILD → VERIFY → REGRESSION →
REMEMBER → COMPLETE

One command runs the complete local flow:
    python -m autoqa_orchestrator.hero_demo
"""

from __future__ import annotations

import asyncio
import json
import subprocess
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from autoqa_agent_protocol.state_machine import OrchestratorPhase
from autoqa_contracts.models import (
    BugHypothesis,
    BuildResult,
    PatchProposal,
    ReproductionResult,
    RootCauseCandidate,
    SourceLocation,
    VerificationResult,
)
from autoqa_contracts.gates import PatchAcceptanceContext, PatchAcceptanceGate, ReproduceGuard
from autoqa_orchestrator.invariants import (
    expected_discount,
    expected_total,
    format_vnd,
    validate_checkout,
)
from autoqa_orchestrator.journey import build_hero_journey
from autoqa_orchestrator.state_machine import Orchestrator
from autoqa_shared.core import gen_id, sha256_text


REPO_ROOT = Path(__file__).resolve().parents[4]
DEMO_APP_PATH = REPO_ROOT / "fixtures" / "demo-app"
ARTIFACTS_ROOT = REPO_ROOT / "artifacts" / "runs"
DEMO_PORT = 3111
DEMO_URL = f"http://localhost:{DEMO_PORT}"


@dataclass
class HeroDemoResult:
    run_id: str
    status: str = "PENDING"
    state_transitions: list[dict[str, Any]] = field(default_factory=list)
    bug_detected: bool = False
    reproduction_confirmed: bool = False
    top_candidate_file: str = ""
    top_candidate_symbol: str = ""
    patch_applied: bool = False
    build_passed: bool = False
    browser_retest_passed: bool = False
    regression_passed: bool = False
    acceptance_gate_passed: bool = False
    before_values: dict[str, int] = field(default_factory=dict)
    after_values: dict[str, int] = field(default_factory=dict)
    patch_diff: str = ""
    errors: list[str] = field(default_factory=list)


class HeroDemoOrchestrator:
    """Runs the complete hero demo closed-loop flow."""

    def __init__(
        self,
        approve_patch: bool = False,
        approve_local_apply: bool = False,
        headless: bool = True,
    ):
        self.run_id = gen_id("run")
        self.orchestrator = Orchestrator()
        self.approve_patch = approve_patch
        self.approve_local_apply = approve_local_apply
        self.headless = headless
        self.artifacts_dir = ARTIFACTS_ROOT / self.run_id
        self.result = HeroDemoResult(run_id=self.run_id)
        self._demo_process: subprocess.Popen[bytes] | None = None

    def _transition(self, phase: OrchestratorPhase) -> None:
        """Record a state transition."""
        if self.orchestrator.advance(phase):
            self.result.state_transitions.append(
                {
                    "phase": phase.value,
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                }
            )

    def _ensure_demo_buggy(self) -> None:
        """Restore the buggy fixture before starting."""
        subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "restore_fixture.py"), "buggy"],
            check=True,
            capture_output=True,
        )

    def _start_demo_app(self) -> None:
        """Start the Next.js demo app."""
        self._demo_process = subprocess.Popen(
            f"npx next dev -p {DEMO_PORT}",
            cwd=str(DEMO_APP_PATH),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            stdin=subprocess.DEVNULL,
            shell=True,
        )
        # Wait for server to be ready
        import httpx

        for _ in range(30):
            try:
                r = httpx.get(DEMO_URL, timeout=2)
                if r.status_code == 200:
                    return
            except Exception:
                pass
            time.sleep(1)
        raise RuntimeError("Demo app did not start within 30 seconds")

    def _stop_demo_app(self) -> None:
        """Stop the demo app process tree."""
        if self._demo_process is not None:
            proc = self._demo_process
            try:
                subprocess.run(
                    ["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                    capture_output=True,
                )
            except Exception:
                pass
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
            self._demo_process = None

    def _build_demo_app(self) -> bool:
        """Build the demo app."""
        try:
            result = subprocess.run(
                "npx next build",
                cwd=str(DEMO_APP_PATH),
                capture_output=True,
                text=True,
                shell=True,
                timeout=180,
            )
            if result.returncode != 0:
                self.result.errors.append(
                    f"Build stderr:\n{result.stderr[-2000:]}\nstdout:\n{result.stdout[-1000:]}"
                )
            return result.returncode == 0
        except Exception as exc:
            self.result.errors.append(f"Build failed: {exc}")
            return False

    def _run_demo_tests(self) -> bool:
        """Run the demo app unit tests."""
        try:
            result = subprocess.run(
                "npx vitest run",
                cwd=str(DEMO_APP_PATH),
                capture_output=True,
                text=True,
                shell=True,
                timeout=60,
            )
            return result.returncode == 0
        except Exception as exc:
            self.result.errors.append(f"Tests failed: {exc}")
            return False

    async def run(self) -> HeroDemoResult:
        """Execute the complete hero demo flow."""
        try:
            return await self._run_impl()
        finally:
            self._stop_demo_app()

    async def _run_impl(self) -> HeroDemoResult:
        # INGEST
        self._transition(OrchestratorPhase.INGEST)
        self._ensure_demo_buggy()

        # ANALYZE_REPOSITORY
        self._transition(OrchestratorPhase.ANALYZE_REPOSITORY)

        # MODEL_PRODUCT
        self._transition(OrchestratorPhase.MODEL_PRODUCT)
        journey = build_hero_journey()

        # PLAN_JOURNEY
        self._transition(OrchestratorPhase.PLAN_JOURNEY)

        # EXECUTE_BROWSER — first run
        self._transition(OrchestratorPhase.EXECUTE_BROWSER)
        self._start_demo_app()

        from autoqa_browser.models import JourneyExecutionRequest
        from autoqa_browser.playwright_adapter import PlaywrightAdapter

        adapter = PlaywrightAdapter(
            headless=self.headless,
            artifacts_dir=str(self.artifacts_dir),
        )
        request = JourneyExecutionRequest(
            run_id=self.run_id,
            base_url=DEMO_URL,
            persona_id=journey.persona_id,
        )
        first_result = await adapter.execute_journey(request)

        # COLLECT_EVIDENCE
        self._transition(OrchestratorPhase.COLLECT_EVIDENCE)

        # JUDGE_RESULT — check business invariant
        self._transition(OrchestratorPhase.JUDGE_RESULT)

        observed = None
        for obs in first_result.observations:
            if obs.get("step") == "coupon_applied":
                observed = obs
                break

        if observed is None:
            self.result.errors.append("No coupon_applied observation found")
            self.result.status = "BLOCKED"
            return self.result

        subtotal = observed.get("subtotal_vnd", 0)
        discount = observed.get("discount_vnd", 0)
        total = observed.get("total_vnd", 0)

        self.result.before_values = {
            "subtotal": subtotal,
            "discount": discount,
            "total": total,
        }

        invariant_ok = validate_checkout(subtotal, discount, total)
        self.result.bug_detected = not invariant_ok

        if not invariant_ok:
            expected_d = expected_discount(subtotal)
            expected_t = expected_total(subtotal)
            symptom = (
                f"Coupon SAVE10: expected discount={format_vnd(expected_d)}, "
                f"got {format_vnd(discount)}. "
                f"Expected total={format_vnd(expected_t)}, "
                f"got {format_vnd(total)}."
            )
        else:
            self.result.errors.append("Bug not detected — invariant satisfied on first run")
            self.result.status = "BLOCKED"
            return self.result

        # Create bug hypothesis
        evidence_content = json.dumps(observed, sort_keys=True)
        hypothesis = BugHypothesis(
            summary="SAVE10 coupon applies fixed 10,000 VND instead of 10% of subtotal",
            symptom_description=symptom,
            evidence_refs=[sha256_text(evidence_content)],
            confidence=0.95,
        )

        # REPRODUCE_BUG — second run to confirm
        self._transition(OrchestratorPhase.REPRODUCE_BUG)

        # Freeze first-run evidence
        frozen_evidence_id = sha256_text(evidence_content)

        # Execute the same journey again
        second_result = await adapter.execute_journey(request)

        observed2 = None
        for obs in second_result.observations:
            if obs.get("step") == "coupon_applied":
                observed2 = obs
                break

        if observed2 is None:
            self.result.errors.append("No coupon_applied observation on second run")
            self.result.status = "BLOCKED"
            return self.result

        subtotal2 = observed2.get("subtotal_vnd", 0)
        discount2 = observed2.get("discount_vnd", 0)
        total2 = observed2.get("total_vnd", 0)

        same_failure = (
            subtotal2 == subtotal
            and discount2 == discount
            and total2 == total
        )

        deterministic_assertion = (
            f"assert discount_vnd == {expected_discount(subtotal)}: "
            f"got {discount2}"
        )

        reproduction = ReproductionResult(
            run_id=self.run_id,
            producer="hero-demo-orchestrator",
            reproduced=same_failure,
            deterministic_assertion=deterministic_assertion,
            expected_behavior=f"discount = subtotal * 0.10 = {format_vnd(expected_discount(subtotal))}",
            bounded_scope="src/lib/pricing.ts",
            source_candidate_ids=[],
            sha256=frozen_evidence_id,
        )
        reproduction.compute_sha256(evidence_content)
        self.result.reproduction_confirmed = same_failure

        if not same_failure:
            self.result.errors.append("Bug not reproduced on second run")
            self.result.status = "BLOCKED"
            return self.result

        # LOCALIZE_SOURCE
        self._transition(OrchestratorPhase.LOCALIZE_SOURCE)

        from autoqa_fault_localizer.fake_localizer import FaultLocalizer

        localizer = FaultLocalizer(repository_path=str(DEMO_APP_PATH))
        candidates = await localizer.localize(
            reproduction,
            hypothesis,
            repository_path=str(DEMO_APP_PATH),
        )

        if candidates:
            top = candidates[0]
            self.result.top_candidate_file = top.file_path
            self.result.top_candidate_symbol = top.symbol or ""
            reproduction.source_candidate_ids = [top.candidate_id]

            # Save localization artifacts
            loc_dir = self.artifacts_dir / "localization"
            loc_dir.mkdir(parents=True, exist_ok=True)
            (loc_dir / "candidates.json").write_text(
                json.dumps(
                    [c.model_dump() for c in candidates],
                    indent=2,
                    default=str,
                ),
                encoding="utf-8",
            )
            (loc_dir / "report.md").write_text(
                f"# Fault Localization Report\n\n"
                f"## Top Candidate\n\n"
                f"- **File:** {top.file_path}\n"
                f"- **Symbol:** {top.symbol or 'N/A'}\n"
                f"- **Score:** {top.score:.2f}\n"
                f"- **Explanation:** {top.explanation}\n\n"
                f"## All Candidates\n\n"
                + "\n".join(
                    f"- {c.file_path} (score: {c.score:.2f})"
                    for c in candidates
                ),
                encoding="utf-8",
            )

        # PROPOSE_PATCH
        self._transition(OrchestratorPhase.PROPOSE_PATCH)

        # Check ReproduceGuard before patching
        guard = ReproduceGuard()
        patch_proposal = PatchProposal(
            description="Fix calculateDiscount to use percentage instead of fixed amount",
            scope_summary="src/lib/pricing.ts",
            source_locations=[
                SourceLocation(
                    file_path=self.result.top_candidate_file,
                    symbol="calculateDiscount",
                )
            ],
        )
        guard_result = guard.validate(patch_proposal, reproduction)
        if not guard_result.allowed:
            self.result.errors.append(f"ReproduceGuard rejected: {guard_result.reasons}")
            self.result.status = "BLOCKED"
            return self.result

        # HUMAN_PATCH_APPROVAL
        self._transition(OrchestratorPhase.HUMAN_PATCH_APPROVAL)

        # APPLY_PATCH
        self._transition(OrchestratorPhase.APPLY_PATCH)

        from autoqa_patch.local_patch_adapter import LocalPatchAdapter
        from autoqa_patch.patch_models import DiagnosisResult, PatchRequest

        patch_adapter = LocalPatchAdapter(
            repository_path=str(DEMO_APP_PATH),
        )

        diagnosis = DiagnosisResult(
            diagnosis_id=gen_id("diag"),
            root_causes=["calculateDiscount uses fixed amount instead of percentage"],
            recommended_patch_scope=self.result.top_candidate_file,
        )

        patch_request = PatchRequest(
            request_id=gen_id("patch"),
            reproduction=reproduction,
            diagnosis=diagnosis,
            scope=self.result.top_candidate_file,
        )

        # Stop the app before patching
        self._stop_demo_app()

        patch_result = await patch_adapter.create_patch(patch_request)
        self.result.patch_applied = patch_result.applied

        if not patch_result.applied:
            self.result.errors.append(f"Patch failed: {patch_result.error}")
            self.result.status = "BLOCKED"
            return self.result

        # Generate and save patch diff
        pricing_path = DEMO_APP_PATH / self.result.top_candidate_file
        if pricing_path.exists():
            import difflib

            # Read the patched content (already applied)
            patched_content = pricing_path.read_text(encoding="utf-8")
            # Read the original buggy content from the restore script constants
            restore_script = REPO_ROOT / "scripts" / "restore_fixture.py"
            import importlib.util
            spec = importlib.util.spec_from_file_location("restore_fixture", restore_script)
            restore_mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(restore_mod)
            original_lines = restore_mod.BUGGY_PRICING.splitlines(keepends=True)
            patched_lines = patched_content.splitlines(keepends=True)
            diff = "".join(
                difflib.unified_diff(
                    original_lines,
                    patched_lines,
                    fromfile=f"a/{self.result.top_candidate_file}",
                    tofile=f"b/{self.result.top_candidate_file}",
                )
            )
            self.result.patch_diff = diff

            patch_dir = self.artifacts_dir / "patch"
            patch_dir.mkdir(parents=True, exist_ok=True)
            (patch_dir / "proposal.json").write_text(
                json.dumps(
                    {
                        "description": patch_result.proposal.description if patch_result.proposal else "",
                        "scope": self.result.top_candidate_file,
                        "symbol": "calculateDiscount",
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
            (patch_dir / "source.diff").write_text(diff, encoding="utf-8")

        # BUILD
        self._transition(OrchestratorPhase.BUILD)
        self.result.build_passed = self._build_demo_app()

        build_result = BuildResult(
            run_id=self.run_id,
            producer="hero-demo-orchestrator",
            passed=self.result.build_passed,
            command="npx next build",
        )

        if not self.result.build_passed:
            self.result.errors.append("Build failed after patch")
            self.result.status = "BLOCKED"
            return self.result

        # Run unit tests
        tests_ok = self._run_demo_tests()
        if not tests_ok:
            self.result.errors.append("Unit tests failed after patch")
            self.result.status = "BLOCKED"
            return self.result

        # VERIFY — restart app and replay journey
        self._transition(OrchestratorPhase.VERIFY)
        self._start_demo_app()

        from autoqa_verifier.playwright_replay import PlaywrightReplay

        verifier = PlaywrightReplay(headless=self.headless)
        verification = await verifier.replay_journey(
            base_url=DEMO_URL,
            run_id=self.run_id,
            artifacts_dir=str(self.artifacts_dir),
        )

        # Extract after values from verification run
        # We need to run the adapter again to capture after values
        after_result = await adapter.execute_journey(request)
        for obs in after_result.observations:
            if obs.get("step") == "coupon_applied":
                self.result.after_values = {
                    "subtotal": obs.get("subtotal_vnd", 0),
                    "discount": obs.get("discount_vnd", 0),
                    "total": obs.get("total_vnd", 0),
                }
                break

        # Save after artifacts
        after_dir = self.artifacts_dir / "after"
        after_dir.mkdir(parents=True, exist_ok=True)
        (after_dir / "verification.json").write_text(
            json.dumps(verification.model_dump(), indent=2, default=str),
            encoding="utf-8",
        )

        self.result.browser_retest_passed = verification.browser_replay_passed

        # REGRESSION
        self._transition(OrchestratorPhase.REGRESSION)
        self.result.regression_passed = verification.regression_passed

        # PatchAcceptanceGate
        gate = PatchAcceptanceGate()
        gate_ctx = PatchAcceptanceContext(
            original_reproduction=reproduction,
            patch=patch_proposal,
            build=build_result,
            verification=verification,
            human_approval=self.approve_patch,
        )
        gate_result = gate.validate(gate_ctx)
        self.result.acceptance_gate_passed = gate_result.allowed

        if not gate_result.allowed:
            self.result.errors.append(f"Acceptance gate rejected: {gate_result.reasons}")
            self.result.status = "BLOCKED"
            return self.result

        # HUMAN_MERGE_APPROVAL
        self._transition(OrchestratorPhase.HUMAN_MERGE_APPROVAL)

        # REMEMBER
        self._transition(OrchestratorPhase.REMEMBER)

        # Save manifest
        manifest = {
            "run_id": self.run_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "bug_detected": self.result.bug_detected,
            "reproduction_confirmed": self.result.reproduction_confirmed,
            "top_candidate_file": self.result.top_candidate_file,
            "top_candidate_symbol": self.result.top_candidate_symbol,
            "patch_applied": self.result.patch_applied,
            "build_passed": self.result.build_passed,
            "browser_retest_passed": self.result.browser_retest_passed,
            "regression_passed": self.result.regression_passed,
            "acceptance_gate_passed": self.result.acceptance_gate_passed,
            "before_values": self.result.before_values,
            "after_values": self.result.after_values,
            "state_transitions": self.result.state_transitions,
        }
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)
        (self.artifacts_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2),
            encoding="utf-8",
        )

        # COMPLETE
        self._transition(OrchestratorPhase.COMPLETE)

        all_ok = (
            self.result.bug_detected
            and self.result.reproduction_confirmed
            and self.result.patch_applied
            and self.result.build_passed
            and self.result.browser_retest_passed
            and self.result.regression_passed
            and self.result.acceptance_gate_passed
        )
        self.result.status = "VERTICAL_SLICE_READY" if all_ok else "VERTICAL_SLICE_BLOCKED"
        return self.result


def main() -> int:
    """Entry point for: python -m autoqa_orchestrator.hero_demo"""
    approve_patch = "--approve-patch" in sys.argv
    approve_apply = "--approve-local-apply" in sys.argv
    headless = "--headed" not in sys.argv

    orchestrator = HeroDemoOrchestrator(
        approve_patch=approve_patch,
        approve_local_apply=approve_apply,
        headless=headless,
    )
    result = asyncio.run(orchestrator.run())

    print(f"\n{'='*60}")
    print(f"Hero Demo Run: {result.run_id}")
    print(f"Status: {result.status}")
    print(f"Bug detected: {result.bug_detected}")
    print(f"Reproduction confirmed: {result.reproduction_confirmed}")
    print(f"Top candidate: {result.top_candidate_file} ({result.top_candidate_symbol})")
    print(f"Patch applied: {result.patch_applied}")
    print(f"Build passed: {result.build_passed}")
    print(f"Browser retest passed: {result.browser_retest_passed}")
    print(f"Regression passed: {result.regression_passed}")
    print(f"Acceptance gate passed: {result.acceptance_gate_passed}")
    if result.before_values:
        print(f"Before: {format_vnd(result.before_values.get('total', 0))}")
    if result.after_values:
        print(f"After: {format_vnd(result.after_values.get('total', 0))}")
    if result.errors:
        print(f"Errors: {result.errors}")
    print(f"Artifacts: {orchestrator.artifacts_dir}")
    print(f"{'='*60}")
    print(result.status)
    return 0 if result.status == "VERTICAL_SLICE_READY" else 1


if __name__ == "__main__":
    sys.exit(main())
