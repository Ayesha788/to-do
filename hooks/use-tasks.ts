'use client';

import { useState, useEffect } from 'react';
import { TaskDisplay } from '../lib/types';
import { apiClient } from '../lib/api';

export function useTasks() {
  const [tasks, setTasks] = useState<TaskDisplay[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const loadTasks = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.get('/api/v1/tasks/');
      setTasks(response.data);
    } catch (err: any) {
      setError(err.message || 'Failed to load tasks');
      console.error('Error loading tasks:', err);
    } finally {
      setLoading(false);
    }
  };

  const createTask = async (taskData: { title: string; description?: string }) => {
    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.post('/api/v1/tasks/', taskData);

      // Refresh the task list from server to ensure consistency
      await loadTasks();

      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to create task');
      console.error('Error creating task:', err);
      return false;
    } finally {
      setLoading(false);
    }
  };

  const updateTask = async (id: string, taskData: Partial<TaskDisplay>) => {
    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.put(`/api/v1/tasks/${id}`, taskData);

      // Refresh the task list from server to ensure consistency
      await loadTasks();

      return true;
    } catch (err: any) {
      setError(err.message || 'Failed to update task');
      console.error('Error updating task:', err);
      return false;
    } finally {
      setLoading(false);
    }
  };

  const toggleTaskCompletion = async (id: string, completed: boolean) => {
    setError(null);

    try {
      const response = await apiClient.patch(`/api/v1/tasks/${id}/complete`, {
        completed
      });

      // Update the task in local state
      setTasks(prev => prev.map(task => task.id === id ? response.data : task));
    } catch (err: any) {
      setError(err.message || 'Failed to update task completion');
      console.error('Error toggling task completion:', err);
    }
  };

  const deleteTask = async (id: string) => {
    setError(null);

    try {
      await apiClient.delete(`/api/v1/tasks/${id}`);

      // Refresh the task list from server to ensure consistency
      await loadTasks();
    } catch (err: any) {
      setError(err.message || 'Failed to delete task');
      console.error('Error deleting task:', err);
    }
  };

  return {
    tasks,
    loading,
    error,
    loadTasks,
    createTask,
    updateTask,
    toggleTaskCompletion,
    deleteTask
  };
}