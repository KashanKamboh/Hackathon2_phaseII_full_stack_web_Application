'use client';

import { useState, useEffect } from 'react';
import { Task } from '@/types/task';
import { taskService } from '@/lib/task-service';
import { TaskItem } from './task-item';
import { TaskForm } from './task-form';
import { useAuth } from '@/components/providers/auth-provider';

interface TaskListProps {
  userId: string;
}

export function TaskList({ userId }: TaskListProps) {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [showForm, setShowForm] = useState(false);
  const { session } = useAuth();

  useEffect(() => {
    if (session?.isLoggedIn) {
      fetchTasks();
    }
  }, [session]);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const tasksData = await taskService.getTasks(userId);
      setTasks(tasksData);
    } catch (error) {
      console.error('Error fetching tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleTaskAdded = (newTask: Task) => {
    setTasks(prev => [newTask, ...prev]);
    setShowForm(false);
  };

  const handleTaskUpdated = (updatedTask: Task) => {
    setTasks(prev => prev.map(task => task.id === updatedTask.id ? updatedTask : task));
  };

  const handleTaskDeleted = (taskId: number) => {
    setTasks(prev => prev.filter(task => task.id !== taskId));
  };

  const handleToggleCompletion = async (taskId: number, completed: boolean) => {
    try {
      const updatedTask = await taskService.updateTaskCompletion(userId, taskId, completed);
      if (updatedTask) {
        setTasks(prev => prev.map(task => task.id === taskId ? updatedTask : task));
      }
    } catch (error) {
      console.error('Error updating task completion:', error);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">Your Tasks</h2>
        <button
          onClick={() => setShowForm(!showForm)}
          className="bg-primary hover:bg-primary/90 text-primary-foreground px-4 py-2 rounded-md transition-colors"
        >
          {showForm ? 'Cancel' : '+ Add Task'}
        </button>
      </div>

      {showForm && (
        <TaskForm
          userId={userId}
          onTaskAdded={handleTaskAdded}
          onCancel={() => setShowForm(false)}
        />
      )}

      {tasks.length === 0 ? (
        <div className="text-center py-12">
          <p className="text-muted-foreground">No tasks yet. Add your first task!</p>
        </div>
      ) : (
        <div className="space-y-3">
          {tasks.map((task) => (
            <TaskItem
              key={task.id}
              userId={userId}
              task={task}
              onTaskUpdated={handleTaskUpdated}
              onTaskDeleted={handleTaskDeleted}
              onToggleCompletion={handleToggleCompletion}
            />
          ))}
        </div>
      )}
    </div>
  );
}