import { describe, it, expect, vi, beforeEach } from 'vitest';
import { authService } from '../auth.service';
import api from '../api';
import { storage } from '@/utils/storage';

vi.mock('../api');
vi.mock('@/utils/storage');

describe('AuthService', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  describe('register', () => {
    it('should register a new user', async () => {
      const mockResponse = {
        data: {
          message: 'Registration successful',
          email: 'test@example.com',
        },
      };

      vi.mocked(api.post).mockResolvedValue(mockResponse);

      const result = await authService.register({
        email: 'test@example.com',
        password: 'TestPass123!',
        password_confirm: 'TestPass123!',
        first_name: 'Test',
        last_name: 'User',
      });

      expect(result).toEqual(mockResponse.data);
      expect(api.post).toHaveBeenCalledWith('/auth/register/', expect.any(Object));
    });
  });

  describe('login', () => {
    it('should login and store tokens', async () => {
      const mockUser = {
        id: '123',
        email: 'test@example.com',
        first_name: 'Test',
        last_name: 'User',
        role: 'USER',
      };

      const mockResponse = {
        data: {
          access: 'access-token',
          refresh: 'refresh-token',
          user: mockUser,
        },
      };

      vi.mocked(api.post).mockResolvedValue(mockResponse);

      const result = await authService.login({
        email: 'test@example.com',
        password: 'password',
      });

      expect(storage.setAccessToken).toHaveBeenCalledWith('access-token');
      expect(storage.setRefreshToken).toHaveBeenCalledWith('refresh-token');
      expect(storage.setUser).toHaveBeenCalledWith(mockUser);
      expect(result).toEqual(mockResponse.data);
    });
  });

  describe('logout', () => {
    it('should logout and clear storage', async () => {
      vi.mocked(storage.getRefreshToken).mockReturnValue('refresh-token');
      vi.mocked(api.post).mockResolvedValue({ data: {} });

      await authService.logout();

      expect(api.post).toHaveBeenCalledWith('/auth/logout/', {
        refresh: 'refresh-token',
      });
      expect(storage.clearAll).toHaveBeenCalled();
    });
  });

  describe('isAuthenticated', () => {
    it('should return true when access token exists', () => {
      vi.mocked(storage.getAccessToken).mockReturnValue('access-token');
      expect(authService.isAuthenticated()).toBe(true);
    });

    it('should return false when no access token', () => {
      vi.mocked(storage.getAccessToken).mockReturnValue(null);
      expect(authService.isAuthenticated()).toBe(false);
    });
  });
});
