import { useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { AuthLayout } from '@/components/layout/AuthLayout';
import { ResetPasswordForm } from '@/components/auth/ResetPasswordForm';
import { useToast } from '@/components/ui/use-toast';
import { authService } from '@/services/auth.service';
import { AxiosError } from 'axios';

export function ResetPassword() {
  const [loading, setLoading] = useState(false);
  const { token } = useParams<{ token: string }>();
  const navigate = useNavigate();
  const { toast } = useToast();

  const handleSubmit = async (data: { password: string; password_confirm: string }) => {
    if (!token) {
      toast({
        variant: 'destructive',
        title: 'Error',
        description: 'Invalid reset token',
      });
      return;
    }

    setLoading(true);
    try {
      const response = await authService.confirmPasswordReset({
        token,
        password: data.password,
        password_confirm: data.password_confirm,
      });
      toast({
        title: 'Success',
        description: response.message,
      });
      navigate('/login');
    } catch (error) {
      const axiosError = error as AxiosError<{ error?: string }>;
      toast({
        variant: 'destructive',
        title: 'Error',
        description: axiosError.response?.data?.error || 'Failed to reset password.',
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <AuthLayout
      title="Reset your password"
      description="Enter your new password below"
    >
      <ResetPasswordForm onSubmit={handleSubmit} loading={loading} />
    </AuthLayout>
  );
}
