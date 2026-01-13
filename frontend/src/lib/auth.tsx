/**
 * Authentication context and utilities.
 */
'use client';

import { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { useRouter } from 'next/navigation';
import { api } from '@/lib/api';
import { User } from '@/types/api';

interface AuthContextType {
  user: User | null;
  token: string | null;
  isLoading: boolean;
  signin: (email: string, password: string) => Promise<void>;
  signup: (email: string, password: string) => Promise<void>;
  signout: () => Promise<void>;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const router = useRouter();

  // Check for existing session on mount
  useEffect(() => {
    const storedToken = localStorage.getItem('auth_token');
    if (storedToken) {
      setToken(storedToken);
      api.setToken(storedToken);
      api.getMe()
        .then(setUser)
        .catch(() => {
          // Token invalid, clear storage
          localStorage.removeItem('auth_token');
          setToken(null);
          setUser(null);
        })
        .finally(() => setIsLoading(false));
    } else {
      setIsLoading(false);
    }
  }, []);

  const signin = async (email: string, password: string) => {
    const response = await api.signin({ email, password });
    setUser(response.user);
    setToken(response.token);
    api.setToken(response.token);
    localStorage.setItem('auth_token', response.token);
    router.push('/todos');
  };

  const signup = async (email: string, password: string) => {
    const response = await api.signup({ email, password });
    // Auto signin after signup
    await signin(email, password);
  };

  const signout = async () => {
    try {
      await api.signout();
    } catch {
      // Ignore signout errors
    }
    setUser(null);
    setToken(null);
    api.setToken(null);
    localStorage.removeItem('auth_token');
    router.push('/signin');
  };

  return (
    <AuthContext.Provider value={{ user, token, isLoading, signin, signup, signout }}>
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
