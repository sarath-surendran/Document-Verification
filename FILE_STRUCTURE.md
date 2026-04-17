# Complete File Structure

Visual representation of the entire project structure.

```
document-verification/
│
├── 📄 Root Documentation
│   ├── README.md                    # Main documentation (comprehensive)
│   ├── SETUP_GUIDE.md              # Quick start guide for students
│   ├── DEVELOPMENT.md              # Development best practices
│   ├── CONTRIBUTING.md             # Contribution guidelines
│   ├── PROJECT_STATUS.md           # Feature status and roadmap
│   ├── PROJECT_SUMMARY.md          # Executive summary
│   ├── FILE_STRUCTURE.md           # This file
│   ├── LICENSE                      # MIT license
│   ├── .gitignore                  # Git ignore patterns
│   ├── .env.example                # Root environment variables
│   ├── quick-start.ps1             # Windows setup script
│   └── quick-start.sh              # macOS/Linux setup script
│
├── 🐍 backend/ - Django Backend Application
│   │
│   ├── 📋 Configuration Files
│   │   ├── manage.py               # Django management script
│   │   ├── pytest.ini              # pytest configuration
│   │   ├── Dockerfile              # Backend container
│   │   ├── .dockerignore           # Docker ignore patterns
│   │   ├── .env.example            # Backend environment template
│   │   └── README.md               # Backend-specific docs
│   │
│   ├── ⚙️ config/ - Project Configuration
│   │   ├── __init__.py
│   │   ├── urls.py                 # Root URL configuration
│   │   ├── wsgi.py                 # WSGI application
│   │   ├── asgi.py                 # ASGI application
│   │   └── settings/               # Environment-based settings
│   │       ├── __init__.py
│   │       ├── base.py             # Shared settings
│   │       ├── development.py      # Development settings
│   │       └── production.py       # Production settings
│   │
│   ├── 📦 apps/ - Django Applications
│   │   ├── __init__.py
│   │   │
│   │   ├── users/ - User Management & Authentication
│   │   │   ├── __init__.py
│   │   │   ├── apps.py             # App configuration
│   │   │   ├── models.py           # User, EmailVerificationToken, PasswordResetToken
│   │   │   ├── serializers.py      # DRF serializers
│   │   │   ├── views.py            # API views
│   │   │   ├── urls.py             # Auth URLs
│   │   │   ├── user_urls.py        # User management URLs
│   │   │   ├── permissions.py      # Custom permissions
│   │   │   ├── admin.py            # Django admin configuration
│   │   │   └── tests/              # Test suite
│   │   │       ├── __init__.py
│   │   │       ├── conftest.py     # pytest fixtures
│   │   │       ├── test_models.py
│   │   │       ├── test_serializers.py
│   │   │       ├── test_views.py
│   │   │       └── test_permissions.py
│   │   │
│   │   └── documents/ - Document Management (Placeholder)
│   │       ├── __init__.py
│   │       ├── apps.py
│   │       ├── models.py           # Placeholder for Document models
│   │       └── admin.py
│   │
│   ├── 📦 requirements/ - Python Dependencies
│   │   ├── base.txt                # Core dependencies
│   │   ├── development.txt         # Development dependencies
│   │   └── production.txt          # Production dependencies
│   │
│   ├── 🔧 scripts/ - Utility Scripts
│   │   ├── __init__.py
│   │   └── init_db.py              # Create sample users
│   │
│   ├── 📁 static/                  # Static files (CSS, JS, images)
│   └── 📁 media/                   # User uploads (avatars, documents)
│
├── ⚛️ frontend/ - React Frontend Application
│   │
│   ├── 📋 Configuration Files
│   │   ├── package.json            # Node dependencies
│   │   ├── tsconfig.json           # TypeScript config
│   │   ├── tsconfig.node.json      # TypeScript node config
│   │   ├── vite.config.ts          # Vite configuration
│   │   ├── vitest.config.ts        # Vitest test config
│   │   ├── tailwind.config.js      # Tailwind CSS config
│   │   ├── postcss.config.js       # PostCSS config
│   │   ├── components.json         # shadcn/ui config
│   │   ├── .eslintrc.cjs           # ESLint configuration
│   │   ├── Dockerfile              # Frontend container
│   │   ├── .dockerignore           # Docker ignore patterns
│   │   ├── .env.example            # Frontend environment template
│   │   ├── index.html              # HTML entry point
│   │   └── README.md               # Frontend-specific docs
│   │
│   ├── 📁 public/                  # Static assets
│   │   └── vite.svg                # Favicon
│   │
│   └── 📁 src/ - Source Code
│       ├── main.tsx                # Application entry point
│       ├── App.tsx                 # Root component with routing
│       ├── index.css               # Global styles + Tailwind
│       ├── vite-env.d.ts           # Vite type definitions
│       │
│       ├── 🎨 components/ - React Components
│       │   ├── ui/                 # shadcn/ui Components
│       │   │   ├── button.tsx
│       │   │   ├── input.tsx
│       │   │   ├── label.tsx
│       │   │   ├── card.tsx
│       │   │   ├── form.tsx
│       │   │   ├── toast.tsx
│       │   │   ├── toaster.tsx
│       │   │   ├── use-toast.ts
│       │   │   ├── avatar.tsx
│       │   │   └── dropdown-menu.tsx
│       │   │
│       │   ├── auth/              # Authentication Forms
│       │   │   ├── LoginForm.tsx
│       │   │   ├── RegisterForm.tsx
│       │   │   ├── ForgotPasswordForm.tsx
│       │   │   └── ResetPasswordForm.tsx
│       │   │
│       │   └── layout/            # Layout Components
│       │       ├── AuthLayout.tsx
│       │       └── DashboardLayout.tsx
│       │
│       ├── 📄 pages/ - Page Components
│       │   ├── Login.tsx          # Login page
│       │   ├── Register.tsx       # Registration page
│       │   ├── ForgotPassword.tsx # Forgot password page
│       │   ├── ResetPassword.tsx  # Reset password page
│       │   ├── VerifyEmail.tsx    # Email verification page
│       │   ├── Dashboard.tsx      # Main dashboard
│       │   ├── Profile.tsx        # User profile page
│       │   └── NotFound.tsx       # 404 page
│       │
│       ├── 🔌 services/ - API Service Layer
│       │   ├── api.ts             # Axios instance with interceptors
│       │   ├── auth.service.ts    # Authentication service
│       │   └── __tests__/         # Service tests
│       │       └── auth.service.test.ts
│       │
│       ├── 🪝 hooks/ - Custom React Hooks
│       │   └── useAuth.ts         # Authentication hook
│       │
│       ├── 🌐 contexts/ - React Contexts
│       │   └── AuthContext.tsx    # Global auth state
│       │
│       ├── 🛣️ routes/ - Routing
│       │   └── ProtectedRoute.tsx # Protected route wrapper
│       │
│       ├── 📝 types/ - TypeScript Types
│       │   └── auth.types.ts      # Authentication types
│       │
│       ├── 🛠️ utils/ - Utility Functions
│       │   └── storage.ts         # Local storage utilities
│       │
│       ├── 📚 lib/ - Third-party Configurations
│       │   └── utils.ts           # shadcn/ui utilities (cn helper)
│       │
│       └── 🧪 test/ - Test Configuration
│           └── setup.ts           # Vitest setup
│
├── 🌐 nginx/ - Nginx Configuration
│   ├── nginx.conf                 # Reverse proxy config (production)
│   └── frontend.conf              # Frontend serving config
│
├── 🐳 Docker Configuration
│   ├── docker-compose.yml         # Production setup
│   └── docker-compose.dev.yml     # Development setup
│
└── 📁 .cursor/ - IDE Configuration
    └── plans/                      # Project plans
```

## File Count by Category

| Category | Count | Description |
|----------|-------|-------------|
| **Backend Python** | 20 | Models, views, serializers, tests |
| **Backend Config** | 12 | Settings, requirements, Docker |
| **Frontend Components** | 19 | UI components, auth forms, layouts |
| **Frontend Pages** | 8 | All application pages |
| **Frontend Services** | 3 | API integration layer |
| **Frontend Config** | 13 | Build tools, TypeScript, linting |
| **Documentation** | 8 | README, guides, contributing |
| **Docker/Nginx** | 6 | Container and proxy config |
| **Tests** | 6 | Backend and frontend tests |
| **Utilities** | 6 | Scripts, helpers, types |
| **Total** | **101** | Complete project files |

## Key Files to Start With

### For Understanding the Project

1. **README.md** - Start here for overview
2. **SETUP_GUIDE.md** - Step-by-step setup
3. **PROJECT_STATUS.md** - What's done, what's next
4. **PROJECT_SUMMARY.md** - Executive summary

### For Development

**Backend**:
1. `backend/apps/users/models.py` - User model definition
2. `backend/apps/users/views.py` - API endpoints
3. `backend/apps/users/serializers.py` - Request/response handling
4. `backend/config/settings/base.py` - Django configuration

**Frontend**:
1. `frontend/src/App.tsx` - Application entry with routes
2. `frontend/src/contexts/AuthContext.tsx` - Global auth state
3. `frontend/src/services/auth.service.ts` - API integration
4. `frontend/src/pages/Dashboard.tsx` - Main dashboard

### For Testing

**Backend**:
- `backend/apps/users/tests/test_*.py` - All test files

**Frontend**:
- `frontend/src/services/__tests__/auth.service.test.ts` - Service tests

## Where to Add Features

### Document Upload Feature
**Backend**:
- Create: `backend/apps/documents/models.py`
- Create: `backend/apps/documents/serializers.py`
- Create: `backend/apps/documents/views.py`
- Create: `backend/apps/documents/urls.py`

**Frontend**:
- Create: `frontend/src/pages/Documents.tsx`
- Create: `frontend/src/components/documents/UploadForm.tsx`
- Create: `frontend/src/services/document.service.ts`

### Review Workflow
**Backend**:
- Add: `backend/apps/documents/models.py` (Review model)
- Add: `backend/apps/documents/views.py` (Review endpoints)

**Frontend**:
- Create: `frontend/src/pages/ReviewQueue.tsx`
- Create: `frontend/src/components/reviews/ReviewCard.tsx`

### AI Integration
**Backend**:
- Create: `backend/apps/documents/ai_service.py`
- Add: API endpoints in views.py

**Frontend**:
- Create: `frontend/src/services/ai.service.ts`
- Add: UI for AI results in document detail page

## Configuration Files Explained

### Backend Configuration
- `backend/config/settings/base.py` - Shared Django settings (database, apps, middleware)
- `backend/config/settings/development.py` - Dev overrides (DEBUG=True, console email)
- `backend/config/settings/production.py` - Production settings (security headers, HTTPS)
- `backend/.env` - Environment variables (secrets, credentials)
- `backend/pytest.ini` - Test configuration

### Frontend Configuration
- `frontend/vite.config.ts` - Vite build tool settings
- `frontend/tsconfig.json` - TypeScript compiler options
- `frontend/tailwind.config.js` - Tailwind CSS customization
- `frontend/components.json` - shadcn/ui configuration
- `frontend/.env` - Environment variables (API URL)

### Docker Configuration
- `docker-compose.dev.yml` - Development setup (hot reload, exposed ports)
- `docker-compose.yml` - Production setup (Gunicorn, Nginx, optimized)
- `backend/Dockerfile` - Backend container build
- `frontend/Dockerfile` - Frontend multi-stage build
- `nginx/nginx.conf` - Reverse proxy routing

## Import Structure

### Backend Imports
```python
# Standard library
import os
from datetime import timedelta

# Django
from django.db import models
from django.contrib.auth import authenticate

# Third-party
from rest_framework import viewsets
from rest_framework.decorators import api_view

# Local
from apps.users.models import User
from apps.users.serializers import UserSerializer
```

### Frontend Imports
```typescript
// React
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';

// UI Components
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';

// Local
import { useAuth } from '@/hooks/useAuth';
import { authService } from '@/services/auth.service';
import type { User } from '@/types/auth.types';
```

## File Relationships

### Authentication Flow Files

```
User registers
└─> frontend/src/pages/Register.tsx
    └─> frontend/src/components/auth/RegisterForm.tsx
        └─> frontend/src/services/auth.service.ts
            └─> frontend/src/services/api.ts (Axios)
                └─> backend/apps/users/views.py (register function)
                    └─> backend/apps/users/serializers.py (UserRegistrationSerializer)
                        └─> backend/apps/users/models.py (User model)
                            └─> PostgreSQL database
```

### Protected Route Flow

```
User accesses /dashboard
└─> frontend/src/App.tsx (routes)
    └─> frontend/src/routes/ProtectedRoute.tsx
        └─> frontend/src/hooks/useAuth.ts
            └─> frontend/src/contexts/AuthContext.tsx
                └─> frontend/src/services/auth.service.ts
                    └─> frontend/src/utils/storage.ts (check token)
                        └─> If valid: render page
                        └─> If invalid: redirect to /login
```

## Modification Guide

### To Change Colors/Theme
- Edit: `frontend/src/index.css` (CSS variables)
- Edit: `frontend/tailwind.config.js` (extend theme)

### To Add New Django App
1. Create: `backend/apps/your_app/` directory
2. Add files: models.py, views.py, serializers.py, urls.py
3. Register: `backend/config/settings/base.py` (INSTALLED_APPS)
4. Add URLs: `backend/config/urls.py`

### To Add New React Page
1. Create: `frontend/src/pages/YourPage.tsx`
2. Add route: `frontend/src/App.tsx`
3. Add navigation: `frontend/src/components/layout/DashboardLayout.tsx` (if needed)

### To Add shadcn/ui Component
```bash
cd frontend
npx shadcn-ui@latest add [component-name]
```

### To Add Backend Dependency
```bash
# Add to backend/requirements/base.txt
your-package>=1.0.0

# Then rebuild
docker-compose -f docker-compose.dev.yml up --build backend
```

### To Add Frontend Dependency
```bash
cd frontend
npm install your-package

# Container will auto-install on restart
```

## Understanding the Flow

### 1. User Registration Flow
```
Register.tsx → RegisterForm.tsx → auth.service.ts → 
api.ts → Backend /api/auth/register/ → 
views.py → serializers.py → models.py → 
PostgreSQL → Email sent → Success
```

### 2. Login Flow
```
Login.tsx → LoginForm.tsx → AuthContext (login) → 
auth.service.ts → Backend /api/auth/login/ → 
Validate credentials → Return JWT tokens → 
Store in localStorage → Update AuthContext → 
Redirect to Dashboard
```

### 3. API Request Flow (Protected)
```
Component → service function → api.ts → 
Add Authorization header (Bearer token) → 
Backend endpoint → Validate JWT → 
Check permissions → Process request → 
Return response → Update UI
```

### 4. Token Refresh Flow
```
API request fails (401) → api.ts interceptor → 
Call /api/auth/refresh/ with refresh token → 
Get new access token → Update storage → 
Retry original request → Success
```

## Testing Structure

### Backend Tests
```
backend/apps/users/tests/
├── conftest.py          # Shared fixtures
├── test_models.py       # User model tests
├── test_serializers.py  # Validation tests
├── test_views.py        # API endpoint tests
└── test_permissions.py  # Permission tests
```

### Frontend Tests
```
frontend/src/services/__tests__/
└── auth.service.test.ts # Service layer tests

(More tests can be added in __tests__ directories)
```

## Environment Variables Map

### Backend (.env)
```
SECRET_KEY → Django security
DEBUG → Development mode
ALLOWED_HOSTS → Allowed domains
DB_* → PostgreSQL connection
EMAIL_* → SMTP configuration
JWT_* → Token lifetimes
FRONTEND_URL → For email links
CORS_ALLOWED_ORIGINS → CORS config
```

### Frontend (.env)
```
VITE_API_URL → Backend API endpoint
VITE_APP_NAME → Application name
```

## Docker Services Map

### Development (docker-compose.dev.yml)
```
postgres:5432 → Database
  ↓
backend:8000 → Django + runserver
  ↓
frontend:5173 → Vite dev server
```

### Production (docker-compose.yml)
```
postgres:5432 → Database
  ↓
backend:8000 → Django + Gunicorn
  ↓
frontend:80 → Built React app
  ↓
nginx:80 → Reverse proxy (external access)
  ├─> / → Frontend
  ├─> /api/ → Backend
  ├─> /admin/ → Backend
  └─> /static/ → Backend static files
```

---

**Quick Reference**: Keep this file open when navigating the project!
