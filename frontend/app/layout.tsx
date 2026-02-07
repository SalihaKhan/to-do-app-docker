import '@/styles/globals.css'
import { AuthProvider } from '@/contexts/AuthContext';
import { ThemeProvider } from '@/contexts/ThemeContext';
import MainLayout from '@/components/layout/MainLayout';
import Script from 'next/script';

export const metadata = {
  title: 'My-Todos',
  description: 'A modern, dark-themed todo application',
}

// Function to get the initial theme script
function getThemeScript() {
  return `
    (function() {
      // Check for stored theme in localStorage
      const storedTheme = localStorage.getItem('theme');

      if (storedTheme) {
        // If user has manually set a theme, use that
        if (storedTheme === 'dark') {
          document.documentElement.classList.add('dark');
        } else {
          document.documentElement.classList.remove('dark');
        }
      } else {
        // Otherwise, detect system preference
        const systemPrefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        if (systemPrefersDark) {
          document.documentElement.classList.add('dark');
        } else {
          document.documentElement.classList.remove('dark');
        }
      }
    })();
  `;
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        <Script
          id="theme-script"
          strategy="beforeInteractive"
          dangerouslySetInnerHTML={{ __html: getThemeScript() }}
        />
      </head>
      <body className="antialiased min-h-screen bg-background text-foreground flex flex-col min-h-screen transition-colors duration-300 ease-in-out">
        <AuthProvider>
          <ThemeProvider>
            <MainLayout>
              {children}
            </MainLayout>
          </ThemeProvider>
        </AuthProvider>
      </body>
    </html>
  )
}