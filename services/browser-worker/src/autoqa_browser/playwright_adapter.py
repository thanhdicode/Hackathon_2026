"""Real Playwright adapter for deterministic browser automation.

Executes the hero checkout journey using actual browser controls:
- Starts a browser
- Navigates to the application
- Clicks actual controls
- Fills the coupon field
- Reads displayed values
- Captures screenshots
- Captures console events
- Captures failed network requests
- Saves a trace
- Produces a structured JourneyExecutionResult
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any

from autoqa_browser.models import JourneyExecutionRequest, JourneyExecutionResult


def _parse_vnd(text: str) -> int:
    """Parse a formatted VND string like '200.000 VND' into an integer."""
    cleaned = re.sub(r"[^\d]", "", text)
    return int(cleaned) if cleaned else 0


class PlaywrightAdapter:
    """Real Playwright adapter for deterministic browser automation.

    Used for:
    - Deterministic reproduction of observed bugs.
    - Regression replay after patching.
    - Verification replay in the independent verifier.
    """

    def __init__(
        self,
        headless: bool = True,
        artifacts_dir: str | None = None,
    ):
        self._headless = headless
        self._artifacts_dir = Path(artifacts_dir) if artifacts_dir else None

    async def execute_journey(
        self,
        request: JourneyExecutionRequest,
    ) -> JourneyExecutionResult:
        """Execute the hero checkout journey using Playwright async API.

        This runs the full checkout flow:
        1. Navigate to home page
        2. Add products p1 and p2 to cart (subtotal = 200,000 VND)
        3. Navigate to checkout
        4. Enter coupon SAVE10
        5. Apply coupon
        6. Read subtotal, discount, total
        7. Capture screenshots, console, network, trace
        """
        from playwright.async_api import async_playwright

        run_id = request.run_id
        artifacts_base = (
            self._artifacts_dir or Path("artifacts") / "runs" / run_id
        )
        artifacts_base = Path(artifacts_base)

        screenshots: list[str] = []
        console_messages: list[dict[str, Any]] = []
        network_requests: list[dict[str, Any]] = []
        errors: list[str] = []
        observations: list[dict[str, Any]] = []
        dom_snapshots: list[str] = []
        final_url = ""
        stop_reason: str | None = None
        success = False

        start_ms = time.time() * 1000

        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=self._headless)
                context = await browser.new_context(
                    viewport={"width": 1280, "height": 720}
                )

                page = await context.new_page()

                def on_console(msg: Any) -> None:
                    console_messages.append(
                        {"level": msg.type, "text": msg.text}
                    )

                def on_request_failed(request: Any) -> None:
                    network_requests.append(
                        {
                            "method": request.method,
                            "url": request.url,
                            "status_code": 0,
                            "failed": True,
                            "failure": request.failure,
                        }
                    )

                def on_response(response: Any) -> None:
                    if response.status >= 400:
                        network_requests.append(
                            {
                                "method": response.request.method,
                                "url": response.url,
                                "status_code": response.status,
                                "failed": False,
                            }
                        )

                page.on("console", on_console)
                page.on("requestfailed", on_request_failed)
                page.on("response", on_response)

                await context.tracing.start(screenshots=True, snapshots=True)

                base_url = request.base_url.rstrip("/")

                await page.goto(base_url, wait_until="networkidle")
                final_url = page.url

                await page.click('[data-testid="add-p1"]')
                await page.wait_for_timeout(200)

                await page.click('[data-testid="add-p2"]')
                await page.wait_for_timeout(200)

                subtotal_text_home = await page.text_content(
                    '[data-testid="subtotal"]'
                )
                subtotal_home = _parse_vnd(subtotal_text_home or "0")
                observations.append(
                    {"step": "add_products", "subtotal_on_home": subtotal_home}
                )

                await page.click('[data-testid="go-checkout"]')
                await page.wait_for_load_state("networkidle")
                final_url = page.url

                subtotal_text = await page.text_content(
                    '[data-testid="checkout-subtotal"]'
                )
                subtotal = _parse_vnd(subtotal_text or "0")
                observations.append(
                    {"step": "checkout_subtotal", "subtotal_vnd": subtotal}
                )

                await page.fill('[data-testid="coupon-input"]', "SAVE10")
                await page.click('[data-testid="apply-coupon"]')
                await page.wait_for_timeout(500)

                discount_text = await page.text_content(
                    '[data-testid="discount-value"]'
                )
                total_text = await page.text_content(
                    '[data-testid="total-value"]'
                )
                discount = _parse_vnd(discount_text or "0")
                total = _parse_vnd(total_text or "0")

                observations.append(
                    {
                        "step": "coupon_applied",
                        "coupon_code": "SAVE10",
                        "subtotal_vnd": subtotal,
                        "discount_vnd": discount,
                        "total_vnd": total,
                    }
                )

                screenshot_dir = artifacts_base / "before"
                screenshot_dir.mkdir(parents=True, exist_ok=True)
                screenshot_path = screenshot_dir / "checkout.png"
                await page.screenshot(path=str(screenshot_path), full_page=True)
                screenshots.append(str(screenshot_path))

                dom_html = await page.content()
                dom_path = screenshot_dir / "dom.json"
                elements = await page.query_selector_all("*")
                dom_data = {
                    "html": dom_html[:50000],
                    "element_count": len(elements),
                }
                dom_path.write_text(
                    json.dumps(dom_data, indent=2), encoding="utf-8"
                )
                dom_snapshots.append(str(dom_path))

                trace_path = screenshot_dir / "playwright-trace.zip"
                await context.tracing.stop(path=str(trace_path))

                await context.close()
                await browser.close()

                success = True
                stop_reason = "JOURNEY_COMPLETED"

        except Exception as exc:
            errors.append(str(exc))
            stop_reason = "JOURNEY_ERROR"
            success = False

        duration_ms = int(time.time() * 1000 - start_ms)

        if artifacts_base:
            before_dir = artifacts_base / "before"
            before_dir.mkdir(parents=True, exist_ok=True)
            (before_dir / "console.json").write_text(
                json.dumps(console_messages, indent=2), encoding="utf-8"
            )
            (before_dir / "network.json").write_text(
                json.dumps(network_requests, indent=2), encoding="utf-8"
            )
            (before_dir / "result.json").write_text(
                json.dumps(
                    {
                        "success": success,
                        "observations": observations,
                        "errors": errors,
                        "final_url": final_url,
                        "stop_reason": stop_reason,
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

        return JourneyExecutionResult(
            run_id=run_id,
            success=success,
            observations=observations,
            screenshots=screenshots,
            dom_snapshots=dom_snapshots,
            console_messages=console_messages,
            network_requests=network_requests,
            errors=errors,
            duration_ms=duration_ms,
            final_url=final_url,
            stop_reason=stop_reason,
        )

    async def replay(
        self,
        base_url: str,
        run_id: str,
        artifacts_dir: str | None = None,
    ) -> JourneyExecutionResult:
        """Replay the hero journey for verification."""
        request = JourneyExecutionRequest(
            run_id=run_id,
            base_url=base_url,
            persona_id="verifier",
        )
        if artifacts_dir:
            self._artifacts_dir = artifacts_dir
        return await self.execute_journey(request)
