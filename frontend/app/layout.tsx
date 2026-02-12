import type { Metadata } from 'next';
import { UserProvider } from '@/lib/UserContext';
import { PracticeProvider } from '@/lib/PracticeContext';
import '@/styles/globals.css';

export const metadata: Metadata = {
  title: 'English Learning Agent',
  description: 'AI-powered English learning through sentence translation',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>
        <UserProvider>
          <PracticeProvider>{children}</PracticeProvider>
        </UserProvider>
      </body>
    </html>
  );
}
