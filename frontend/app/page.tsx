'use client';

import React, { useState } from 'react';
import { useUser } from '@/lib/useUser';
import { UserLogin } from '@/components/UserLogin';
import { Layout } from '@/components/Layout';
import { PracticeInterface } from '@/components/PracticeInterface';
import { StatisticsPage } from '@/components/StatisticsPage';

export default function Home() {
  const { user } = useUser();
  const [currentPage, setCurrentPage] = useState<'practice' | 'statistics'>('practice');

  if (!user) {
    return <UserLogin />;
  }

  return (
    <Layout onNavigate={setCurrentPage} currentPage={currentPage}>
      {currentPage === 'practice' ? <PracticeInterface /> : <StatisticsPage />}
    </Layout>
  );
}
