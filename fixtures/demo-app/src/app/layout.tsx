import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "AutoQA Demo Shop",
  description: "Seeded demo application for AutoQA closed-loop testing",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-slate-50 text-slate-900 min-h-screen">
        <div className="max-w-3xl mx-auto p-6">
          <header className="mb-8">
            <h1 className="text-2xl font-bold">AutoQA Demo Shop</h1>
            <p className="text-slate-500 text-sm mt-1">
              Seeded catalog for automated testing
            </p>
          </header>
          {children}
        </div>
      </body>
    </html>
  );
}
