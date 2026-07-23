from __future__ import annotations

from dataclasses import dataclass, field

from autoqa_contracts.models import (
    BuildResult,
    PatchProposal,
    ReproductionResult,
    VerificationResult,
)


@dataclass
class ReproduceGuardResult:
    allowed: bool
    reasons: list[str] = field(default_factory=list)


class ReproduceGuard:
    def validate(
        self,
        patch: PatchProposal,
        reproduction: ReproductionResult | None,
    ) -> ReproduceGuardResult:
        reasons: list[str] = []
        if reproduction is None:
            return ReproduceGuardResult(allowed=False, reasons=["no reproduction result provided"])
        if not reproduction.reproduced:
            reasons.append("symptom was not reproduced")
        if not reproduction.deterministic_assertion:
            reasons.append("missing deterministic assertion")
        if not reproduction.expected_behavior:
            reasons.append("expected behavior is not defined")
        if not reproduction.bounded_scope:
            reasons.append("patch scope is not bounded")
        if not reproduction.source_candidate_ids:
            reasons.append("no source candidate exists")
        if reproduction.sha256 is None:
            reasons.append("evidence has not been frozen")
        return ReproduceGuardResult(allowed=len(reasons) == 0, reasons=reasons)


@dataclass
class PatchAcceptanceContext:
    original_reproduction: ReproductionResult
    patch: PatchProposal
    build: BuildResult | None = None
    verification: VerificationResult | None = None
    before_artifact_id: str | None = None
    after_artifact_id: str | None = None
    human_approval: bool = False


class PatchAcceptanceGate:
    def validate(self, ctx: PatchAcceptanceContext) -> ReproduceGuardResult:
        reasons: list[str] = []
        if not ctx.original_reproduction.reproduced:
            reasons.append("original symptom was not reproduced before patching")
        if not ctx.patch.source_locations:
            reasons.append("no source changes exist")
        if ctx.build is None or not ctx.build.passed:
            reasons.append("build did not pass")
        if ctx.verification is None:
            reasons.append("verification result missing")
        else:
            v = ctx.verification
            if not v.unit_tests_passed:
                reasons.append("unit tests did not pass")
            if not v.browser_replay_passed:
                reasons.append("browser replay did not pass")
            if not v.regression_passed:
                reasons.append("regression flow did not pass")
            if not v.deterministic_assertions_passed:
                reasons.append("deterministic assertions did not pass")
            if not v.no_new_severe_console_errors:
                reasons.append("new severe console error detected")
            if not v.independent_verifier_accepted:
                reasons.append("independent verifier has not accepted")
            if not v.before_after_evidence_available:
                reasons.append("before/after evidence is not available")
            if not v.human_approval_available:
                reasons.append("human approval is not available before merge")
        if not ctx.human_approval:
            reasons.append("human merge approval is missing")
        return ReproduceGuardResult(allowed=len(reasons) == 0, reasons=reasons)
