export interface Product {
  id: string;
  name: string;
  priceVnd: number;
}

export const PRODUCTS: Product[] = [
  { id: "p1", name: "Wireless Mouse", priceVnd: 80000 },
  { id: "p2", name: "USB Keyboard", priceVnd: 120000 },
  { id: "p3", name: "HD Monitor", priceVnd: 350000 },
  { id: "p4", name: "Webcam", priceVnd: 100000 },
  { id: "p5", name: "Headset", priceVnd: 50000 },
  { id: "p6", name: "Mouse Pad", priceVnd: 30000 },
];
