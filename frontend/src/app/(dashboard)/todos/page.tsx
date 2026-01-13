'use client';

import { useState, useEffect, useCallback, useRef } from 'react';
import { Todo } from '@/types/api';
import { api } from '@/lib/api';
import { AddTodo } from '@/components/todos/AddTodo';
import { TodoList } from '@/components/todos/TodoList';

export default function TodosPage() {
  const [todos, setTodos] = useState<Todo[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState('');
  const fetchRequestId = useRef(0);

  const fetchTodos = useCallback(async () => {
    const requestId = ++fetchRequestId.current;
    setIsLoading(true);
    try {
      const response = await api.listTodos();
      if (requestId === fetchRequestId.current) {
        setTodos(response.todos || []);
        setError('');
      }
    } catch (err) {
      if (requestId === fetchRequestId.current) {
        setError(err instanceof Error ? err.message : 'Failed to load todos');
        setTodos([]);
      }
    } finally {
      if (requestId === fetchRequestId.current) {
        setIsLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    fetchTodos();
  }, [fetchTodos]);

  const handleTodoAdded = () => fetchTodos();
  const handleTodoUpdated = () => fetchTodos();
  const handleTodoDeleted = () => fetchTodos();

  return (
    <div style={{ maxWidth: '800px', margin: '0 auto', padding: '1rem' }}>
      <h1 style={{ marginBottom: '1.5rem', fontSize: '1.75rem', fontWeight: 600 }}>
        My Todos
      </h1>

      {error && (
        <div style={{ padding: '1rem', backgroundColor: '#fee', borderRadius: 8, marginBottom: '1rem', color: '#c00' }}>
          <p>{error}</p>
          <button onClick={fetchTodos} style={{ marginTop: 8, padding: '0.5rem 1rem' }}>Retry</button>
        </div>
      )}

      <AddTodo onTodoAdded={handleTodoAdded} />

      {isLoading && todos.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '3rem', color: '#666' }}>
          Loading todos...
        </div>
      ) : (
        <div style={{ backgroundColor: 'white', borderRadius: 12, boxShadow: '0 1px 3px rgba(0,0,0,0.1)', overflow: 'hidden' }}>
          <TodoList todos={todos} onTodoUpdated={handleTodoUpdated} onTodoDeleted={handleTodoDeleted} />
        </div>
      )}
    </div>
  );
}
