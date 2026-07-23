"""Business invariant for the SAVE10 coupon.

This is deterministic application code, not an LLM prompt.

For coupon SAVE10:
    discount = subtotal * 0.10
    total = subtotal - discount

Uses integer-money convention to avoid floating-point errors.
"""

from __future__ import annotations

from dataclasses import dataclass


COUPON_CODE = "SAVE10"
COUPON_DISCOUNT_RATE_NUM = 10  # percent as integer (10 = 10%)
COUPON_DISCOUNT_DENOM = 100


@dataclass(frozen=True)
class CouponInvariant:
    code: str = COUPON_CODE
    rate_num: int = COUPON_DISCOUNT_RATE_NUM
    rate_denom: int = COUPON_DISCOUNT_DENOM


@dataclass(frozen=True)
class CheckoutValues:
    subtotal_vnd: int
    discount_vnd: int
    total_vnd: int


def expected_discount(subtotal_vnd: int) -> int:
    """Calculate the expected discount using integer arithmetic.

    discount = subtotal * rate_num / rate_denom
    Uses round-half-to-even to match TypeScript's Math.round behavior
    for positive integers (which rounds half up).
    """
    raw = subtotal_vnd * COUPON_DISCOUNT_RATE_NUM
    # Integer division with rounding half up
    return (raw + COUPON_DISCOUNT_DENOM // 2) // COUPON_DISCOUNT_DENOM


def expected_total(subtotal_vnd: int) -> int:
    return subtotal_vnd - expected_discount(subtotal_vnd)


def expected_values(subtotal_vnd: int) -> CheckoutValues:
    d = expected_discount(subtotal_vnd)
    return CheckoutValues(
        subtotal_vnd=subtotal_vnd,
        discount_vnd=d,
        total_vnd=subtotal_vnd - d,
    )


def validate_checkout(
    subtotal_vnd: int,
    actual_discount_vnd: int,
    actual_total_vnd: int,
) -> bool:
    """Return True if the checkout values satisfy the business invariant."""
    expected = expected_values(subtotal_vnd)
    return (
        actual_discount_vnd == expected.discount_vnd
        and actual_total_vnd == expected.total_vnd
    )


def format_vnd(amount: int) -> str:
    """Format an amount in VND with thousand separators."""
    return f"{amount:,} VND"
