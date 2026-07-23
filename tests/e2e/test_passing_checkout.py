"""E2E test: passing checkout after patch.

This test patches the demo app's pricing.ts, restarts the server,
and confirms the checkout values satisfy the business invariant.

The demo server is started automatically by the session fixture in conftest.py.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def _parse_vnd(text: str) -> int:
    cleaned = re.sub(r"[^\d]", "", text)
    return int(cleaned) if cleaned else 0


@pytest.fixture()
def playwright_page():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = context.new_page()
        yield page
        context.close()
        browser.close()


@pytest.fixture()
def patched_demo_server_url(demo_server_url: str):
    """Apply the fix patch, then restore buggy state after test."""
    restore_script = ROOT / "scripts" / "restore_fixture.py"
    subprocess.run(
        [sys.executable, str(restore_script), "fixed"],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
        check=True,
    )
    yield demo_server_url
    subprocess.run(
        [sys.executable, str(restore_script), "buggy"],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
        check=True,
    )


def test_passing_checkout_after_patch(playwright_page, patched_demo_server_url: str) -> None:
    """The fixed checkout should show correct discount and total."""
    page = playwright_page
    page.goto(patched_demo_server_url, wait_until="networkidle")

    page.click('[data-testid="add-p1"]')
    page.wait_for_timeout(200)
    page.click('[data-testid="add-p2"]')
    page.wait_for_timeout(200)

    page.click('[data-testid="go-checkout"]')
    page.wait_for_load_state("networkidle")

    subtotal_text = page.text_content('[data-testid="checkout-subtotal"]')
    subtotal = _parse_vnd(subtotal_text or "0")
    assert subtotal == 200000

    page.fill('[data-testid="coupon-input"]', "SAVE10")
    page.click('[data-testid="apply-coupon"]')
    page.wait_for_timeout(500)

    discount_text = page.text_content('[data-testid="discount-value"]')
    total_text = page.text_content('[data-testid="total-value"]')
    discount = _parse_vnd(discount_text or "0")
    total = _parse_vnd(total_text or "0")

    assert discount == 20000, f"Expected discount 20000, got {discount}"
    assert total == 180000, f"Expected total 180000, got {total}"
