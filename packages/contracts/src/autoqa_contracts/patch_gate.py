"""Patch acceptance gate.

A patch must be rejected unless:
1. The original symptom was reproduced before patching.
2. Source changes exist.
3. Build passes.
4. Relevant unit tests pass.
5. Integration tests pass when applicable.
6. Original browser journey passes.
7. Regression flow passes.
8. Deterministic assertions pass.
9. No new severe console error appears.
10. Independent verifier accepts.
11. Evidence before/after is available.
12. Human approval is available before merge.

This is deterministic application code, not an LLM prompt.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from autoqa_contracts.models import (
    BuildResult,
    PatchProposal,
    RegressionResult,
    ReproductionResult,
    VerificationResult,
)


class PatchGateInput(BaseModel):
    """Inputs to the patch acceptance gate."""

    reproduction: ReproductionResult | None = None
    patch: PatchProposal | None = None
    build: BuildResult | None = None
    verification: VerificationResult | None = None
    regression: RegressionResult | None = None
    integration_tests_applicable: bool = True


class PatchGateResult(BaseModel):
    """Result of the patch acceptance gate."""

    accepted: bool = False
    rejection_reasons: list[str] = Field(default_factory=list)

    def __bool__(self) -> bool:
        return self.accepted


class PatchAcceptanceGate:
    """Deterministic gate that blocks patch acceptance until all criteria pass."""

    def check(self, data: PatchGateInput) -> PatchGateResult:
        reasons: list[str] = []

        # 1. The original symptom was reproduced before patching.
        if data.reproduction is None:
            reasons.append("symptom_not_reproduced: no reproduction result provided")
        elif not data.reproduction.reproduced:
            reasons.append("symptom_not_reproduced: reproduction.reproduced is False")

        # 2. Source changes exist.
        if data.patch is None:
            reasons.append("no_patch: no patch proposal provided")
        elif not data.patch.diff.strip():
            reasons.append("no_source_changes: patch.diff is empty")

        # 3. Build passes.
        if data.build is None:
            reasons.append("no_build_result: no build result provided")
        elif not data.build.success:
            reasons.append("build_failed: build.success is False")

        # Use verification result if available for the remaining checks.
        v = data.verification

        # 4. Relevant unit tests pass.
        if v is None or not v.unit_tests_passed:
            reasons.append("unit_tests_not_passed")

        # 5. Integration tests pass when applicable.
        if data.integration_tests_applicable:
            if v is None or not v.integration_tests_passed:
                reasons.append("integration_tests_not_passed")

        # 6. Original browser journey passes.
        if v is None or not v.browser_replay_passed:
            reasons.append("browser_replay_not_passed")

        # 7. Regression flow passes.
        if v is None or not v.regression_passed:
            reasons.append("regression_not_passed")

        # Also check regression result if provided.
        if data.regression is not None and data.regression.failed > 0:
            reasons.append(
                f"regression_failures: {data.regression.failed} test(s) failed"
            )

        # 8. Deterministic assertions pass.
        if v is None or not v.deterministic_assertions_passed:
            reasons.append("deterministic_assertions_not_passed")

        # 9. No new severe console error appears.
        if v is None or not v.no_new_severe_console_errors:
            reasons.append("new_severe_console_errors")

        # 10. Independent verifier accepts.
        if v is None or not v.independent_verifier_accepted:
            reasons.append("independent_verifier_rejected")

        # 11. Evidence before/after is available.
        if v is None or not v.evidence_before_id:
            reasons.append("no_evidence_before")
        if v is None or not v.evidence_after_id:
            reasons.append("no_evidence_after")

        # 12. Human approval is available before merge.
        if v is None or not v.human_approval:
            reasons.append("no_human_approval")

        return PatchGateResult(
            accepted=len(reasons) == 0,
            rejection_reasons=reasons,
        )
