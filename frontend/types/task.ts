export interface Task {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  userId: string;
  createdAt: Date;
  updatedAt: Date;
}

export interface CreateTaskRequest {
  title: string;
  description?: string;
}

export interface UpdateTaskRequest {
  title?: string;
  description?: string;
  completed?: boolean;
}

export interface UpdateTaskCompletionRequest {
  completed: boolean;
}

export interface GetTasksResponse {
  success: boolean;
  data: Task[];
  message: string;
}

export interface GetTaskResponse {
  success: boolean;
  data: Task;
  message: string;
}

export interface CreateTaskResponse {
  success: boolean;
  data: Task;
  message: string;
}

export interface UpdateTaskResponse {
  success: boolean;
  data: Task;
  message: string;
}

export interface DeleteTaskResponse {
  success: boolean;
  data: null;
  message: string;
}

export interface UpdateTaskCompletionResponse {
  success: boolean;
  data: Task;
  message: string;
}

export interface APIErrorResponse {
  success: boolean;
  error: {
    code: string;
    message: string;
  };
}