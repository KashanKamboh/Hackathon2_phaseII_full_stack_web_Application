'use client';

import { useState } from 'react';
import { CreateTaskRequest, Task } from '@/types/task';
import { taskService } from '@/lib/task-service';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';

interface TaskFormProps {
  userId: string;
  onTaskAdded: (newTask: Task) => void;
  onCancel: () => void;
}

export function TaskForm({ userId, onTaskAdded, onCancel }: TaskFormProps) {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (!title.trim()) {
      setError('Title is required');
      return;
    }

    setLoading(true);
    try {
      const newTask = await taskService.createTask(userId, {
        title: title.trim(),
        description: description.trim() || undefined,
      });

      if (newTask) {
        onTaskAdded(newTask);
        setTitle('');
        setDescription('');
      }
    } catch (err) {
      setError('Failed to create task. Please try again.');
      console.error('Error creating task:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4 p-4 bg-gray-50 rounded-md border">
      <h3 className="font-medium">Add New Task</h3>

      <Input
        label="Title"
        type="text"
        value={title}
        onChange={(e) => setTitle(e.target.value)}
        placeholder="What needs to be done?"
        required
      />

      <Input
        label="Description"
        type="text"
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        placeholder="Add details (optional)"
      />

      {error && <p className="text-red-500 text-sm">{error}</p>}

      <div className="flex space-x-2">
        <Button
          type="submit"
          isLoading={loading}
        >
          Add Task
        </Button>
        <Button
          type="button"
          variant="outline"
          onClick={onCancel}
        >
          Cancel
        </Button>
      </div>
    </form>
  );
}