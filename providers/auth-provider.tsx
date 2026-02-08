'use client';

import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { UserSession, AuthContextType } from '../lib/types';

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export const AuthProvider = ({ children }: { children: ReactNode }) => {
  const [user, setUser] = useState<UserSession | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  // Check if user is already logged in on initial load
  useEffect(() => {
    const token = localStorage.getItem('jwt_token');
    const userData = localStorage.getItem('user_data');

    if (token && userData) {
      try {
        const parsedUserData: UserSession = JSON.parse(userData);

        // Check if token is expired
        const currentTime = new Date().getTime();
        const expiresAtTime = new Date(parsedUserData.expiresAt).getTime();

        if (currentTime < expiresAtTime) {
          setUser(parsedUserData);
        } else {
          // Token expired, remove from storage
          localStorage.removeItem('jwt_token');
          localStorage.removeItem('user_data');
        }
      } catch (error) {
        console.error('Error parsing user data from localStorage:', error);
        localStorage.removeItem('jwt_token');
        localStorage.removeItem('user_data');
      }
    }

    setIsLoading(false);
  }, []);

  const signIn = async (email: string, password: string) => {
    try {
      // This would be replaced with actual API call to your backend
      // For now, we'll simulate the response
      const response = await fetch('/api/auth/signin', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        throw new Error('Sign in failed');
      }

      const data = await response.json();

      // Store token in localStorage
      localStorage.setItem('jwt_token', data.token);

      // Create user session object
      const userSession: UserSession = {
        id: data.userId || 'temp-id',
        email,
        name: data.name || email.split('@')[0],
        token: data.token,
        expiresAt: new Date(Date.now() + 24 * 60 * 60 * 1000), // 24 hours from now
      };

      // Store user data in localStorage
      localStorage.setItem('user_data', JSON.stringify(userSession));

      setUser(userSession);
    } catch (error) {
      console.error('Sign in error:', error);
      throw error;
    }
  };

  const signUp = async (email: string, password: string, name: string) => {
    try {
      // This would be replaced with actual API call to your backend
      const response = await fetch('/api/auth/signup', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password, name }),
      });

      if (!response.ok) {
        throw new Error('Sign up failed');
      }

      const data = await response.json();

      // Store token in localStorage
      localStorage.setItem('jwt_token', data.token);

      // Create user session object
      const userSession: UserSession = {
        id: data.userId || 'temp-id',
        email,
        name,
        token: data.token,
        expiresAt: new Date(Date.now() + 24 * 60 * 60 * 1000), // 24 hours from now
      };

      // Store user data in localStorage
      localStorage.setItem('user_data', JSON.stringify(userSession));

      setUser(userSession);
    } catch (error) {
      console.error('Sign up error:', error);
      throw error;
    }
  };

  const signOut = () => {
    localStorage.removeItem('jwt_token');
    localStorage.removeItem('user_data');
    setUser(null);
  };

  const getToken = (): string | null => {
    return localStorage.getItem('jwt_token');
  };

  const isAuthenticated = !!user;

  const contextValue: AuthContextType = {
    user,
    isAuthenticated,
    isLoading,
    signIn,
    signUp,
    signOut,
    getToken,
  };

  return (
    <AuthContext.Provider value={contextValue}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};