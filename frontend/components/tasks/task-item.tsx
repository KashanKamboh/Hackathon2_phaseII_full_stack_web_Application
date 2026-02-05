'use client';

import { useState } from 'react';
import { Task } from '@/types/task';
import { taskService } from '@/lib/task-service';
import { Button } from '@/components/ui/button';

interface TaskItemProps {
  userId: string; // Pass userId from parent component instead of using task.userId
  task: Task;
  onTaskUpdated: (updatedTask: Task) => void;
  onTaskDeleted: (taskId: number) => void;
  onToggleCompletion: (taskId: number, completed: boolean) => void;
}

export function TaskItem({ userId, task, onTaskUpdated, onTaskDeleted, onToggleCompletion }: TaskItemProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [title, setTitle] = useState(task.title);
  const [description, setDescription] = useState(task.description || '');
  const [isUpdating, setIsUpdating] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);

  const handleSave = async () => {
    setIsUpdating(true);
    try {
      const updatedTask = await taskService.updateTask(userId, task.id, {
        title,
        description: description || undefined,
      });
      if (updatedTask) {
        onTaskUpdated(updatedTask);
        setIsEditing(false);
      }
    } catch (error) {
      console.error('Error updating task:', error);
    } finally {
      setIsUpdating(false);
    }
  };

  const handleDelete = async () => {
    if (!window.confirm('Are you sure you want to delete this task?')) {
      return;
    }

    setIsDeleting(true);
    try {
      const success = await taskService.deleteTask(userId, task.id);
      if (success) {
        onTaskDeleted(task.id);
      }
    } catch (error) {
      console.error('Error deleting task:', error);
    } finally {
      setIsDeleting(false);
    }
  };

  const handleToggleCompletion = async () => {
    await onToggleCompletion(task.id, !task.completed);
  };

  return (
    <div className={`p-4 rounded-md border ${task.completed ? 'bg-secondary border-secondary' : 'bg-card border-border'} transition-colors`}>
      {isEditing ? (
        <div className="space-y-3">
          <input
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full p-2 border rounded-md mb-2"
            autoFocus
          />
          <textarea
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full p-2 border rounded-md mb-2"
            rows={2}
          />
          <div className="flex space-x-2">
            <Button
              onClick={handleSave}
              isLoading={isUpdating}
              size="sm"
            >
              Save
            </Button>
            <Button
              onClick={() => {
                setIsEditing(false);
                setTitle(task.title);
                setDescription(task.description || '');
              }}
              variant="outline"
              size="sm"
            >
              Cancel
            </Button>
          </div>
        </div>
      ) : (
        <div className="flex items-start justify-between">
          <div className="flex items-start space-x-3 flex-1 min-w-0">
            <input
              type="checkbox"
              checked={task.completed}
              onChange={handleToggleCompletion}
              className="mt-1 h-4 w-4 rounded border-gray-300 text-blue-600 focus:ring-blue-500"
            />
            <div className="flex-1 min-w-0">
              <h3 className={`font-medium truncate ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'}`}>
                {task.title}
              </h3>
              {task.description && (
                <p className={`text-sm mt-1 ${task.completed ? 'text-gray-400' : 'text-gray-600'}`}>
                  {task.description}
                </p>
              )}
              <p className="text-xs text-gray-400 mt-1">
                {new Date(task.createdAt).toLocaleDateString()} • ID: {task.id}
              </p>
            </div>
          </div>
          <div className="flex space-x-2 ml-2">
            <Button
              onClick={() => setIsEditing(true)}
              variant="outline"
              size="sm"
            >
              Edit
            </Button>
            <Button
              onClick={handleDelete}
              variant="outline"
              size="sm"
              isLoading={isDeleting}
            >
              Delete
            </Button>
          </div>
        </div>
      )}
    </div>
  );
}