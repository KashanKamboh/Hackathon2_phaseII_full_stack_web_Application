export interface UserSession {
  userId: string;
  token: string;
  expiresAt: Date;
  themePreference: 'light' | 'dark';
  isLoggedIn: boolean;
}

export interface AuthRequest {
  username: string;
  password: string;
}

export interface AuthResponse {
  access_token: string;
  token_type: string;
  user_id: string;
}

export interface AuthVerificationResponse {
  success: boolean;
  data: {
    user_id: string;
    authenticated: boolean;
  };
  message: string;
}

export interface CurrentUserResponse {
  user_id: string;
  email: string;
  theme_preference?: 'light' | 'dark';
  created_at?: string;
  updated_at?: string;
}