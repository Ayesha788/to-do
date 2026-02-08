'use client';

import React from 'react';
import { useParams } from 'next/navigation';
import Link from 'next/link';
import { useTasks } from '../../../../hooks/use-tasks';
import { TaskDisplay } from '../../../../lib/types';
import { useEffect, useState } from 'react';

export default function TaskDetailPage() {
  const params = useParams();
  const id = params?.id as string;
  const { tasks, loading, error, updateTask, deleteTask } = useTasks();
  const [task, setTask] = useState<TaskDisplay | null>(null);
  const [isEditing, setIsEditing] = useState(false);
  const [editForm, setEditForm] = useState({
    title: '',
    description: '',
    completed: false
  });

  useEffect(() => {
    if (tasks.length > 0) {
      const foundTask = tasks.find(t => t.id === id);
      if (foundTask) {
        setTask(foundTask);
        setEditForm({
          title: foundTask.title,
          description: foundTask.description || '',
          completed: foundTask.completed
        });
      }
    }
  }, [tasks, id]);

  const handleEditToggle = () => {
    if (isEditing) {
      // Cancel editing
      setEditForm({
        title: task?.title || '',
        description: task?.description || '',
        completed: task?.completed || false
      });
    }
    setIsEditing(!isEditing);
  };

  const handleSaveEdit = async () => {
    if (task) {
      const success = await updateTask(task.id, {
        title: editForm.title,
        description: editForm.description || undefined,
        completed: editForm.completed
      });

      if (success && task) {
        setTask({
          ...task,
          title: editForm.title,
          description: editForm.description || undefined,
          completed: editForm.completed
        });
        setIsEditing(false);
      }
    }
  };

  const handleDelete = async () => {
    if (task && window.confirm('Are you sure you want to delete this task?')) {
      await deleteTask(task.id);
      // Navigate back to tasks list after deletion
      window.location.href = '/dashboard/tasks';
    }
  };

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value, type } = e.target;
    const val = type === 'checkbox' ? (e.target as HTMLInputElement).checked : value;

    setEditForm(prev => ({
      ...prev,
      [name]: val
    }));
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border-l-4 border-red-400 p-4">
        <p className="text-red-700">{error}</p>
      </div>
    );
  }

  if (!task) {
    return (
      <div className="text-center py-8">
        <h2 className="text-xl font-semibold text-gray-800">Task not found</h2>
        <Link href="/dashboard/tasks" className="text-blue-500 hover:underline mt-4 inline-block">
          Back to Tasks
        </Link>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-gray-800">Task Details</h1>
        <Link href="/dashboard/tasks" className="text-blue-500 hover:underline">
          ← Back to Tasks
        </Link>
      </div>

      {isEditing ? (
        <div className="bg-white shadow rounded-lg p-6 space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Title *</label>
            <input
              type="text"
              name="title"
              value={editForm.title}
              onChange={handleInputChange}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Description</label>
            <textarea
              name="description"
              value={editForm.description}
              onChange={handleInputChange}
              rows={4}
              className="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
            ></textarea>
          </div>

          <div className="flex items-center">
            <input
              type="checkbox"
              id="completed"
              name="completed"
              checked={editForm.completed}
              onChange={handleInputChange}
              className="h-4 w-4 text-blue-600 rounded focus:ring-blue-500"
            />
            <label htmlFor="completed" className="ml-2 block text-sm text-gray-700">
              Mark as completed
            </label>
          </div>

          <div className="flex space-x-3 pt-4">
            <button
              onClick={handleSaveEdit}
              className="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded-md transition-colors duration-200"
            >
              Save
            </button>
            <button
              onClick={handleEditToggle}
              className="bg-gray-300 hover:bg-gray-400 text-gray-800 px-4 py-2 rounded-md transition-colors duration-200"
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <div className="bg-white shadow rounded-lg p-6">
          <div className="flex justify-between items-start mb-6">
            <h2 className={`text-xl font-semibold ${task.completed ? 'line-through text-gray-500' : 'text-gray-800'}`}>
              {task.title}
            </h2>
            <div className="flex space-x-2">
              <button
                onClick={handleEditToggle}
                className="text-blue-500 hover:text-blue-700"
              >
                Edit
              </button>
              <button
                onClick={handleDelete}
                className="text-red-500 hover:text-red-700"
              >
                Delete
              </button>
            </div>
          </div>

          {task.description && (
            <div className="mb-6">
              <h3 className="text-sm font-medium text-gray-700 mb-1">Description</h3>
              <p className="text-gray-600">{task.description}</p>
            </div>
          )}

          <div className="grid grid-cols-2 gap-4 text-sm">
            <div>
              <h3 className="text-sm font-medium text-gray-700">Status</h3>
              <p className={task.completed ? 'text-green-600 font-medium' : 'text-yellow-600 font-medium'}>
                {task.completed ? 'Completed' : 'Pending'}
              </p>
            </div>
            <div>
              <h3 className="text-sm font-medium text-gray-700">Created</h3>
              <p className="text-gray-600">{new Date(task.createdAt).toLocaleString()}</p>
            </div>
            <div>
              <h3 className="text-sm font-medium text-gray-700">Updated</h3>
              <p className="text-gray-600">{new Date(task.updatedAt).toLocaleString()}</p>
            </div>
            <div>
              <h3 className="text-sm font-medium text-gray-700">ID</h3>
              <p className="text-gray-600 text-xs font-mono">{task.id}</p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}