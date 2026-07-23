"""Fixture restoration script for the demo application.

Restores intentionally buggy versions of source files safely
without using git reset --hard or git clean -fd.

Modes:
  coupon-buggy    — Restore buggy pricing.ts (fixed discount instead of percentage)
  quantity-buggy  — Restore buggy cart-utils.ts (ignores quantity in subtotal)
  clean           — Restore all fixed versions
  buggy           — Alias for coupon-buggy (backward compat)
  fixed           — Alias for clean (backward compat)
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PRICING_PATH = REPO_ROOT / "fixtures" / "demo-app" / "src" / "lib" / "pricing.ts"
CART_UTILS_PATH = REPO_ROOT / "fixtures" / "demo-app" / "src" / "lib" / "cart-utils.ts"

BUGGY_PRICING = '''export const COUPON_CODE = "SAVE10";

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

FIXED_PRICING = '''export const COUPON_CODE = "SAVE10";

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

BUGGY_CART_UTILS = '''export interface CartItem {
  id: string;
  priceVnd: number;
  quantity: number;
}

export function calculateCartSubtotal(items: CartItem[]): number {
  return items.reduce((sum, item) => sum + item.priceVnd, 0);
}

export function updateQuantity(
  items: CartItem[],
  id: string,
  delta: number
): CartItem[] {
  return items.map((item) =>
    item.id === id
      ? { ...item, quantity: Math.max(0, item.quantity + delta) }
      : item
  );
}
'''

FIXED_CART_UTILS = '''export interface CartItem {
  id: string;
  priceVnd: number;
  quantity: number;
}

export function calculateCartSubtotal(items: CartItem[]): number {
  return items.reduce((sum, item) => sum + item.priceVnd * item.quantity, 0);
}

export function updateQuantity(
  items: CartItem[],
  id: string,
  delta: number
): CartItem[] {
  return items.map((item) =>
    item.id === id
      ? { ...item, quantity: Math.max(0, item.quantity + delta) }
      : item
  );
}
'''


def _write(path: Path, content: str, label: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Restored {label} -> {path}")


def restore_coupon_buggy() -> None:
    _write(PRICING_PATH, BUGGY_PRICING, "buggy pricing.ts")
    _write(CART_UTILS_PATH, FIXED_CART_UTILS, "fixed cart-utils.ts")


def restore_quantity_buggy() -> None:
    _write(CART_UTILS_PATH, BUGGY_CART_UTILS, "buggy cart-utils.ts")
    _write(PRICING_PATH, FIXED_PRICING, "fixed pricing.ts")


def restore_clean() -> None:
    _write(PRICING_PATH, FIXED_PRICING, "fixed pricing.ts")
    _write(CART_UTILS_PATH, FIXED_CART_UTILS, "fixed cart-utils.ts")


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python restore_fixture.py [coupon-buggy|quantity-buggy|clean|buggy|fixed]")
        return 1
    target = sys.argv[1].lower()
    if target in ("coupon-buggy", "buggy"):
        restore_coupon_buggy()
        return 0
    elif target == "quantity-buggy":
        restore_quantity_buggy()
        return 0
    elif target in ("clean", "fixed"):
        restore_clean()
        return 0
    else:
        print(f"Unknown target: {target}. Use 'coupon-buggy', 'quantity-buggy', or 'clean'.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
