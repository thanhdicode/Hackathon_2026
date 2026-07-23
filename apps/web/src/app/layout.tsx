export const metadata = {
  title: 'AutoQA Dashboard',
  description: 'Closed-loop product tester dashboard',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-slate-50 text-slate-900">{children}</body>
    </html>
  )
}
