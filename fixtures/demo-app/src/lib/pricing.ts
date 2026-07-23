export const COUPON_CODE = "SAVE10";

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
