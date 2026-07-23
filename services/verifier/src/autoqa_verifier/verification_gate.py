from __future__ import annotations

from autoqa_contracts.models import VerificationResult


class VerificationGate:
    def accepts(self, result: VerificationResult) -> bool:
        return bool(
            result.build_passed
            and result.unit_tests_passed
            and result.browser_replay_passed
            and result.regression_passed
            and result.deterministic_assertions_passed
            and result.no_new_severe_console_errors
            and result.independent_verifier_accepted
            and result.before_after_evidence_available
            and result.human_approval_available
            and result.verdict == "pass"
        )
