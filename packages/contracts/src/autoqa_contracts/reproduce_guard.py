"""Reproduce-before-patch guard.

A patch request must be rejected unless:
1. The symptom was observed.
2. The same symptom was reproduced.
3. A deterministic assertion exists.
4. Evidence has been frozen.
5. Expected behavior is defined.
6. At least one source candidate exists.
7. The patch scope is bounded.

This is deterministic application code, not an LLM prompt.
"""

from __future__ import annotations

from pydantic import BaseModel, Field

from autoqa_contracts.models import (
    BugHypothesis,
    PatchProposal,
    ReproductionResult,
    RootCauseCandidate,
)


class ReproduceGuardInput(BaseModel):
    """Inputs to the reproduce guard."""

    hypothesis: BugHypothesis | None = None
    reproduction: ReproductionResult | None = None
    candidates: list[RootCauseCandidate] = Field(default_factory=list)
    patch: PatchProposal | None = None


class ReproduceGuardResult(BaseModel):
    """Result of the reproduce guard check."""

    approved: bool = False
    rejection_reasons: list[str] = Field(default_factory=list)

    def __bool__(self) -> bool:
        return self.approved


class ReproduceGuard:
    """Deterministic guard that blocks patching before reproduction."""

    def check(self, data: ReproduceGuardInput) -> ReproduceGuardResult:
        reasons: list[str] = []

        # 1. The symptom was observed.
        if data.hypothesis is None:
            reasons.append("symptom_not_observed: no bug hypothesis provided")
        elif not data.hypothesis.observation_refs:
            reasons.append("symptom_not_observed: hypothesis has no observation references")

        # 2. The same symptom was reproduced.
        if data.reproduction is None:
            reasons.append("symptom_not_reproduced: no reproduction result provided")
        elif not data.reproduction.reproduced:
            reasons.append("symptom_not_reproduced: reproduction.reproduced is False")

        # 3. A deterministic assertion exists.
        if data.reproduction is not None and not data.reproduction.assertion.strip():
            reasons.append("no_deterministic_assertion: reproduction.assertion is empty")

        # 4. Evidence has been frozen.
        if data.reproduction is not None and not data.reproduction.frozen_evidence_ids:
            reasons.append("evidence_not_frozen: reproduction has no frozen evidence IDs")

        # 5. Expected behavior is defined.
        if data.reproduction is not None and not data.reproduction.expected_behavior.strip():
            reasons.append("expected_behavior_undefined: reproduction.expected_behavior is empty")

        # 6. At least one source candidate exists.
        if not data.candidates:
            reasons.append("no_source_candidates: at least one root cause candidate is required")

        # 7. The patch scope is bounded.
        if data.patch is not None:
            if not data.patch.approved_paths:
                reasons.append("patch_scope_unbounded: patch has no approved_paths")
            if not data.patch.scope_hash:
                reasons.append("patch_scope_unbounded: patch has no scope_hash")

        return ReproduceGuardResult(
            approved=len(reasons) == 0,
            rejection_reasons=reasons,
        )
