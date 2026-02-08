import axios, { AxiosInstance, InternalAxiosRequestConfig, AxiosResponse } from 'axios';

// Get the API base URL from environment variable
const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000';

// Create axios instance with default configuration
const api: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000, // 10 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add JWT token to all requests
api.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('jwt_token');

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor to handle common error cases
api.interceptors.response.use(
  (response: AxiosResponse) => {
    return response;
  },
  (error) => {
    // Handle 401 Unauthorized errors
    if (error.response?.status === 401) {
      // Remove JWT token from storage
      localStorage.removeItem('jwt_token');
      // Redirect to login page
      window.location.href = '/sign-in';
    }

    return Promise.reject(error);
  }
);

export default api;
export const apiClient = api;

// Task-related API functions
export const taskApi = {
  // Get all tasks for the authenticated user
  getTasks: async (): Promise<AxiosResponse> => {
    return api.get('/api/v1/tasks/');
  },

  // Create a new task
  createTask: async (taskData: { title: string; description?: string; completed?: boolean }): Promise<AxiosResponse> => {
    return api.post('/api/v1/tasks/', taskData);
  },

  // Get a specific task by ID
  getTaskById: async (taskId: string): Promise<AxiosResponse> => {
    return api.get(`/api/v1/tasks/${taskId}`);
  },

  // Update a task
  updateTask: async (taskId: string, taskData: { title?: string; description?: string; completed?: boolean }): Promise<AxiosResponse> => {
    return api.put(`/api/v1/tasks/${taskId}`, taskData);
  },

  // Delete a task
  deleteTask: async (taskId: string): Promise<AxiosResponse> => {
    return api.delete(`/api/v1/tasks/${taskId}`);
  },

  // Toggle task completion status
  toggleTaskCompletion: async (taskId: string, completed: boolean): Promise<AxiosResponse> => {
    return api.patch(`/api/v1/tasks/${taskId}/complete`, { completed });
  },
};

// Health check function
export const healthCheck = async (): Promise<AxiosResponse> => {
  return api.get('/health');
};