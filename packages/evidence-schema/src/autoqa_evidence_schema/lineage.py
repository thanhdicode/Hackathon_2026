"""Evidence lineage tracker.

Enforces lineage rules:
- Every bug hypothesis references observations.
- Every reproduction references the hypothesis and frozen evidence set.
- Every source candidate references at least one runtime or graph path.
- Every patch references the reproduction and approved candidate set.
- Every acceptance verdict references a fresh build and independent replay.
"""

from __future__ import annotations

from autoqa_contracts.models import (
    BugHypothesis,
    PatchProposal,
    ReproductionResult,
    RootCauseCandidate,
    VerificationResult,
)


class LineageError(Exception):
    """Raised when evidence lineage is broken."""


class EvidenceLineage:
    """Validates that evidence lineage rules are satisfied."""

    def validate_hypothesis(self, hypothesis: BugHypothesis) -> None:
        if not hypothesis.observation_refs:
            raise LineageError(
                f"BugHypothesis {hypothesis.artifact_id} has no observation references"
            )

    def validate_reproduction(self, reproduction: ReproductionResult) -> None:
        if not reproduction.hypothesis_id:
            raise LineageError(
                f"ReproductionResult {reproduction.artifact_id} has no hypothesis_id"
            )
        if not reproduction.frozen_evidence_ids:
            raise LineageError(
                f"ReproductionResult {reproduction.artifact_id} has no frozen evidence"
            )

    def validate_candidate(self, candidate: RootCauseCandidate) -> None:
        if not candidate.supporting_evidence_ids:
            raise LineageError(
                f"RootCauseCandidate {candidate.artifact_id} has no supporting evidence"
            )
        if not candidate.signals:
            raise LineageError(
                f"RootCauseCandidate {candidate.artifact_id} has no localization signals"
            )

    def validate_patch(self, patch: PatchProposal) -> None:
        if not patch.reproduction_id:
            raise LineageError(
                f"PatchProposal {patch.artifact_id} has no reproduction_id"
            )
        if not patch.candidate_ids:
            raise LineageError(
                f"PatchProposal {patch.artifact_id} has no candidate_ids"
            )

    def validate_verdict(self, verdict: VerificationResult) -> None:
        if not verdict.evidence_before_id:
            raise LineageError(
                f"VerificationResult {verdict.artifact_id} has no evidence_before_id"
            )
        if not verdict.evidence_after_id:
            raise LineageError(
                f"VerificationResult {verdict.artifact_id} has no evidence_after_id"
            )
