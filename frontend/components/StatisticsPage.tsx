'use client';

import React, { useState, useEffect } from 'react';
import { statisticsAPI } from '@/lib/api';
import { useUser } from '@/lib/useUser';
import { LineChart, Line, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface StatisticsData {
  total_practices: number;
  error_trends: Array<{ error_type: string; count: number; percentage: number }>;
  score_trends: Array<{ date: string; average_score: number }>;
  average_score: number;
}

export const StatisticsPage = () => {
  const { user } = useUser();
  const [statistics, setStatistics] = useState<StatisticsData | null>(null);
  const [period, setPeriod] = useState('all');
  const [loading, setLoading] = useState(false);

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8'];

  useEffect(() => {
    fetchStatistics();
  }, [period, user]);

  const fetchStatistics = async () => {
    if (!user) return;
    setLoading(true);

    try {
      const response = await statisticsAPI.getStatistics(user.id, period);
      setStatistics(response.data);
    } catch (error) {
      console.error('Failed to fetch statistics:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="text-center py-8">Loading statistics...</div>;
  }

  if (!statistics) {
    return <div className="text-center py-8">No statistics available yet.</div>;
  }

  return (
    <div className="space-y-8">
      {/* Period Filter */}
      <div className="flex gap-4 mb-6">
        <button
          onClick={() => setPeriod('all')}
          className={`px-4 py-2 rounded-lg font-semibold ${
            period === 'all'
              ? 'bg-blue-500 text-white'
              : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
          }`}
        >
          All Time
        </button>
        <button
          onClick={() => setPeriod('month')}
          className={`px-4 py-2 rounded-lg font-semibold ${
            period === 'month'
              ? 'bg-blue-500 text-white'
              : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
          }`}
        >
          Last Month
        </button>
        <button
          onClick={() => setPeriod('week')}
          className={`px-4 py-2 rounded-lg font-semibold ${
            period === 'week'
              ? 'bg-blue-500 text-white'
              : 'bg-gray-200 text-gray-800 hover:bg-gray-300'
          }`}
        >
          Last Week
        </button>
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-2 gap-4">
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-gray-600 text-sm font-semibold">Total Practices</h3>
          <p className="text-3xl font-bold text-blue-500">{statistics.total_practices}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-gray-600 text-sm font-semibold">Average Score</h3>
          <p className="text-3xl font-bold text-green-500">{statistics.average_score}/100</p>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Error Trends Pie Chart */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">Error Type Distribution</h3>
          {statistics.error_trends.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={statistics.error_trends}
                  dataKey="count"
                  nameKey="error_type"
                  cx="50%"
                  cy="50%"
                  outerRadius={80}
                  label
                >
                  {statistics.error_trends.map((_, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip formatter={(value) => `${value}`} />
              </PieChart>
            </ResponsiveContainer>
          ) : (
            <p className="text-gray-500 text-center py-8">No error data available</p>
          )}
        </div>

        {/* Score Trends Line Chart */}
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">Score Trends</h3>
          {statistics.score_trends.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={statistics.score_trends}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis
                  dataKey="date"
                  tick={{ fontSize: 12 }}
                  interval={Math.floor(statistics.score_trends.length / 5)}
                />
                <YAxis domain={[0, 100]} />
                <Tooltip />
                <Line
                  type="monotone"
                  dataKey="average_score"
                  stroke="#8884d8"
                  dot={{ r: 3 }}
                  isAnimationActive={false}
                />
              </LineChart>
            </ResponsiveContainer>
          ) : (
            <p className="text-gray-500 text-center py-8">No score data available</p>
          )}
        </div>
      </div>

      {/* Error Details Table */}
      {statistics.error_trends.length > 0 && (
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-4">Error Breakdown</h3>
          <table className="w-full">
            <thead>
              <tr className="border-b">
                <th className="text-left py-2">Error Type</th>
                <th className="text-center py-2">Count</th>
                <th className="text-right py-2">Percentage</th>
              </tr>
            </thead>
            <tbody>
              {statistics.error_trends.map((trend, idx) => (
                <tr key={idx} className="border-b hover:bg-gray-50">
                  <td className="py-2">{trend.error_type}</td>
                  <td className="text-center py-2">{trend.count}</td>
                  <td className="text-right py-2">{trend.percentage}%</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
};
