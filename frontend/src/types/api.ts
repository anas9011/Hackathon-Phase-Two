/**
 * TypeScript type definitions for API responses.
 */

export interface User {
  id: string;
  email: string;
  created_at: string;
}

export interface Todo {
  id: string;
  user_id: string;
  title: string;
  is_complete: boolean;
  created_at: string;
  updated_at: string;
}

export interface TodoListResponse {
  todos: Todo[];
  total: number;
}

export interface SignupRequest {
  email: string;
  password: string;
}

export interface SigninRequest {
  email: string;
  password: string;
}

export interface AuthResponse {
  user: User;
  token: string;
}

export interface CreateTodoRequest {
  title: string;
}

export interface UpdateTodoRequest {
  title: string;
}

export interface ToggleCompleteResponse {
  id: string;
  is_complete: boolean;
  updated_at: string;
}

export interface ApiError {
  detail: string;
}
