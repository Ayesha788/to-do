'use client';

import React from 'react';
import Link from 'next/link';
import { useAuth } from '../../hooks/use-auth';
import TaskList from '../../components/tasks/task-list';
import { Suspense } from 'react';

export default function DashboardPage() {
  const { user } = useAuth();

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-800">Welcome, {user?.name || user?.email}</h1>
        <Link
          href="/dashboard/tasks"
          className="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded-md transition-colors duration-200"
        >
          Manage Tasks
        </Link>
      </div>

      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-lg font-medium text-gray-800 mb-4">Your Tasks</h2>
        <Suspense fallback={<div>Loading tasks...</div>}>
          <TaskList />
        </Suspense>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-md font-medium text-gray-800">Total Tasks</h3>
          <p className="text-2xl font-bold text-gray-900">0</p>
        </div>
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-md font-medium text-gray-800">Completed</h3>
          <p className="text-2xl font-bold text-green-600">0</p>
        </div>
        <div className="bg-white shadow rounded-lg p-6">
          <h3 className="text-md font-medium text-gray-800">Pending</h3>
          <p className="text-2xl font-bold text-yellow-600">0</p>
        </div>
      </div>
    </div>
  );
}