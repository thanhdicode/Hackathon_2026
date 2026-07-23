"""E2E test: failing checkout before patch.

This test runs the Playwright journey against the buggy demo app
and confirms the checkout values violate the business invariant.

Requires the demo app to be running on http://localhost:3111
"""

import re

import pytest

try:
    import httpx

    _demo_available = httpx.get("http://localhost:3111", timeout=1).status_code == 200
except Exception:
    _demo_available = False

pytestmark = pytest.mark.skipif(not _demo_available, reason="Demo app not running on :3111")


def _parse_vnd(text: str) -> int:
    cleaned = re.sub(r"[^\d]", "", text)
    return int(cleaned) if cleaned else 0


@pytest.fixture(scope="module")
def playwright_page():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()
        yield page
        context.close()
        browser.close()


def test_failing_checkout_before_patch(playwright_page) -> None:
    """The buggy checkout should show wrong discount and total."""
    page = playwright_page
    page.goto("http://localhost:3111", wait_until="networkidle")

    # Add products to reach 200,000 VND subtotal
    page.click('[data-testid="add-p1"]')
    page.wait_for_timeout(200)
    page.click('[data-testid="add-p2"]')
    page.wait_for_timeout(200)

    # Go to checkout
    page.click('[data-testid="go-checkout"]')
    page.wait_for_load_state("networkidle")

    # Read subtotal
    subtotal_text = page.text_content('[data-testid="checkout-subtotal"]')
    subtotal = _parse_vnd(subtotal_text or "0")
    assert subtotal == 200000, f"Expected subtotal 200000, got {subtotal}"

    # Apply coupon
    page.fill('[data-testid="coupon-input"]', "SAVE10")
    page.click('[data-testid="apply-coupon"]')
    page.wait_for_timeout(500)

    # Read discount and total
    discount_text = page.text_content('[data-testid="discount-value"]')
    total_text = page.text_content('[data-testid="total-value"]')
    discount = _parse_vnd(discount_text or "0")
    total = _parse_vnd(total_text or "0")

    # The bug: discount should be 20000 (10%) but is 10000 (fixed)
    assert discount == 10000, f"Buggy discount should be 10000, got {discount}"
    assert total == 190000, f"Buggy total should be 190000, got {total}"

    # The invariant is violated
    expected_discount = 20000
    expected_total = 180000
    assert discount != expected_discount, "Bug not present — discount matches expected"
    assert total != expected_total, "Bug not present — total matches expected"
