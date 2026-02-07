// lib/api.ts
import { isTokenExpired } from './auth';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Helper function to get the JWT token from localStorage
const getAuthToken = (): string | null => {
  if (typeof window !== 'undefined') {
    return localStorage.getItem('token');
  }
  return null;
};

// Helper function to create headers with JWT token
const getAuthHeaders = (): Record<string, string> => {
  const token = getAuthToken();
  return {
    'Content-Type': 'application/json',
    ...(token && { 'Authorization': `Bearer ${token}` }),
  };
};

// Generic API request function
export const apiRequest = async (endpoint: string, options: RequestInit = {}) => {
  const token = getAuthToken();

  // Check if token exists and is expired before making the request
  if (token && isTokenExpired(token)) {
    if (typeof window !== 'undefined') {
      // Clear the expired token
      localStorage.removeItem('token');
      localStorage.removeItem('email');
      localStorage.removeItem('name');
      // Redirect to login
      window.location.href = '/auth/login';
    }
    throw new Error('Session expired: Please log in again');
  }

  const url = `${API_BASE_URL}${endpoint}`;
  const headers = getAuthHeaders();

  const config: RequestInit = {
    headers: {
      ...headers,
      ...options.headers,
    },
    ...options,
  };

  const response = await fetch(url, config);

  // If the response is 401 (Unauthorized) or 403 (Forbidden), redirect to login
  if (response.status === 401 || response.status === 403) {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token');
      localStorage.removeItem('email');
      localStorage.removeItem('name');
      window.location.href = '/auth/login';
    }
    throw new Error('Unauthorized: Please log in again');
  }

  if (!response.ok) {
    const contentType = response.headers.get('content-type');
    let errorData = {};

    if (contentType && contentType.includes('application/json')) {
      errorData = await response.json().catch(() => ({}));
    } else {
      // If not JSON, create a generic error
      errorData = { detail: `API request failed: ${response.status}` };
    }

    throw new Error(errorData['detail'] || errorData['message'] || `API request failed: ${response.status}`);
  }

  return response.json();
};

// Authentication API functions
export const authAPI = {
  login: async (email: string, password: string) => {
    return apiRequest('/api/v1/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
  },

  signup: async (email: string, password: string, name: string) => {
    return apiRequest('/api/v1/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password, name }), // Backend expects email, password, and name
    });
  },

  logout: () => {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token');
    }
  },

  getProfile: async () => {
    return apiRequest('/api/v1/auth/profile');
  },

  refreshToken: async (refreshToken: string) => {
    return apiRequest('/api/v1/auth/refresh', {
      method: 'POST',
      body: JSON.stringify({ refresh_token: refreshToken }),
    });
  },
};

// User API functions
export const userAPI = {
  getProfile: async () => {
    return apiRequest('/api/v1/users/me');
  },

  updateProfile: async (userData: { name?: string; email?: string }) => {
    return apiRequest('/api/v1/users/me', {
      method: 'PUT',
      body: JSON.stringify(userData),
    });
  },
};

// Task API functions
export const taskAPI = {
  getAll: async () => {
    return apiRequest('/api/v1/todos');
  },

  getById: async (id: string) => {
    return apiRequest(`/api/v1/todos/${id}`);
  },

  create: async (taskData: { title: string; description?: string; status?: string; priority?: string; due_date?: Date; completed?: boolean }) => {
    // Convert boolean completed to status string if needed
    const requestData = {
      ...taskData,
      status: taskData.completed !== undefined ? (taskData.completed ? 'completed' : 'pending') : taskData.status
    };

    // Remove the completed property since backend expects status
    delete requestData.completed;

    return apiRequest('/api/v1/todos', {
      method: 'POST',
      body: JSON.stringify(requestData),
    });
  },

  update: async (id: string, taskData: { title?: string; description?: string; status?: string; priority?: string; due_date?: Date; completed?: boolean }) => {
    // Convert boolean completed to status string if needed
    const requestData = {
      ...taskData,
      status: taskData.completed !== undefined ? (taskData.completed ? 'completed' : 'pending') : taskData.status
    };

    // Remove the completed property since backend expects status
    delete requestData.completed;

    return apiRequest(`/api/v1/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify(requestData),
    });
  },

  delete: async (id: string) => {
    return apiRequest(`/api/v1/todos/${id}`, {
      method: 'DELETE',
    });
  },

  toggleCompletion: async (id: string, taskData: { completed?: boolean; status?: string }) => {
    // Convert boolean completed to status string if needed
    const requestData = {
      ...taskData,
      status: taskData.completed !== undefined ? (taskData.completed ? 'completed' : 'pending') : taskData.status
    };

    // Remove the completed property since backend expects status
    delete requestData.completed;

    return apiRequest(`/api/v1/todos/${id}/complete`, {
      method: 'PATCH',
      body: JSON.stringify(requestData),
    });
  },
};

// Category API functions
export const categoryAPI = {
  getAll: async () => {
    return apiRequest('/api/v1/categories');
  },

  getById: async (id: string) => {
    return apiRequest(`/api/v1/categories/${id}`);
  },

  create: async (categoryData: { name: string; color: string }) => {
    return apiRequest('/api/v1/categories', {
      method: 'POST',
      body: JSON.stringify(categoryData),
    });
  },

  update: async (id: string, categoryData: { name?: string; color?: string }) => {
    return apiRequest(`/api/v1/categories/${id}`, {
      method: 'PUT',
      body: JSON.stringify(categoryData),
    });
  },

  delete: async (id: string) => {
    return apiRequest(`/api/v1/categories/${id}`, {
      method: 'DELETE',
    });
  },
};

// Task Skill API functions
export const taskSkillAPI = {
  processCommand: async (command: string) => {
    return apiRequest('/api/v1/task-command', {
      method: 'POST',
      body: JSON.stringify({ command }),
    });
  },
};