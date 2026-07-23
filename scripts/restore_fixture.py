"""Fixture restoration script for the demo application.

Restores the intentionally buggy version of calculateDiscount() safely
without using git reset --hard or git clean -fd.
"""

from __future__ import annotations

import sys
from pathlib import Path

BUGGY_SOURCE = '''export const COUPON_CODE = "SAVE10";

export const COUPON_DISCOUNT_RATE = 0.10;

export interface DiscountResult {
  code: string;
  discountVnd: number;
  totalVnd: number;
}

export function calculateDiscount(
  subtotalVnd: number,
  code: string
): DiscountResult {
  if (code !== COUPON_CODE) {
    return { code, discountVnd: 0, totalVnd: subtotalVnd };
  }

  const discountVnd = 10000;
  const totalVnd = subtotalVnd - discountVnd;

  return { code, discountVnd, totalVnd };
}

export function formatVnd(amount: number): string {
  return new Intl.NumberFormat("vi-VN").format(amount) + " VND";
}
'''

FIXED_SOURCE = '''export const COUPON_CODE = "SAVE10";

export const COUPON_DISCOUNT_RATE = 0.10;

export interface DiscountResult {
  code: string;
  discountVnd: number;
  totalVnd: number;
}

export function calculateDiscount(
  subtotalVnd: number,
  code: string
): DiscountResult {
  if (code !== COUPON_CODE) {
    return { code, discountVnd: 0, totalVnd: subtotalVnd };
  }

  const discountVnd = Math.round(subtotalVnd * COUPON_DISCOUNT_RATE);
  const totalVnd = subtotalVnd - discountVnd;

  return { code, discountVnd, totalVnd };
}

export function formatVnd(amount: number): string {
  return new Intl.NumberFormat("vi-VN").format(amount) + " VND";
}
'''

PRICING_PATH = Path(__file__).resolve().parent.parent / "fixtures" / "demo-app" / "src" / "lib" / "pricing.ts"


def restore_buggy() -> None:
    """Restore the intentionally buggy version of pricing.ts."""
    PRICING_PATH.parent.mkdir(parents=True, exist_ok=True)
    PRICING_PATH.write_text(BUGGY_SOURCE, encoding="utf-8")
    print(f"Restored buggy pricing.ts -> {PRICING_PATH}")


def restore_fixed() -> None:
    """Restore the fixed version of pricing.ts."""
    PRICING_PATH.parent.mkdir(parents=True, exist_ok=True)
    PRICING_PATH.write_text(FIXED_SOURCE, encoding="utf-8")
    print(f"Restored fixed pricing.ts -> {PRICING_PATH}")


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python restore_fixture.py [buggy|fixed]")
        return 1
    target = sys.argv[1].lower()
    if target == "buggy":
        restore_buggy()
        return 0
    elif target == "fixed":
        restore_fixed()
        return 0
    else:
        print(f"Unknown target: {target}. Use 'buggy' or 'fixed'.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
