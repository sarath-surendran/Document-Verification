import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { AuthLayout } from '@/components/layout/AuthLayout';
import { RegisterForm } from '@/components/auth/RegisterForm';
import { useAuth } from '@/hooks/useAuth';
import { useToast } from '@/components/ui/use-toast';
import { AxiosError } from 'axios';
import { RegisterRequest } from '@/types/auth.types';

export function Register() {
  const [loading, setLoading] = useState(false);
  const { register } = useAuth();
  const navigate = useNavigate();
  const { toast } = useToast();

  const handleSubmit = async (data: RegisterRequest) => {
    setLoading(true);
    try {
      await register(data);
      toast({
        title: 'Success',
        description: 'Registration successful! Please check your email to verify your account.',
      });
      navigate('/login');
    } catch (error) {
      const axiosError = error as AxiosError<{ [key: string]: string[] }>;
      const errorData = axiosError.response?.data;
      
      let errorMessage = 'Failed to register. Please try again.';
      if (errorData) {
        const firstError = Object.values(errorData)[0];
        if (Array.isArray(firstError)) {
          errorMessage = firstError[0];
        } else if (typeof firstError === 'string') {
          errorMessage = firstError;
        }
      }
      
      toast({
        variant: 'destructive',
        title: 'Error',
        description: errorMessage,
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <AuthLayout
      title="Create an account"
      description="Enter your information to get started"
    >
      <RegisterForm onSubmit={handleSubmit} loading={loading} />
    </AuthLayout>
  );
}
