import api from './api';
import { storage } from '@/utils/storage';
import {
  LoginRequest,
  LoginResponse,
  RegisterRequest,
  PasswordResetRequest,
  PasswordResetConfirm,
  User,
} from '@/types/auth.types';

export const authService = {
  async register(data: RegisterRequest): Promise<{ message: string; email: string }> {
    const response = await api.post('/auth/register/', data);
    return response.data;
  },

  async login(data: LoginRequest): Promise<LoginResponse> {
    const response = await api.post<LoginResponse>('/auth/login/', data);
    const { access, refresh, user } = response.data;

    storage.setAccessToken(access);
    storage.setRefreshToken(refresh);
    storage.setUser(user);

    return response.data;
  },

  async logout(): Promise<void> {
    const refreshToken = storage.getRefreshToken();
    if (refreshToken) {
      try {
        await api.post('/auth/logout/', { refresh: refreshToken });
      } catch (error) {
        console.error('Logout error:', error);
      }
    }
    storage.clearAll();
  },

  async verifyEmail(token: string): Promise<{ message: string }> {
    const response = await api.post(`/auth/verify-email/${token}/`);
    return response.data;
  },

  async resendVerificationEmail(): Promise<{ message: string }> {
    const response = await api.post('/auth/resend-verification/');
    return response.data;
  },

  async requestPasswordReset(data: PasswordResetRequest): Promise<{ message: string }> {
    const response = await api.post('/auth/password-reset/', data);
    return response.data;
  },

  async confirmPasswordReset(data: PasswordResetConfirm): Promise<{ message: string }> {
    const response = await api.post('/auth/password-reset-confirm/', data);
    return response.data;
  },

  async getCurrentUser(): Promise<User> {
    const response = await api.get<User>('/users/me/');
    storage.setUser(response.data);
    return response.data;
  },

  async updateProfile(data: Partial<User>): Promise<User> {
    const response = await api.put<User>('/users/me/', data);
    storage.setUser(response.data);
    return response.data;
  },

  getStoredUser(): User | null {
    return storage.getUser();
  },

  isAuthenticated(): boolean {
    return !!storage.getAccessToken();
  },
};
