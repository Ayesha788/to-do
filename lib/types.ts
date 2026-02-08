// User Session Entity
export interface UserSession {
  id: string; // user identifier from JWT payload
  email: string; // user email
  name?: string; // optional user display name
  token: string; // JWT token for API requests
  expiresAt: Date; // token expiration timestamp
}

// Task Display Entity
export interface TaskDisplay {
  id: string; // UUID from backend
  title: string; // task title, required
  description?: string; // optional task description
  completed: boolean; // completion status
  createdAt: string; // timestamp from backend
  updatedAt: string; // timestamp from backend
  userId: string; // owner ID from backend
}

// Form State Entity
export interface TaskFormState {
  title: string; // input value for task title
  description: string; // input value for task description
  errors: { [key: string]: string | undefined }; // validation errors per field
  isValid: boolean; // overall form validity
}

// API Response Entity
export interface ApiResponse<T = any> {
  success: boolean; // request success status
  data?: T; // response payload
  error?: string; // error message if any
  statusCode?: number; // HTTP status code
}

// Loading State
export interface LoadingState {
  isLoading: boolean; // global loading indicator
  loadingMessage?: string; // optional message to show
}

// Error State
export interface ErrorState {
  hasError: boolean; // whether error exists
  errorMessage: string; // user-friendly error message
  errorType: 'auth' | 'network' | 'validation' | 'server'; // type of error for handling
}

// Auth Context Type
export interface AuthContextType {
  user: UserSession | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  signIn: (email: string, password: string) => Promise<void>;
  signUp: (email: string, password: string, firstName: string, lastName: string) => Promise<void>;
  signOut: () => void;
  getToken: () => string | null;
}

// Task Context Type
export interface TaskContextType {
  tasks: TaskDisplay[];
  loading: boolean;
  error: ErrorState | null;
  createTask: (task: Omit<TaskDisplay, 'id' | 'createdAt' | 'updatedAt' | 'userId'>) => Promise<void>;
  updateTask: (id: string, task: Partial<TaskDisplay>) => Promise<void>;
  deleteTask: (id: string) => Promise<void>;
  toggleTaskCompletion: (id: string) => Promise<void>;
  fetchTasks: () => Promise<void>;
}