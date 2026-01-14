// lib/api.ts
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
const apiRequest = async (endpoint: string, options: RequestInit = {}) => {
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

  // If the response is 401 (Unauthorized), redirect to login
  if (response.status === 401) {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token');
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
    return apiRequest('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ email, password }),
    });
  },

  signup: async (email: string, password: string) => {
    return apiRequest('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({ email, password }), // Backend expects email and password only
    });
  },

  logout: () => {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('token');
    }
  },

  getProfile: async () => {
    return apiRequest('/api/auth/profile');
  },
};

// Task API functions
export const taskAPI = {
  getAll: async (userId: string) => {
    return apiRequest(`/api/${userId}/tasks`);
  },

  getById: async (userId: string, id: string) => {
    return apiRequest(`/api/${userId}/tasks/${id}`);
  },

  create: async (userId: string, taskData: { title: string; description?: string; completed: boolean }) => {
    return apiRequest(`/api/${userId}/tasks`, {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  },

  update: async (userId: string, id: string, taskData: { title: string; description?: string; completed: boolean }) => {
    return apiRequest(`/api/${userId}/tasks/${id}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  },

  delete: async (userId: string, id: string) => {
    return apiRequest(`/api/${userId}/tasks/${id}`, {
      method: 'DELETE',
    });
  },

  toggleCompletion: async (userId: string, id: string, completed: boolean) => {
    return apiRequest(`/api/${userId}/tasks/${id}/complete`, {
      method: 'PATCH',
      body: JSON.stringify({ completed }),
    });
  },
};

export default apiRequest;