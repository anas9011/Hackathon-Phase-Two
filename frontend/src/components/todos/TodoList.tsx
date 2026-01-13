'use client';

import { useState, useEffect } from 'react';
import { Todo } from '@/types/api';
import { api } from '@/lib/api';

interface TodoListProps {
  todos: Todo[];
  onTodoUpdated: () => void;
  onTodoDeleted: () => void;
}

export function TodoList({ todos, onTodoUpdated, onTodoDeleted }: TodoListProps) {
  if (todos.length === 0) {
    return (
      <div style={{
        textAlign: 'center',
        padding: '3rem',
        color: '#888'
      }}>
        <p style={{ marginBottom: '0.5rem', fontSize: '1.1rem' }}>No todos yet</p>
        <p style={{ fontSize: '0.9rem' }}>Add your first todo above to get started!</p>
      </div>
    );
  }

  return (
    <ul style={{ listStyle: 'none', margin: 0, padding: 0 }}>
      {todos.map((todo) => (
        <TodoItem
          key={todo.id}
          todo={todo}
          onUpdated={onTodoUpdated}
          onDeleted={onTodoDeleted}
        />
      ))}
    </ul>
  );
}

interface TodoItemProps {
  todo: Todo;
  onUpdated: () => void;
  onDeleted: () => void;
}

function TodoItem({ todo, onUpdated, onDeleted }: TodoItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [editTitle, setEditTitle] = useState(todo.title);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  // ⚡ Fix: Reset editTitle when backend data changes
  useEffect(() => {
    setEditTitle(todo.title);
  }, [todo.title]);

  const handleToggle = async () => {
    setIsLoading(true);
    setError('');
    try {
      await api.toggleTodo(todo.id);
      // The parent will refresh the entire list, so no need to update local state
      onUpdated();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update');
    } finally {
      setIsLoading(false);
    }
  };

  const handleSave = async () => {
    if (!editTitle.trim()) {
      setError('Title cannot be empty');
      return;
    }
    if (editTitle.length > 200) {
      setError('Title must be 200 characters or less');
      return;
    }

    setIsLoading(true);
    setError('');
    try {
      await api.updateTodo(todo.id, { title: editTitle });
      setIsEditing(false);
      onUpdated(); // Parent will refresh the entire list
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update');
    } finally {
      setIsLoading(false);
    }
  };

  const handleDelete = async () => {
    if (!confirm('Are you sure you want to delete this todo?')) return;
    setIsLoading(true);
    setError('');
    try {
      await api.deleteTodo(todo.id);
      onDeleted(); // Parent will refresh the entire list
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete');
    } finally {
      setIsLoading(false);
    }
  };

  const handleCancel = () => {
    setEditTitle(todo.title);
    setIsEditing(false);
    setError('');
  };

  return (
    <li
      style={{
        display: 'flex',
        alignItems: 'center',
        gap: '0.75rem',
        padding: '1rem',
        borderBottom: '1px solid #f0f0f0',
        backgroundColor: todo.is_complete ? '#fafafa' : 'white',
        transition: 'background-color 0.2s'
      }}
    >
      <input
        type="checkbox"
        checked={todo.is_complete}
        onChange={handleToggle}
        disabled={isLoading || isEditing}
        style={{
          width: '20px',
          height: '20px',
          cursor: (isLoading || isEditing) ? 'not-allowed' : 'pointer',
          accentColor: '#2563eb'
        }}
      />

      {isEditing ? (
        <div style={{ flex: 1, display: 'flex', gap: '0.5rem' }}>
          <input
            type="text"
            value={editTitle}
            onChange={(e) => setEditTitle(e.target.value)}
            style={{
              flex: 1,
              padding: '0.5rem 0.75rem',
              fontSize: '1rem',
              border: '1px solid #ddd',
              borderRadius: '6px',
              outline: 'none'
            }}
            disabled={isLoading}
            autoFocus
          />
          <button
            onClick={handleSave}
            disabled={isLoading}
            style={{
              padding: '0.5rem 1rem',
              fontSize: '0.875rem',
              fontWeight: '500',
              backgroundColor: '#2563eb',
              color: 'white',
              border: 'none',
              borderRadius: '6px',
              cursor: isLoading ? 'not-allowed' : 'pointer'
            }}
          >
            Save
          </button>
          <button
            onClick={handleCancel}
            disabled={isLoading}
            style={{
              padding: '0.5rem 1rem',
              fontSize: '0.875rem',
              fontWeight: '500',
              backgroundColor: '#888',
              color: 'white',
              border: 'none',
              borderRadius: '6px',
              cursor: isLoading ? 'not-allowed' : 'pointer'
            }}
          >
            Cancel
          </button>
        </div>
      ) : (
        <>
          <span
            style={{
              flex: 1,
              textDecoration: todo.is_complete ? 'line-through' : 'none',
              color: todo.is_complete ? '#999' : '#333',
              fontSize: '1rem'
            }}
          >
            {todo.title}
          </span>
          <div style={{ display: 'flex', gap: '0.5rem' }}>
            <button
              onClick={() => setIsEditing(true)}
              disabled={isLoading}
              style={{
                padding: '0.5rem 1rem',
                fontSize: '0.875rem',
                fontWeight: '500',
                backgroundColor: '#888',
                color: 'white',
                border: 'none',
                borderRadius: '6px',
                cursor: isLoading ? 'not-allowed' : 'pointer'
              }}
            >
              Edit
            </button>
            <button
              onClick={handleDelete}
              disabled={isLoading}
              style={{
                padding: '0.5rem 1rem',
                fontSize: '0.875rem',
                fontWeight: '500',
                backgroundColor: '#dc2626',
                color: 'white',
                border: 'none',
                borderRadius: '6px',
                cursor: isLoading ? 'not-allowed' : 'pointer'
              }}
            >
              Delete
            </button>
          </div>
        </>
      )}

      {error && (
        <p style={{
          color: '#dc2626',
          fontSize: '0.875rem',
          width: '100%',
          margin: '0.5rem 0 0 0'
        }}>
          {error}
        </p>
      )}
    </li>
  );
}

