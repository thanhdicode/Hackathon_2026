"use client";

import { useState } from "react";
import { PRODUCTS } from "@/data/products";
import { calculateDiscount, formatVnd } from "@/lib/pricing";

export default function CheckoutPage() {
  const [quantities, setQuantities] = useState<Record<string, number>>({
    p1: 1,
    p2: 1,
  });
  const [couponCode, setCouponCode] = useState("");
  const [appliedCode, setAppliedCode] = useState<string | null>(null);

  const subtotal = PRODUCTS.reduce(
    (sum, p) => sum + p.priceVnd * (quantities[p.id] ?? 0),
    0
  );

  const discountResult =
    appliedCode !== null
      ? calculateDiscount(subtotal, appliedCode)
      : { code: "", discountVnd: 0, totalVnd: subtotal };

  const applyCoupon = () => {
    setAppliedCode(couponCode.trim());
  };

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Checkout</h2>

      <div className="bg-white border rounded-lg p-4 mb-4">
        <h3 className="font-medium mb-2">Order Summary</h3>
        {PRODUCTS.filter((p) => (quantities[p.id] ?? 0) > 0).map((p) => (
          <div key={p.id} className="flex justify-between py-1 text-sm">
            <span>
              {p.name} x{quantities[p.id]}
            </span>
            <span>{formatVnd(p.priceVnd * (quantities[p.id] ?? 0))}</span>
          </div>
        ))}
        <div className="border-t mt-2 pt-2">
          <div
            className="flex justify-between font-semibold"
            data-testid="checkout-subtotal"
          >
            <span>Subtotal</span>
            <span>{formatVnd(subtotal)}</span>
          </div>
        </div>
      </div>

      <div className="bg-white border rounded-lg p-4 mb-4">
        <label
          htmlFor="coupon-input"
          className="block text-sm font-medium mb-2"
        >
          Coupon Code
        </label>
        <div className="flex gap-2">
          <input
            id="coupon-input"
            type="text"
            value={couponCode}
            onChange={(e) => setCouponCode(e.target.value)}
            placeholder="Enter coupon code"
            className="flex-1 border rounded px-3 py-2"
            data-testid="coupon-input"
          />
          <button
            className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
            onClick={applyCoupon}
            data-testid="apply-coupon"
          >
            Apply
          </button>
        </div>
      </div>

      {appliedCode !== null && (
        <div className="bg-white border rounded-lg p-4">
          <h3 className="font-medium mb-2">Payment Summary</h3>
          <div className="flex justify-between py-1" data-testid="discount-row">
            <span>Discount ({appliedCode || "none"})</span>
            <span data-testid="discount-value">
              {formatVnd(discountResult.discountVnd)}
            </span>
          </div>
          <div
            className="flex justify-between py-1 font-bold text-lg border-t mt-2 pt-2"
            data-testid="total-row"
          >
            <span>Total</span>
            <span data-testid="total-value">
              {formatVnd(discountResult.totalVnd)}
            </span>
          </div>
        </div>
      )}

      <div className="mt-4">
        <a href="/" className="text-blue-600 hover:underline">
          ← Back to catalog
        </a>
      </div>
    </div>
  );
}
