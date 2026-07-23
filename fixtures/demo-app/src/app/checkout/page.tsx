"use client";

import { useState } from "react";
import { PRODUCTS } from "@/data/products";
import { calculateDiscount, formatVnd } from "@/lib/pricing";
import { calculateCartSubtotal, updateQuantity, type CartItem } from "@/lib/cart-utils";

export default function CheckoutPage() {
  const [items, setItems] = useState<CartItem[]>(
    PRODUCTS.map((p) => ({ id: p.id, priceVnd: p.priceVnd, quantity: p.id === "p1" || p.id === "p2" ? 1 : 0 }))
  );
  const [couponCode, setCouponCode] = useState("");
  const [appliedCode, setAppliedCode] = useState<string | null>(null);

  const subtotal = calculateCartSubtotal(items);

  const discountResult =
    appliedCode !== null
      ? calculateDiscount(subtotal, appliedCode)
      : { code: "", discountVnd: 0, totalVnd: subtotal };

  const applyCoupon = () => {
    setAppliedCode(couponCode.trim());
  };

  const handleQtyChange = (id: string, delta: number) => {
    setItems((prev) => updateQuantity(prev, id, delta));
  };

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Checkout</h2>

      <div className="bg-white border rounded-lg p-4 mb-4">
        <h3 className="font-medium mb-2">Order Summary</h3>
        {items.filter((i) => i.quantity > 0).map((item) => {
          const product = PRODUCTS.find((p) => p.id === item.id);
          if (!product) return null;
          return (
            <div key={item.id} className="flex justify-between items-center py-1 text-sm">
              <span>{product.name}</span>
              <div className="flex items-center gap-2">
                <button
                  className="px-2 py-1 border rounded text-xs"
                  onClick={() => handleQtyChange(item.id, -1)}
                  data-testid={`qty-decrease-${item.id}`}
                >
                  -
                </button>
                <span data-testid={`qty-value-${item.id}`}>{item.quantity}</span>
                <button
                  className="px-2 py-1 border rounded text-xs"
                  onClick={() => handleQtyChange(item.id, 1)}
                  data-testid={`qty-increase-${item.id}`}
                >
                  +
                </button>
              </div>
              <span>{formatVnd(item.priceVnd * item.quantity)}</span>
            </div>
          );
        })}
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
