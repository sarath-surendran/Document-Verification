import { useState } from 'react';
import { AuthLayout } from '@/components/layout/AuthLayout';
import { ForgotPasswordForm } from '@/components/auth/ForgotPasswordForm';
import { useToast } from '@/components/ui/use-toast';
import { authService } from '@/services/auth.service';
import { AxiosError } from 'axios';

export function ForgotPassword() {
  const [loading, setLoading] = useState(false);
  const { toast } = useToast();

  const handleSubmit = async (data: { email: string }) => {
    setLoading(true);
    try {
      const response = await authService.requestPasswordReset(data);
      toast({
        title: 'Success',
        description: response.message,
      });
    } catch (error) {
      const axiosError = error as AxiosError<{ error?: string }>;
      toast({
        variant: 'destructive',
        title: 'Error',
        description: axiosError.response?.data?.error || 'Failed to send reset link.',
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <AuthLayout
      title="Forgot your password?"
      description="Enter your email to receive a password reset link"
    >
      <ForgotPasswordForm onSubmit={handleSubmit} loading={loading} />
    </AuthLayout>
  );
}
