'use client';

import React, { useState } from 'react';
import { useUser } from '@/lib/useUser';

interface LayoutProps {
  children: React.ReactNode;
  onNavigate: (page: 'practice' | 'statistics') => void;
  currentPage: 'practice' | 'statistics';
}

export const Layout = ({ children, onNavigate, currentPage }: LayoutProps) => {
  const { user } = useUser();

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <h1 className="text-2xl font-bold text-gray-800">English Learning Agent</h1>
          <nav className="space-x-4">
            <button
              onClick={() => onNavigate('practice')}
              className={`px-4 py-2 rounded-lg font-semibold transition ${
                currentPage === 'practice'
                  ? 'bg-blue-500 text-white'
                  : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
              }`}
            >
              Practice
            </button>
            <button
              onClick={() => onNavigate('statistics')}
              className={`px-4 py-2 rounded-lg font-semibold transition ${
                currentPage === 'statistics'
                  ? 'bg-blue-500 text-white'
                  : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
              }`}
            >
              Statistics
            </button>
          </nav>
          <div className="text-gray-600">Welcome, {user?.username}!</div>
        </div>
      </header>
      <main className="container mx-auto px-4 py-8">{children}</main>
    </div>
  );
};
