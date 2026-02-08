'use client';

import React from 'react';
import { useAuth } from '../../hooks/use-auth';
import { useRouter } from 'next/navigation';
import { useEffect, ReactNode } from 'react';

interface ProtectedRouteProps {
  children: ReactNode;
  fallback?: ReactNode;
}

export default function ProtectedRoute({ children, fallback }: ProtectedRouteProps) {
  const { user, isLoading: loading } = useAuth();
  const router = useRouter();

  // If user is not loaded yet, show loading state
  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  // If user is not authenticated, redirect to sign-in
  if (!user) {
    if (typeof window !== 'undefined') {
      router.push('/sign-in');
    }
    return fallback || null;
  }

  // User is authenticated, render the protected content
  return <>{children}</>;
}