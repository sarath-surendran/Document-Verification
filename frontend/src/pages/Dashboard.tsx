import { DashboardLayout } from '@/components/layout/DashboardLayout';
import { useAuth } from '@/hooks/useAuth';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { UserRole } from '@/types/auth.types';
import { FileCheck, BarChart3, Shield } from 'lucide-react';

export function Dashboard() {
  const { user, hasRole } = useAuth();

  const getUserDashboardContent = () => {
    if (hasRole(UserRole.ADMIN)) {
      return (
        <>
          <Card>
            <CardHeader>
              <div className="flex items-center space-x-2">
                <Shield className="h-5 w-5 text-primary" />
                <CardTitle>Admin Dashboard</CardTitle>
              </div>
              <CardDescription>Manage users and system configuration</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                <div className="grid gap-4 md:grid-cols-3">
                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium">Total Users</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold">-</div>
                      <p className="text-xs text-muted-foreground">Coming soon</p>
                    </CardContent>
                  </Card>
                  
                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium">Documents</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold">-</div>
                      <p className="text-xs text-muted-foreground">Coming soon</p>
                    </CardContent>
                  </Card>
                  
                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium">Reviews</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold">-</div>
                      <p className="text-xs text-muted-foreground">Coming soon</p>
                    </CardContent>
                  </Card>
                </div>
                
                <p className="text-sm text-muted-foreground">
                  Full admin features will be available after implementing document management.
                </p>
              </div>
            </CardContent>
          </Card>
        </>
      );
    }

    if (hasRole(UserRole.REVIEWER)) {
      return (
        <>
          <Card>
            <CardHeader>
              <div className="flex items-center space-x-2">
                <FileCheck className="h-5 w-5 text-primary" />
                <CardTitle>Reviewer Dashboard</CardTitle>
              </div>
              <CardDescription>Review and verify submitted documents</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                <div className="grid gap-4 md:grid-cols-2">
                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium">Pending Reviews</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold">-</div>
                      <p className="text-xs text-muted-foreground">Coming soon</p>
                    </CardContent>
                  </Card>
                  
                  <Card>
                    <CardHeader className="pb-3">
                      <CardTitle className="text-sm font-medium">Completed Today</CardTitle>
                    </CardHeader>
                    <CardContent>
                      <div className="text-2xl font-bold">-</div>
                      <p className="text-xs text-muted-foreground">Coming soon</p>
                    </CardContent>
                  </Card>
                </div>
                
                <p className="text-sm text-muted-foreground">
                  Review queue will be available after implementing document management.
                </p>
              </div>
            </CardContent>
          </Card>
        </>
      );
    }

    return (
      <>
        <Card>
          <CardHeader>
            <div className="flex items-center space-x-2">
              <BarChart3 className="h-5 w-5 text-primary" />
              <CardTitle>User Dashboard</CardTitle>
            </div>
            <CardDescription>Manage your documents and view verification status</CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              <div className="grid gap-4 md:grid-cols-2">
                <Card>
                  <CardHeader className="pb-3">
                    <CardTitle className="text-sm font-medium">My Documents</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="text-2xl font-bold">-</div>
                    <p className="text-xs text-muted-foreground">Coming soon</p>
                  </CardContent>
                </Card>
                
                <Card>
                  <CardHeader className="pb-3">
                    <CardTitle className="text-sm font-medium">Verified</CardTitle>
                  </CardHeader>
                  <CardContent>
                    <div className="text-2xl font-bold">-</div>
                    <p className="text-xs text-muted-foreground">Coming soon</p>
                  </CardContent>
                </Card>
              </div>
              
              <p className="text-sm text-muted-foreground">
                Document upload and tracking will be available soon.
              </p>
            </div>
          </CardContent>
        </Card>
      </>
    );
  };

  return (
    <DashboardLayout>
      <div className="space-y-6">
        <div>
          <h1 className="text-3xl font-bold">Welcome back, {user?.first_name}!</h1>
          <p className="text-muted-foreground mt-2">
            Here's what's happening with your account today.
          </p>
        </div>

        {getUserDashboardContent()}
      </div>
    </DashboardLayout>
  );
}
