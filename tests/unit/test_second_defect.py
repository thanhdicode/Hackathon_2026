"""Unit tests for the second defect scenario (cart quantity bug).

Tests that:
1. The buggy cart-utils.ts has the quantity bug
2. The fixed cart-utils.ts correctly multiplies price * quantity
3. The restore_fixture.py quantity-buggy mode works
4. The fault localizer can find cart-utils.ts with quantity keywords
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
DEMO_APP = REPO_ROOT / "fixtures" / "demo-app"
CART_UTILS_PATH = DEMO_APP / "src" / "lib" / "cart-utils.ts"
RESTORE_SCRIPT = REPO_ROOT / "scripts" / "restore_fixture.py"


class TestCartUtilsBug:
    """Tests for the cart quantity defect scenario."""

    def test_cart_utils_file_exists(self):
        assert CART_UTILS_PATH.exists(), "cart-utils.ts must exist as a separate component"

    def test_cart_utils_has_calculate_cart_subtotal(self):
        content = CART_UTILS_PATH.read_text(encoding="utf-8")
        assert "calculateCartSubtotal" in content
        assert "CartItem" in content
        assert "updateQuantity" in content

    def test_cart_utils_test_file_exists(self):
        test_path = DEMO_APP / "src" / "lib" / "cart-utils.test.ts"
        assert test_path.exists(), "cart-utils.test.ts must exist with invariant tests"

    def test_buggy_version_ignores_quantity(self):
        """The buggy version should NOT multiply price * quantity."""
        from scripts.restore_fixture import BUGGY_CART_UTILS
        assert "item.priceVnd" in BUGGY_CART_UTILS
        assert "item.priceVnd * item.quantity" not in BUGGY_CART_UTILS

    def test_fixed_version_multiplies_quantity(self):
        """The fixed version should multiply price * quantity."""
        from scripts.restore_fixture import FIXED_CART_UTILS
        assert "item.priceVnd * item.quantity" in FIXED_CART_UTILS

    def test_restore_quantity_buggy_creates_buggy_file(self):
        """restore_fixture.py quantity-buggy should produce buggy cart-utils.ts."""
        result = subprocess.run(
            [sys.executable, str(RESTORE_SCRIPT), "quantity-buggy"],
            capture_output=True, text=True, cwd=str(REPO_ROOT),
        )
        assert result.returncode == 0
        content = CART_UTILS_PATH.read_text(encoding="utf-8")
        # Buggy version: sum of priceVnd only, no quantity multiplication
        assert "item.priceVnd" in content
        assert "item.priceVnd * item.quantity" not in content

    def test_restore_clean_fixes_cart_utils(self):
        """restore_fixture.py clean should produce fixed cart-utils.ts."""
        result = subprocess.run(
            [sys.executable, str(RESTORE_SCRIPT), "clean"],
            capture_output=True, text=True, cwd=str(REPO_ROOT),
        )
        assert result.returncode == 0
        content = CART_UTILS_PATH.read_text(encoding="utf-8")
        assert "item.priceVnd * item.quantity" in content

    def test_restore_coupon_buggy_leaves_cart_utils_fixed(self):
        """restore_fixture.py coupon-buggy should leave cart-utils.ts in fixed state."""
        subprocess.run(
            [sys.executable, str(RESTORE_SCRIPT), "coupon-buggy"],
            capture_output=True, text=True, cwd=str(REPO_ROOT),
        )
        content = CART_UTILS_PATH.read_text(encoding="utf-8")
        assert "item.priceVnd * item.quantity" in content

    def test_checkout_page_has_quantity_controls(self):
        """Checkout page should have quantity increase/decrease buttons."""
        checkout_path = DEMO_APP / "src" / "app" / "checkout" / "page.tsx"
        content = checkout_path.read_text(encoding="utf-8")
        assert "qty-increase" in content
        assert "qty-decrease" in content
        assert "qty-value" in content
        assert "calculateCartSubtotal" in content
        assert "updateQuantity" in content

    def test_cart_utils_is_separate_from_pricing(self):
        """Cart quantity logic must be in a separate module from coupon logic."""
        cart_content = CART_UTILS_PATH.read_text(encoding="utf-8")
        pricing_path = DEMO_APP / "src" / "lib" / "pricing.ts"
        pricing_content = pricing_path.read_text(encoding="utf-8")

        # cart-utils should not contain coupon logic
        assert "calculateDiscount" not in cart_content
        assert "COUPON_CODE" not in cart_content
        assert "SAVE10" not in cart_content

        # pricing should not contain cart quantity logic
        assert "calculateCartSubtotal" not in pricing_content
        assert "CartItem" not in pricing_content


class TestFaultLocalizerGeneralization:
    """Tests that the fault localizer can find both defect types."""

    def test_localizer_finds_cart_utils_with_quantity_keywords(self):
        """Localizer should find cart-utils.ts when symptom mentions quantity."""
        from autoqa_fault_localizer.fake_localizer import FaultLocalizer
        from autoqa_contracts.models import BugHypothesis, ReproductionResult

        # Restore quantity buggy state
        subprocess.run(
            [sys.executable, str(RESTORE_SCRIPT), "quantity-buggy"],
            capture_output=True, text=True, cwd=str(REPO_ROOT),
        )

        localizer = FaultLocalizer()
        repro = ReproductionResult(
            run_id="test",
            producer="test",
            reproduced=True,
            deterministic_assertion="subtotal == sum(price * qty)",
            expected_behavior="subtotal = sum(price * quantity)",
            bounded_scope="cart-utils.ts",
        )
        hypo = BugHypothesis(
            summary="Cart subtotal ignores quantity",
            symptom_description="quantity increase does not update subtotal correctly",
            evidence_refs=["art-1"],
            confidence=0.9,
        )
        import asyncio
        candidates = asyncio.run(localizer.localize(repro, hypo, str(DEMO_APP)))
        assert len(candidates) > 0
        # cart-utils.ts should be in top candidates
        top_files = [c.file_path for c in candidates[:3]]
        assert any("cart-utils" in f for f in top_files), f"cart-utils.ts not in top-3: {top_files}"

    def test_localizer_finds_pricing_with_coupon_keywords(self):
        """Localizer should find pricing.ts when symptom mentions discount/coupon."""
        from autoqa_fault_localizer.fake_localizer import FaultLocalizer
        from autoqa_contracts.models import BugHypothesis, ReproductionResult

        # Restore coupon buggy state
        subprocess.run(
            [sys.executable, str(RESTORE_SCRIPT), "coupon-buggy"],
            capture_output=True, text=True, cwd=str(REPO_ROOT),
        )

        localizer = FaultLocalizer()
        repro = ReproductionResult(
            run_id="test",
            producer="test",
            reproduced=True,
            deterministic_assertion="discount == round(subtotal * 0.10)",
            expected_behavior="discount = subtotal * 0.10",
            bounded_scope="pricing.ts",
        )
        hypo = BugHypothesis(
            summary="Coupon discount is fixed amount instead of percentage",
            symptom_description="discount amount is wrong for SAVE10 coupon",
            evidence_refs=["art-1"],
            confidence=0.9,
        )
        import asyncio
        candidates = asyncio.run(localizer.localize(repro, hypo, str(DEMO_APP)))
        assert len(candidates) > 0
        top_files = [c.file_path for c in candidates[:3]]
        assert any("pricing" in f for f in top_files), f"pricing.ts not in top-3: {top_files}"
