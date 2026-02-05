import './globals.css';
import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import { Providers } from './providers';

const inter = Inter({
  subsets: ['latin'],
  display: 'swap'  // Use swap to avoid render blocking
});

export const metadata: Metadata = {
  title: 'Todo App',
  description: 'Secure multi-user todo application',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  // Don't set a default theme class to allow the ThemeProvider to control it
  // Use suppressHydrationWarning to handle any hydration mismatches
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        <Providers>{children}</Providers>
      </body>
    </html>
  );
}