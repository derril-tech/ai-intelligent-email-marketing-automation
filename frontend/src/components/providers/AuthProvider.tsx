'use client';

import { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { User } from '@/types';

interface AuthContextType {
  user: User | null;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  isLoading: boolean;
  isAuthenticated: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export function AuthProvider({ children }: AuthProviderProps) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    // Check for stored authentication
    checkAuth();
  }, []);

  const checkAuth = async () => {
    try {
      const token = localStorage.getItem('access_token');
      if (token) {
        // TODO: Validate token and get user info from API
        // For now, we'll use mock data
        const mockUser: User = {
          id: '1',
          email: 'john.doe@skymail.ai',
          firstName: 'John',
          lastName: 'Doe',
          role: 'admin',
          organizationId: '1',
          createdAt: '2024-01-01T00:00:00Z',
          updatedAt: '2024-01-15T10:30:00Z',
          lastLoginAt: '2024-01-15T09:00:00Z',
          isActive: true,
          preferences: {
            theme: 'dark',
            timezone: 'America/New_York',
            language: 'en',
            notifications: {
              email: true,
              push: true,
              campaignUpdates: true,
              subscriberActivity: false,
              systemAlerts: true
            },
            dashboard: {
              defaultView: 'overview',
              widgets: ['campaigns', 'subscribers', 'analytics'],
              refreshInterval: 300
            }
          }
        };
        setUser(mockUser);
      }
    } catch (error) {
      console.error('Auth check failed:', error);
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
    } finally {
      setIsLoading(false);
    }
  };

  const login = async (email: string, password: string) => {
    try {
      setIsLoading(true);
      
      // TODO: Replace with actual API call
      // const response = await fetch('/api/v1/auth/login', {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({ email, password }),
      // });
      
      // Mock login for now
      if (email === 'admin@skymail.ai' && password === 'admin123') {
        const mockUser: User = {
          id: '1',
          email: 'admin@skymail.ai',
          firstName: 'Admin',
          lastName: 'User',
          role: 'admin',
          organizationId: '1',
          createdAt: '2024-01-01T00:00:00Z',
          updatedAt: '2024-01-15T10:30:00Z',
          lastLoginAt: new Date().toISOString(),
          isActive: true,
          preferences: {
            theme: 'dark',
            timezone: 'America/New_York',
            language: 'en',
            notifications: {
              email: true,
              push: true,
              campaignUpdates: true,
              subscriberActivity: false,
              systemAlerts: true
            },
            dashboard: {
              defaultView: 'overview',
              widgets: ['campaigns', 'subscribers', 'analytics'],
              refreshInterval: 300
            }
          }
        };
        
        localStorage.setItem('access_token', 'mock_jwt_token');
        localStorage.setItem('refresh_token', 'mock_refresh_token');
        setUser(mockUser);
      } else {
        throw new Error('Invalid credentials');
      }
    } catch (error) {
      console.error('Login failed:', error);
      throw error;
    } finally {
      setIsLoading(false);
    }
  };

  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    setUser(null);
  };

  const value = {
    user,
    login,
    logout,
    isLoading,
    isAuthenticated: !!user,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
