export interface CartItem {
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
