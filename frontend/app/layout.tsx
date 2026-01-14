import '@/styles/globals.css'
import { AuthProvider } from '@/contexts/AuthContext';

export const metadata = {
  title: 'Todo App',
  description: 'A full-featured todo application',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="antialiased min-h-screen bg-slate-50">
        <AuthProvider>
          {children}
        </AuthProvider>
      </body>
    </html>
  )
}