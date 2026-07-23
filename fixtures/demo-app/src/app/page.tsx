"use client";

import { useState } from "react";
import { PRODUCTS } from "@/data/products";
import { formatVnd } from "@/lib/pricing";

export default function HomePage() {
  const [cart, setCart] = useState<Record<string, number>>({});

  const addToCart = (id: string) => {
    setCart((prev) => ({ ...prev, [id]: (prev[id] ?? 0) + 1 }));
  };

  const subtotal = PRODUCTS.reduce(
    (sum, p) => sum + p.priceVnd * (cart[p.id] ?? 0),
    0
  );
  const itemCount = Object.values(cart).reduce((a, b) => a + b, 0);

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Product Catalog</h2>
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-6">
        {PRODUCTS.map((p) => (
          <div
            key={p.id}
            className="border rounded-lg p-4 bg-white shadow-sm"
            data-testid={`product-${p.id}`}
          >
            <h3 className="font-medium">{p.name}</h3>
            <p className="text-slate-600 mt-1" data-testid={`price-${p.id}`}>
              {formatVnd(p.priceVnd)}
            </p>
            <button
              className="mt-3 px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
              onClick={() => addToCart(p.id)}
              data-testid={`add-${p.id}`}
            >
              Add to Cart
            </button>
          </div>
        ))}
      </div>

      <div className="border-t pt-4 flex items-center justify-between">
        <div>
          <p className="text-sm text-slate-500">
            Items in cart: {itemCount}
          </p>
          <p className="text-lg font-semibold" data-testid="subtotal">
            Subtotal: {formatVnd(subtotal)}
          </p>
        </div>
        <a
          href="/checkout"
          className="px-6 py-3 bg-green-600 text-white rounded hover:bg-green-700"
          data-testid="go-checkout"
        >
          Checkout
        </a>
      </div>
    </div>
  );
}
