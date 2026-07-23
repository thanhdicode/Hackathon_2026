import { describe, it, expect } from "vitest";
import { calculateCartSubtotal, updateQuantity, type CartItem } from "@/lib/cart-utils";

describe("calculateCartSubtotal", () => {
  it("returns 0 for empty cart", () => {
    expect(calculateCartSubtotal([])).toBe(0);
  });

  it("calculates subtotal for single item with quantity 1", () => {
    const items: CartItem[] = [{ id: "p1", priceVnd: 80000, quantity: 1 }];
    expect(calculateCartSubtotal(items)).toBe(80000);
  });

  it("calculates subtotal respecting quantity", () => {
    const items: CartItem[] = [
      { id: "p1", priceVnd: 80000, quantity: 2 },
      { id: "p2", priceVnd: 120000, quantity: 1 },
    ];
    expect(calculateCartSubtotal(items)).toBe(280000);
  });

  it("satisfies the business invariant: subtotal = sum(price * qty)", () => {
    const items: CartItem[] = [
      { id: "p1", priceVnd: 100000, quantity: 2 },
    ];
    const expected = items.reduce((sum, i) => sum + i.priceVnd * i.quantity, 0);
    expect(calculateCartSubtotal(items)).toBe(expected);
  });
});

describe("updateQuantity", () => {
  it("increases quantity by delta", () => {
    const items: CartItem[] = [{ id: "p1", priceVnd: 80000, quantity: 1 }];
    const updated = updateQuantity(items, "p1", 1);
    expect(updated[0].quantity).toBe(2);
  });

  it("does not go below zero", () => {
    const items: CartItem[] = [{ id: "p1", priceVnd: 80000, quantity: 0 }];
    const updated = updateQuantity(items, "p1", -1);
    expect(updated[0].quantity).toBe(0);
  });
});
