/**
 * API client for backend communication.
 * Provides typed API calls with authentication token injection.
 */
import {
  Todo,
  TodoListResponse,
  SignupRequest,
  SigninRequest,
  AuthResponse,
  CreateTodoRequest,
  UpdateTodoRequest,
  ToggleCompleteResponse,
  ApiError,
} from '@/types/api';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

class ApiClient {
  private token: string | null = null;

  setToken(token: string | null) {
    this.token = token;
  }

  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const headers: HeadersInit = {
      'Content-Type': 'application/json',
      ...options.headers,
    };

    if (this.token) {
      (headers as Record<string, string>)['Authorization'] = `Bearer ${this.token}`;
    }

    let response: Response;
    try {
      response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers,
      });
    } catch (networkError) {
      // Handle network errors (server down, CORS, DNS, etc.)
      throw new Error(
        `Unable to connect to server at ${API_BASE_URL}. Please ensure the backend is running.`
      );
    }

    if (!response.ok) {
      let errorMessage = 'An error occurred';
      try {
        const error: ApiError = await response.json();
        errorMessage = error.detail || errorMessage;
      } catch {
        // If response is not JSON, use status text
        errorMessage = response.statusText || errorMessage;
      }
      throw new Error(errorMessage);
    }

    // Handle 204 No Content
    if (response.status === 204) {
      return undefined as T;
    }

    return response.json();
  }

  // Auth endpoints
  async signup(data: SignupRequest): Promise<AuthResponse> {
    return this.request<AuthResponse>('/auth/signup', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async signin(data: SigninRequest): Promise<AuthResponse> {
    return this.request<AuthResponse>('/auth/signin', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async signout(): Promise<void> {
    return this.request('/auth/signout', {
      method: 'POST',
    });
  }

  async getMe(): Promise<{ id: string; email: string; created_at: string }> {
    return this.request('/auth/me');
  }

  // Todo endpoints
  async listTodos(): Promise<TodoListResponse> {
    return this.request<TodoListResponse>('/todos');
  }

  async getTodo(id: string): Promise<Todo> {
    return this.request<Todo>(`/todos/${id}`);
  }

  async createTodo(data: CreateTodoRequest): Promise<Todo> {
    return this.request<Todo>('/todos', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async updateTodo(id: string, data: UpdateTodoRequest): Promise<Todo> {
    return this.request<Todo>(`/todos/${id}`, {
      method: 'PUT',
      body: JSON.stringify(data),
    });
  }

  async deleteTodo(id: string): Promise<void> {
    return this.request(`/todos/${id}`, {
      method: 'DELETE',
    });
  }

  async toggleTodo(id: string): Promise<ToggleCompleteResponse> {
    return this.request<ToggleCompleteResponse>(`/todos/${id}/toggle`, {
      method: 'PATCH',
    });
  }
}

export const api = new ApiClient();
