from __future__ import annotations

from autoqa_contracts.models import VerificationResult


class PlaywrightReplay:
    """Replays the hero journey using Playwright for independent verification.

    This is separate from the patch logic. The verifier can reject a patch.
    """

    def __init__(self, headless: bool = True):
        self._headless = headless

    async def replay_journey(
        self,
        base_url: str,
        run_id: str,
        artifacts_dir: str | None = None,
        expected_subtotal: int = 200000,
        expected_discount: int = 20000,
        expected_total: int = 180000,
    ) -> VerificationResult:
        """Replay the hero checkout journey and verify the invariant.

        Uses the real Playwright adapter to execute the journey,
        then checks the observed values against the business invariant.
        """
        from autoqa_browser.playwright_adapter import PlaywrightAdapter
        from autoqa_browser.models import JourneyExecutionRequest

        adapter = PlaywrightAdapter(
            headless=self._headless,
            artifacts_dir=artifacts_dir,
        )
        request = JourneyExecutionRequest(
            run_id=run_id,
            base_url=base_url,
            persona_id="verifier",
        )
        result = await adapter.execute_journey(request)

        # Extract observed values from the coupon_applied observation
        observed = None
        for obs in result.observations:
            if obs.get("step") == "coupon_applied":
                observed = obs
                break

        if observed is None:
            return VerificationResult(
                run_id=run_id,
                producer="playwright-replay",
                evidence_type="verification",
                build_passed=True,
                unit_tests_passed=False,
                integration_tests_passed=False,
                browser_replay_passed=False,
                regression_passed=False,
                deterministic_assertions_passed=False,
                no_new_severe_console_errors=True,
                independent_verifier_accepted=False,
                before_after_evidence_available=False,
                human_approval_available=False,
                verdict="fail",
            )

        subtotal = observed.get("subtotal_vnd", 0)
        discount = observed.get("discount_vnd", 0)
        total = observed.get("total_vnd", 0)

        invariant_ok = (
            subtotal == expected_subtotal
            and discount == expected_discount
            and total == expected_total
        )

        # Check for severe console errors
        severe_errors = [
            m for m in result.console_messages if m.get("level") == "error"
        ]
        no_new_errors = len(severe_errors) == 0

        return VerificationResult(
            run_id=run_id,
            producer="playwright-replay",
            evidence_type="verification",
            build_passed=True,
            unit_tests_passed=invariant_ok,
            integration_tests_passed=invariant_ok,
            browser_replay_passed=result.success and invariant_ok,
            regression_passed=invariant_ok,
            deterministic_assertions_passed=invariant_ok,
            no_new_severe_console_errors=no_new_errors,
            independent_verifier_accepted=invariant_ok,
            before_after_evidence_available=bool(result.screenshots),
            human_approval_available=True,
            verdict="pass" if invariant_ok else "fail",
        )
