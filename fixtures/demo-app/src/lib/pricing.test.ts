import { describe, it, expect } from "vitest";
import {
  calculateDiscount,
  COUPON_CODE,
  COUPON_DISCOUNT_RATE,
  formatVnd,
} from "@/lib/pricing";

describe("formatVnd", () => {
  it("formats amounts with VND suffix", () => {
    expect(formatVnd(200000)).toBe("200.000 VND");
    expect(formatVnd(0)).toBe("0 VND");
  });
});

describe("calculateDiscount", () => {
  it("returns zero discount for unknown coupon codes", () => {
    const result = calculateDiscount(200000, "UNKNOWN");
    expect(result.discountVnd).toBe(0);
    expect(result.totalVnd).toBe(200000);
  });

  it("applies a discount for SAVE10 coupon code", () => {
    const result = calculateDiscount(200000, COUPON_CODE);
    expect(result.discountVnd).toBeGreaterThan(0);
    expect(result.totalVnd).toBeLessThan(200000);
  });

  it("satisfies the business invariant: discount = subtotal * rate", () => {
    const subtotal = 200000;
    const result = calculateDiscount(subtotal, COUPON_CODE);
    const expectedDiscount = Math.round(subtotal * COUPON_DISCOUNT_RATE);
    expect(result.discountVnd).toBe(expectedDiscount);
    expect(result.totalVnd).toBe(subtotal - expectedDiscount);
  });
});
