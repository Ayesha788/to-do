import { useState, useEffect } from 'react';
import { UserSession } from '../lib/types';

/**
 * Custom hook for authentication state management
 */
export const useAuth = () => {
  const [user, setUser] = useState<UserSession | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(true);
  const [isAuthenticated, setIsAuthenticated] = useState<boolean>(false);

  // Check authentication status on mount
  useEffect(() => {
    const checkAuthStatus = () => {
      try {
        const token = localStorage.getItem('jwt_token');
        const userData = localStorage.getItem('user_data');

        if (token && userData) {
          const parsedUserData: UserSession = JSON.parse(userData);

          // Check if token is expired
          const currentTime = new Date().getTime();
          const expiresAtTime = new Date(parsedUserData.expiresAt).getTime();

          if (currentTime < expiresAtTime) {
            setUser(parsedUserData);
            setIsAuthenticated(true);
          } else {
            // Token expired, remove from storage
            localStorage.removeItem('jwt_token');
            localStorage.removeItem('user_data');
            setUser(null);
            setIsAuthenticated(false);
          }
        } else {
          setUser(null);
          setIsAuthenticated(false);
        }
      } catch (error) {
        console.error('Error checking auth status:', error);
        localStorage.removeItem('jwt_token');
        localStorage.removeItem('user_data');
        setUser(null);
        setIsAuthenticated(false);
      } finally {
        setIsLoading(false);
      }
    };

    checkAuthStatus();

    // Set up interval to check token expiration periodically (every minute)
    const interval = setInterval(checkAuthStatus, 60000);

    return () => clearInterval(interval);
  }, []);

  /**
   * Sign in function
   */
  const signIn = async (email: string, password: string) => {
    try {
      // API call to Next.js API route (which will proxy to backend)
      const response = await fetch('/api/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        // Try to get the error message from the response
        let errorMessage = 'Sign in failed';
        try {
          const errorData = await response.json();
          if (errorData.detail) {
            errorMessage = errorData.detail;
          } else if (errorData.message) {
            errorMessage = errorData.message;
          } else if (errorData.error) {
            errorMessage = errorData.error;
          } else {
            errorMessage = JSON.stringify(errorData);
          }
        } catch (parseError) {
          // If we can't parse the error as JSON, try text
          try {
            const errorText = await response.text();
            errorMessage = errorText || `HTTP error! status: ${response.status}`;
          } catch {
            errorMessage = `HTTP error! status: ${response.status}`;
          }
        }

        throw new Error(errorMessage);
      }

      const data = await response.json();

      // Store token in localStorage and cookies - backend returns access_token
      localStorage.setItem('jwt_token', data.access_token);

      // Also set in cookie for server-side middleware
      document.cookie = `jwt_token=${data.access_token}; path=/; max-age=${24 * 60 * 60}; SameSite=Lax`;

      // Create user session object using actual backend response structure
      const userSession: UserSession = {
        id: data.user?.id || 'temp-id',
        email: data.user?.email || email,
        name: data.user?.first_name || email.split('@')[0],
        token: data.access_token,
        expiresAt: new Date(Date.now() + 24 * 60 * 60 * 1000), // 24 hours from now
      };

      // Store user data in localStorage
      localStorage.setItem('user_data', JSON.stringify(userSession));

      setUser(userSession);
      setIsAuthenticated(true);
      return userSession;
    } catch (error) {
      console.error('Sign in error:', error);
      throw error;
    }
  };

  /**
   * Sign up function
   */
  const signUp = async (email: string, password: string, firstName: string, lastName: string = '') => {
    try {
      // API call to Next.js API route (which will proxy to backend)
      const response = await fetch('/api/auth/signup', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          email,
          password,
          first_name: firstName,
          last_name: lastName
        }),
      });

      if (!response.ok) {
        // Try to get the error message from the response
        let errorMessage = 'Sign up failed';
        try {
          const errorData = await response.json();
          if (errorData.detail) {
            errorMessage = errorData.detail;
          } else if (errorData.message) {
            errorMessage = errorData.message;
          } else if (errorData.error) {
            errorMessage = errorData.error;
          }
        } catch (parseError) {
          // If we can't parse the error, keep the default message
        }

        throw new Error(errorMessage);
      }

      const data = await response.json();

      // Store token in localStorage - backend returns access_token
      localStorage.setItem('jwt_token', data.access_token);

      // Create user session object using actual backend response structure
      const userSession: UserSession = {
        id: data.user?.id || 'temp-id',
        email: data.user?.email || email,
        name: data.user?.first_name || firstName,
        token: data.access_token,
        expiresAt: new Date(Date.now() + 24 * 60 * 60 * 1000), // 24 hours from now
      };

      // Store user data in localStorage
      localStorage.setItem('user_data', JSON.stringify(userSession));

      setUser(userSession);
      setIsAuthenticated(true);
      return userSession;
    } catch (error) {
      console.error('Sign up error:', error);
      throw error;
    }
  };

  /**
   * Sign out function
   */
  const signOut = () => {
    localStorage.removeItem('jwt_token');
    localStorage.removeItem('user_data');
    // Clear the cookie as well
    document.cookie = 'jwt_token=; path=/; expires=Thu, 01 Jan 1970 00:00:01 GMT;';
    setUser(null);
    setIsAuthenticated(false);
  };

  /**
   * Get current token
   */
  const getToken = (): string | null => {
    return localStorage.getItem('jwt_token');
  };

  return {
    user,
    isAuthenticated,
    isLoading,
    signIn,
    signUp,
    signOut,
    getToken,
  };
};