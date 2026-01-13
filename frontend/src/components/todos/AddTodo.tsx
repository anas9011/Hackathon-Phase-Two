'use client';

import { useState } from 'react';
import { api } from '@/lib/api';

interface AddTodoProps {
  onTodoAdded: () => void;
}

export function AddTodo({ onTodoAdded }: AddTodoProps) {
  const [title, setTitle] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      setError('Title is required');
      return;
    }

    if (title.length > 200) {
      setError('Title must be 200 characters or less');
      return;
    }

    setIsLoading(true);
    setError('');
    try {
      await api.createTodo({ title });
      setTitle(''); // Clear the input after successful creation
      onTodoAdded(); // Parent will refresh the entire list
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create todo');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: '1.5rem' }}>
      <div style={{ display: 'flex', gap: '0.5rem' }}>
        <input
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="What needs to be done?"
          style={{
            flex: 1,
            padding: '0.75rem 1rem',
            fontSize: '1rem',
            border: '1px solid #ddd',
            borderRadius: '8px',
            outline: 'none',
            transition: 'border-color 0.2s'
          }}
          disabled={isLoading}
        />
        <button
          type="submit"
          disabled={isLoading || !title.trim()}
          style={{
            padding: '0.75rem 1.5rem',
            fontSize: '1rem',
            fontWeight: '500',
            backgroundColor: '#2563eb',
            color: 'white',
            border: 'none',
            borderRadius: '8px',
            cursor: isLoading || !title.trim() ? 'not-allowed' : 'pointer',
            opacity: isLoading || !title.trim() ? 0.6 : 1,
            transition: 'opacity 0.2s'
          }}
        >
          {isLoading ? 'Adding...' : 'Add'}
        </button>
      </div>
      {error && (
        <p style={{
          color: '#dc2626',
          fontSize: '0.875rem',
          marginTop: '0.5rem',
          margin: '0.5rem 0 0 0'
        }}>
          {error}
        </p>
      )}
    </form>
  );
}
