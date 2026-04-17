# Document Verification System

A production-ready full-stack document verification system built with Django, Django REST Framework, React, TypeScript, and PostgreSQL. This project serves as a foundation for students to build upon and create a job-ready portfolio project.

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Quick Start with Docker](#quick-start-with-docker)
- [Local Development Setup](#local-development-setup)
- [API Documentation](#api-documentation)
- [User Roles & Permissions](#user-roles--permissions)
- [Testing](#testing)
- [Deployment](#deployment)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)

## Overview

The Document Verification System is a modern web application that provides secure authentication and user management as a foundation for document verification workflows. It implements industry-standard practices including JWT authentication with refresh token rotation, role-based access control, and comprehensive testing.

**Target Audience**: Students completing a one-year Django and React course who need a professional project for their resume.

## Tech Stack

### Backend
- **Django 5.x** - High-level Python web framework
- **Django REST Framework** - Powerful toolkit for building Web APIs
- **djangorestframework-simplejwt** - JWT authentication with token rotation
- **PostgreSQL 15+** - Advanced open-source relational database
- **Python 3.12** - Latest stable Python version
- **Gunicorn** - Python WSGI HTTP Server for production

### Frontend
- **React 19** - Modern JavaScript library for building user interfaces
- **Vite** - Next-generation frontend build tool
- **TypeScript** - Typed superset of JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **shadcn/ui** - Beautifully designed components built with Radix UI
- **React Hook Form** - Performant form library
- **Zod** - TypeScript-first schema validation
- **Axios** - Promise-based HTTP client

### Infrastructure
- **Docker & Docker Compose** - Containerization platform
- **Nginx** - High-performance HTTP server and reverse proxy
- **PostgreSQL** - Production database

## Features

### Implemented (Foundation)

- ✅ User registration with email/password
- ✅ Email verification flow
- ✅ JWT authentication (access + refresh tokens with rotation)
- ✅ Token blacklisting on logout
- ✅ Password reset flow
- ✅ Three-tier role system (User, Reviewer, Admin)
- ✅ Role-based API permissions
- ✅ Protected routes in frontend
- ✅ User profile management
- ✅ Responsive UI with modern design
- ✅ Docker development and production setup
- ✅ Comprehensive test suite

### Coming Soon (For Students to Implement)

- Document upload and storage (AWS S3)
- Document review workflow
- Real-time notifications (WebSocket)
- Payment integration (Stripe)
- AI document analysis (OpenAI API)
- Analytics dashboard
- Email notifications with Celery
- Two-factor authentication
- Social authentication (Google, GitHub)
- Audit logging
- Export functionality (PDF reports)

## Project Structure

```
document-verification/
├── backend/                    # Django backend
│   ├── config/                # Project configuration
│   │   ├── settings/          # Environment-specific settings
│   │   │   ├── base.py
│   │   │   ├── development.py
│   │   │   └── production.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── apps/                  # Django applications
│   │   ├── users/            # User management & authentication
│   │   └── documents/        # Placeholder for document features
│   ├── requirements/          # Python dependencies
│   ├── static/               # Static files
│   ├── media/                # User uploads
│   └── manage.py
├── frontend/                  # React frontend
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── ui/          # shadcn/ui components
│   │   │   ├── auth/        # Authentication forms
│   │   │   └── layout/      # Layout components
│   │   ├── pages/           # Page components
│   │   ├── hooks/           # Custom React hooks
│   │   ├── services/        # API services
│   │   ├── types/           # TypeScript types
│   │   ├── contexts/        # React contexts
│   │   ├── routes/          # Route configuration
│   │   └── utils/           # Utility functions
│   └── public/              # Static assets
├── nginx/                    # Nginx configuration
└── docker-compose.yml        # Docker orchestration
```

## Prerequisites

- **Docker Desktop** (Recommended for easiest setup)
- **Node.js 20+** and **npm** (for local frontend development)
- **Python 3.12+** (for local backend development)
- **PostgreSQL 15+** (if running without Docker)
- **Git**

## Quick Start with Docker

This is the recommended way to run the application:

### 1. Clone the Repository

```bash
git clone <repository-url>
cd document-verification
```

### 2. Set Up Environment Variables

```bash
# Backend
cp backend/.env.example backend/.env

# Frontend
cp frontend/.env.example frontend/.env
```

Edit `backend/.env` and configure your email settings (optional for development):

```env
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-specific-password
```

### 3. Start All Services

```bash
docker compose -f docker-compose.dev.yml up -d
```

**Note**: Modern Docker Desktop uses `docker compose` (space), not `docker-compose` (hyphen).

This will start:
- PostgreSQL database (port 5432)
- Django backend (port 8000)
- React frontend (port 5173)

### 4. Run Database Migrations

```bash
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate
```

### 5. Create a Superuser (Admin Account)

```bash
docker compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser
```

### 6. Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000/api
- **Django Admin**: http://localhost:8000/admin

### 7. Stop Services

```bash
docker compose -f docker-compose.dev.yml down
```

## Local Development Setup

If you prefer to run services locally without Docker:

### Backend Setup

1. **Create Virtual Environment**

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

2. **Install Dependencies**

```bash
pip install -r requirements/development.txt
```

3. **Configure Environment**

```bash
cp .env.example .env
```

Edit `.env` with your database credentials.

4. **Run Migrations**

```bash
python manage.py migrate
```

5. **Create Superuser**

```bash
python manage.py createsuperuser
```

6. **Start Development Server**

```bash
python manage.py runserver
```

Backend will be available at http://localhost:8000

### Frontend Setup

1. **Install Dependencies**

```bash
cd frontend
npm install
```

2. **Configure Environment**

```bash
cp .env.example .env
```

3. **Start Development Server**

```bash
npm run dev
```

Frontend will be available at http://localhost:5173

## API Documentation

### Authentication Endpoints

#### Register

```http
POST /api/auth/register/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "StrongPass123!",
  "password_confirm": "StrongPass123!",
  "first_name": "John",
  "last_name": "Doe",
  "phone": "+1234567890"
}

Response: 201 Created
{
  "message": "Registration successful. Please check your email to verify your account.",
  "email": "user@example.com"
}
```

#### Verify Email

```http
POST /api/auth/verify-email/{token}/

Response: 200 OK
{
  "message": "Email verified successfully. You can now log in."
}
```

#### Login

```http
POST /api/auth/login/
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "StrongPass123!"
}

Response: 200 OK
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "USER",
    "email_verified": true
  }
}
```

#### Refresh Token

```http
POST /api/auth/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}

Response: 200 OK
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### Logout

```http
POST /api/auth/logout/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}

Response: 200 OK
{
  "message": "Logout successful"
}
```

#### Password Reset Request

```http
POST /api/auth/password-reset/
Content-Type: application/json

{
  "email": "user@example.com"
}

Response: 200 OK
{
  "message": "If an account exists with this email, a password reset link has been sent."
}
```

#### Password Reset Confirm

```http
POST /api/auth/password-reset-confirm/
Content-Type: application/json

{
  "token": "reset-token-here",
  "password": "NewStrongPass123!",
  "password_confirm": "NewStrongPass123!"
}

Response: 200 OK
{
  "message": "Password reset successful. You can now log in with your new password."
}
```

### User Endpoints

#### Get Current User

```http
GET /api/users/me/
Authorization: Bearer {access_token}

Response: 200 OK
{
  "id": "uuid",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "full_name": "John Doe",
  "phone": "+1234567890",
  "avatar": null,
  "role": "USER",
  "email_verified": true,
  "created_at": "2026-04-02T12:00:00Z",
  "updated_at": "2026-04-02T12:00:00Z"
}
```

#### Update Current User

```http
PUT /api/users/me/
Authorization: Bearer {access_token}
Content-Type: application/json

{
  "first_name": "Jane",
  "last_name": "Smith",
  "phone": "+9876543210"
}

Response: 200 OK
```

#### List All Users (Admin Only)

```http
GET /api/users/
Authorization: Bearer {access_token}

Response: 200 OK
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [...]
}
```

## User Roles & Permissions

The system implements three user roles with hierarchical permissions:

### 1. User (Regular User)
- Register and manage their account
- Upload documents (future feature)
- View their own documents and verification status
- Update their profile

### 2. Reviewer
- All User permissions
- Access review queue (future feature)
- Approve/reject documents (future feature)
- View all submitted documents

### 3. Admin
- All Reviewer permissions
- Full user management (CRUD operations)
- System configuration access
- Django admin panel access
- View analytics and reports (future feature)

### Permission Implementation

Permissions are enforced at multiple levels:

1. **Backend API**: Custom DRF permission classes
   - `IsOwnerOrAdmin`: User can only access their own resources, admins can access all
   - `IsAdmin`: Only admin users allowed
   - `IsReviewerOrAdmin`: Reviewers and admins allowed
   - `IsEmailVerified`: Requires verified email

2. **Frontend Routes**: `ProtectedRoute` component with role checking
3. **Database**: Django model-level permissions

## Testing

### Backend Tests (pytest)

The backend includes comprehensive test coverage:

```bash
# Run all tests
docker-compose -f docker-compose.dev.yml exec backend pytest

# Run with coverage report
docker-compose -f docker-compose.dev.yml exec backend pytest --cov

# Run specific test file
docker-compose -f docker-compose.dev.yml exec backend pytest apps/users/tests/test_models.py
```

**Test Coverage Areas**:
- User model validation and methods
- Serializer validation
- Authentication endpoints (register, login, logout, verify, reset)
- Permission classes
- Token refresh and rotation
- Email verification flow

### Frontend Tests (Vitest)

```bash
# Run tests
cd frontend
npm run test

# Run with coverage
npm run test:coverage
```

## Deployment

### Production Deployment with Docker

**Note**: All commands use `docker compose` (space) for Docker Desktop v2.0+ instead of `docker-compose` (hyphen).

1. **Set Environment Variables**

Create `backend/.env` with production values:

```env
SECRET_KEY=your-very-secure-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DJANGO_SETTINGS_MODULE=config.settings.production

DB_NAME=document_verification_prod
DB_USER=prod_user
DB_PASSWORD=secure-password
DB_HOST=postgres
DB_PORT=5432

EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

FRONTEND_URL=https://yourdomain.com
CORS_ALLOWED_ORIGINS=https://yourdomain.com
```

2. **Build and Start Services**

```bash
docker compose up -d --build
```

3. **Run Migrations**

```bash
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py createsuperuser
```

4. **Collect Static Files**

```bash
docker compose exec backend python manage.py collectstatic --noinput
```

### SSL/HTTPS Configuration

For production, configure SSL certificates:

1. Use Let's Encrypt with Certbot
2. Update `nginx/nginx.conf` to handle HTTPS
3. Redirect HTTP to HTTPS

## Authentication Flow

```mermaid
sequenceDiagram
    participant User
    participant Frontend
    participant Backend
    participant Database
    participant Email

    User->>Frontend: Fill registration form
    Frontend->>Backend: POST /api/auth/register/
    Backend->>Database: Create user (inactive)
    Backend->>Email: Send verification email
    Backend->>Frontend: Success message
    Frontend->>User: Check your email
    
    User->>Email: Click verification link
    Email->>Frontend: /verify-email/{token}
    Frontend->>Backend: POST /api/auth/verify-email/{token}/
    Backend->>Database: Activate user
    Backend->>Frontend: Success
    Frontend->>User: Redirect to login
    
    User->>Frontend: Fill login form
    Frontend->>Backend: POST /api/auth/login/
    Backend->>Database: Validate credentials
    Backend->>Frontend: Access + Refresh tokens
    Frontend->>User: Redirect to dashboard
```

## System Architecture

```mermaid
graph TB
    subgraph Client
        Browser[Web Browser]
    end
    
    subgraph Frontend
        React[React App]
        Router[React Router]
        Context[Auth Context]
    end
    
    subgraph Nginx
        Proxy[Reverse Proxy]
    end
    
    subgraph Backend
        Django[Django API]
        DRF[Django REST Framework]
        Auth[JWT Auth]
    end
    
    subgraph Database
        PostgreSQL[(PostgreSQL)]
        Redis[(Redis - Future)]
    end
    
    Browser-->React
    React-->Router
    React-->Context
    React-->Proxy
    Proxy-->Django
    Django-->DRF
    DRF-->Auth
    Django-->PostgreSQL
    Django-.Future.->Redis
```

## Future Enhancements

Students can extend this foundation by implementing:

### Phase 1: Document Management (Weeks 1-2)
- Document upload with drag-and-drop
- File type validation (PDF, images)
- Document metadata (title, description, category)
- AWS S3 integration for storage
- Document listing and search
- Download functionality

### Phase 2: Review Workflow (Weeks 2-3)
- Review queue for reviewers
- Document status tracking (Pending, Approved, Rejected)
- Review comments and feedback
- Status change notifications
- Review history and audit trail

### Phase 3: AI Integration (Weeks 3-4)
- OCR for text extraction (Tesseract, AWS Textract)
- Document classification (OpenAI API)
- Fraud detection algorithms
- Confidence scoring
- Automated pre-screening

### Phase 4: Payment System (Weeks 4-5)
- Stripe integration
- Subscription plans (Free, Pro, Enterprise)
- Payment history and invoices
- Plan-based feature gating
- Trial periods and upgrades
- Webhook handling

### Phase 5: Advanced Features (Weeks 5-6)
- Real-time notifications (WebSocket)
- Email notifications (Celery + Redis)
- Analytics dashboard with charts
- Export reports to PDF
- Two-factor authentication
- Social authentication (OAuth)
- Audit logging
- Activity timeline

## Database Schema

### Current Schema

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY,
    email VARCHAR(254) UNIQUE NOT NULL,
    password VARCHAR(128) NOT NULL,
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    phone VARCHAR(20),
    avatar VARCHAR(100),
    role VARCHAR(20) NOT NULL DEFAULT 'USER',
    email_verified BOOLEAN DEFAULT FALSE,
    email_verified_at TIMESTAMP,
    is_active BOOLEAN DEFAULT FALSE,
    is_staff BOOLEAN DEFAULT FALSE,
    is_superuser BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL,
    updated_at TIMESTAMP NOT NULL
);

-- Email verification tokens
CREATE TABLE email_verification_tokens (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    token VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    used BOOLEAN DEFAULT FALSE
);

-- Password reset tokens
CREATE TABLE password_reset_tokens (
    id UUID PRIMARY KEY,
    user_id UUID REFERENCES users(id),
    token VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    used BOOLEAN DEFAULT FALSE
);
```

### Future Schema Extensions

Students will add tables for:
- `documents` - Document metadata and storage info
- `reviews` - Review records with status and comments
- `subscriptions` - Payment and subscription data
- `notifications` - User notifications
- `audit_logs` - System activity logs

## Environment Variables

### Backend Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `SECRET_KEY` | Django secret key | - | Yes |
| `DEBUG` | Debug mode | False | No |
| `ALLOWED_HOSTS` | Allowed host names | localhost | Yes |
| `DB_NAME` | Database name | document_verification | Yes |
| `DB_USER` | Database user | postgres | Yes |
| `DB_PASSWORD` | Database password | - | Yes |
| `DB_HOST` | Database host | localhost | Yes |
| `DB_PORT` | Database port | 5432 | No |
| `EMAIL_HOST` | SMTP host | smtp.gmail.com | No |
| `EMAIL_HOST_USER` | SMTP username | - | No |
| `EMAIL_HOST_PASSWORD` | SMTP password | - | No |
| `FRONTEND_URL` | Frontend URL for emails | http://localhost:5173 | Yes |
| `CORS_ALLOWED_ORIGINS` | CORS origins | http://localhost:5173 | Yes |

### Frontend Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `VITE_API_URL` | Backend API URL | http://localhost:8000/api |
| `VITE_APP_NAME` | Application name | Document Verification System |

## Contributing

### Code Style

**Backend (Python)**:
- Follow PEP 8 style guide
- Use Black for code formatting: `black .`
- Use Flake8 for linting: `flake8 .`

**Frontend (TypeScript)**:
- Follow project ESLint configuration
- Run linter: `npm run lint`
- Format code consistently

### Git Workflow

1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes
3. Write or update tests
4. Ensure all tests pass
5. Commit with descriptive messages
6. Push and create a pull request

### Testing Requirements

- All new features must include tests
- Maintain at least 70% code coverage
- All tests must pass before merging

## Troubleshooting

### Common Issues

**Database Connection Error**:
- Ensure PostgreSQL is running
- Check database credentials in `.env`
- Verify `DB_HOST` is set correctly (use `postgres` for Docker, `localhost` for local)

**Frontend Can't Connect to Backend**:
- Check that backend is running on port 8000
- Verify `VITE_API_URL` in frontend `.env`
- Check CORS settings in backend

**Email Verification Not Working**:
- For development, check console output (emails are printed)
- For production, configure valid SMTP credentials
- Check `FRONTEND_URL` setting

**Docker Build Fails**:
- Clear Docker cache: `docker-compose down -v`
- Rebuild: `docker-compose up --build`

## Project Commands Reference

### Django Management Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Start shell
python manage.py shell

# Run tests
pytest

# Check for issues
python manage.py check
```

### Frontend Commands

```bash
# Install dependencies
npm install

# Start dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Run tests
npm run test

# Lint code
npm run lint
```

### Docker Commands

```bash
# Start services (development)
docker compose -f docker-compose.dev.yml up -d

# View logs
docker compose -f docker-compose.dev.yml logs -f

# Stop services
docker compose -f docker-compose.dev.yml down

# Rebuild containers
docker compose -f docker-compose.dev.yml up --build

# Execute command in container
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate
```

**Note**: Use `docker compose` (space) for Docker Desktop v2.0+, or `docker-compose` (hyphen) for older versions.

## Security Best Practices

This project implements several security best practices:

1. **JWT Token Security**
   - Short-lived access tokens (5 minutes)
   - Refresh token rotation
   - Token blacklisting on logout

2. **Password Security**
   - Strong password validation (min 8 chars, complexity requirements)
   - Passwords hashed with Django's default (PBKDF2)
   - Password reset with time-limited tokens

3. **Email Verification**
   - Required before account activation
   - Time-limited verification tokens (24 hours)
   - One-time use tokens

4. **API Security**
   - CORS configuration
   - Rate limiting on authentication endpoints
   - Role-based access control
   - Input validation with serializers

5. **Production Security**
   - HTTPS enforcement
   - Secure cookies
   - XSS protection
   - CSRF protection
   - SQL injection prevention (Django ORM)

## Learning Outcomes

By working with this project, students will learn:

### Backend Skills
- Django project structure and best practices
- Custom user models and authentication
- Django REST Framework API development
- JWT token-based authentication
- Database design and migrations
- Python testing with pytest
- Docker containerization

### Frontend Skills
- Modern React with hooks and context
- TypeScript for type safety
- Form handling with React Hook Form
- Schema validation with Zod
- API integration with Axios
- Protected routing
- Modern UI with Tailwind CSS and shadcn/ui

### DevOps Skills
- Docker and Docker Compose
- Multi-container orchestration
- Environment configuration
- CI/CD concepts
- Production deployment

### Software Engineering Practices
- Code organization and modularity
- Testing strategies
- API design
- Security best practices
- Documentation
- Version control with Git

## Support

For issues or questions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review the code comments and documentation
3. Search existing issues in the repository
4. Create a new issue with detailed information

## License

This project is created for educational purposes. Students are free to use, modify, and extend it for their portfolio projects.

---

**Built with ❤️ for aspiring full-stack developers**

Ready to add your own features? Start with the `apps/documents/` module and implement document upload functionality!
