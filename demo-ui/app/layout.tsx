import './globals.css'
import type { Metadata } from 'next'

export const metadata: Metadata = {
  title: 'CrisisVision - Emergency Response Prototype',
  description: 'AI-powered emergency response orchestration prototype',
  icons: {
    icon: '/favicon.svg',
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
