# Frontend - React Application

This is the frontend application for the Document Verification System built with React, TypeScript, and Vite.

## Structure

```
frontend/
├── src/
│   ├── components/     # React components
│   │   ├── ui/        # shadcn/ui components (Button, Input, Card, etc.)
│   │   ├── auth/      # Authentication forms
│   │   └── layout/    # Layout components (Header, Sidebar, etc.)
│   ├── pages/         # Page components (Login, Dashboard, etc.)
│   ├── hooks/         # Custom React hooks
│   ├── services/      # API service layer
│   ├── types/         # TypeScript type definitions
│   ├── contexts/      # React contexts (AuthContext)
│   ├── routes/        # Route configuration
│   ├── utils/         # Utility functions
│   └── lib/           # Third-party library configurations
└── public/            # Static assets
```

## Local Development

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure Environment

```bash
cp .env.example .env
```

### 3. Start Development Server

```bash
npm run dev
```

Application will be available at http://localhost:5173

## Available Scripts

```bash
npm run dev          # Start development server
npm run build        # Build for production
npm run preview      # Preview production build
npm run lint         # Run ESLint
npm run test         # Run tests with Vitest
npm run test:coverage # Run tests with coverage
```

## Adding shadcn/ui Components

This project uses shadcn/ui components. To add new components:

```bash
npx shadcn-ui@latest add [component-name]
```

Example:
```bash
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add table
```

## Creating New Pages

1. Create page component in `src/pages/`:

```typescript
// src/pages/YourPage.tsx
import { DashboardLayout } from '@/components/layout/DashboardLayout';

export function YourPage() {
  return (
    <DashboardLayout>
      <div>Your content here</div>
    </DashboardLayout>
  );
}
```

2. Add route in `src/App.tsx`:

```typescript
import { YourPage } from '@/pages/YourPage';

// In Routes:
<Route path="/your-page" element={<YourPage />} />

// For protected routes:
<Route
  path="/your-page"
  element={
    <ProtectedRoute>
      <YourPage />
    </ProtectedRoute>
  }
/>
```

## API Integration

All API calls should go through the service layer:

1. Define TypeScript types in `src/types/`
2. Create service functions in `src/services/`
3. Use the service in your components

Example:

```typescript
// src/services/document.service.ts
import api from './api';

export const documentService = {
  async uploadDocument(file: File) {
    const formData = new FormData();
    formData.append('file', file);
    const response = await api.post('/documents/', formData);
    return response.data;
  },
};
```

## Styling with Tailwind

Use Tailwind utility classes for styling:

```typescript
<div className="flex items-center justify-between p-4 bg-card rounded-lg shadow">
  <h2 className="text-xl font-bold">Title</h2>
  <Button>Action</Button>
</div>
```

## State Management

- **Global Auth State**: Use `AuthContext` and `useAuth` hook
- **Form State**: Use React Hook Form
- **Local State**: Use `useState`
- **Server State**: Consider React Query for future features

## Testing

Tests are located in `__tests__/` directories next to the code being tested.

```bash
# Run all tests
npm run test

# Run specific test
npm run test src/services/__tests__/auth.service.test.ts
```

## Building for Production

```bash
npm run build
```

The optimized build will be in the `dist/` directory.

## TypeScript

This project uses TypeScript for type safety. Key points:

- Always define types/interfaces
- Use the types from `src/types/`
- Avoid using `any` type
- Let TypeScript catch errors early

## Adding New Features

See the main [README.md](../README.md) for a roadmap of features you can add.

Good starting points:
1. Document upload UI
2. User management tables for admins
3. Statistics and charts for dashboard
4. Notification system
5. Dark mode toggle
