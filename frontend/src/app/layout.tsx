import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';
import { Providers } from '@/components/providers/Providers';
import { Toaster } from 'react-hot-toast';

// Load Inter font for the application
const inter = Inter({ 
  subsets: ['latin'],
  variable: '--font-inter',
});

// Metadata for SEO and browser
export const metadata: Metadata = {
  title: 'SkyMail AI - Intelligent Email Marketing Automation',
  description: 'Next-generation email marketing and automation system with AI-driven personalization and seamless campaign automation.',
  keywords: 'email marketing, automation, AI, personalization, campaigns',
  authors: [{ name: 'SkyMail AI Team' }],
  viewport: 'width=device-width, initial-scale=1',
  robots: 'index, follow',
  openGraph: {
    title: 'SkyMail AI - Intelligent Email Marketing Automation',
    description: 'Transform your email marketing with AI-powered personalization and automation.',
    type: 'website',
    locale: 'en_US',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'SkyMail AI - Intelligent Email Marketing Automation',
    description: 'Transform your email marketing with AI-powered personalization and automation.',
  },
};

// Root layout component that wraps all pages
export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable}`}>
      <body className={`${inter.className} antialiased bg-gray-50 dark:bg-gray-900`}>
        {/* Global providers for state management, authentication, etc. */}
        <Providers>
          {/* Main application content */}
          <main className="min-h-screen">
            {children}
          </main>
          
          {/* Global toast notifications */}
          <Toaster
            position="top-right"
            toastOptions={{
              duration: 4000,
              style: {
                background: '#363636',
                color: '#fff',
              },
              success: {
                duration: 3000,
                iconTheme: {
                  primary: '#22c55e',
                  secondary: '#fff',
                },
              },
              error: {
                duration: 5000,
                iconTheme: {
                  primary: '#ef4444',
                  secondary: '#fff',
                },
              },
            }}
          />
        </Providers>
      </body>
    </html>
  );
}
