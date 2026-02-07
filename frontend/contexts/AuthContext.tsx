// contexts/AuthContext.tsx
'use client';

import React, { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { authAPI } from '@/lib/api';
import { isTokenExpired } from '@/lib/auth';

interface AuthContextType {
  user: any; // In a real app, you'd have a proper User type
  login: (userData: any) => void;
  logout: () => void;
  loading: boolean;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Check if user is logged in on initial load
    const token = localStorage.getItem('token');
    if (token) {
      // Check if the token is expired
      if (isTokenExpired(token)) {
        // Token is expired, clear all auth data
        localStorage.removeItem('token');
        localStorage.removeItem('email');
        localStorage.removeItem('name');
        setUser(null);
      } else {
        try {
          // Decode JWT to get user info
          const tokenParts = token.split('.');
          if (tokenParts.length !== 3) {
            throw new Error('Invalid token format');
          }
          const tokenPayload = tokenParts[1];
          const decodedPayload = JSON.parse(atob(tokenPayload));
          const userInfo = {
            id: decodedPayload.sub,
            email: localStorage.getItem('email') || '', // Get email from localStorage
            name: localStorage.getItem('name') || '', // Get name from localStorage
          };
          setUser(userInfo);
        } catch (error) {
          console.error('Error decoding token', error);
          localStorage.removeItem('token');
          localStorage.removeItem('email');
          localStorage.removeItem('name');
          setUser(null);
        }
      }
    }
    setLoading(false);
  }, []);

  const login = (userData: any) => {
    setUser({
      id: userData.id,
      email: userData.email,
      name: userData.name,
    });
    localStorage.setItem('token', userData.token);
    localStorage.setItem('email', userData.email);
    localStorage.setItem('name', userData.name);
  };

  const logout = () => {
    setUser(null);
    localStorage.removeItem('token');
    localStorage.removeItem('email');
    localStorage.removeItem('name');
  };

  return (
    <AuthContext.Provider value={{ user, login, logout, loading }}>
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