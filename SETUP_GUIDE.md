# Quick Setup Guide for Students

This guide will help you get the Document Verification System running on your machine in minutes.

## Step 1: Prerequisites Check

Before starting, ensure you have:

- [ ] Docker Desktop installed and running
- [ ] Git installed
- [ ] A code editor (VS Code recommended)
- [ ] A Gmail account (for sending verification emails)

## Step 2: Clone the Repository

```bash
git clone <your-repository-url>
cd document-verification
```

## Step 3: Configure Environment

### Backend Configuration

```bash
# Copy the example file
cp backend/.env.example backend/.env
```

Open `backend/.env` and update these settings:

```env
# Generate a secret key (you can use: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
SECRET_KEY=your-generated-secret-key

# For email verification (use Gmail App Password)
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-specific-password
```

**How to get Gmail App Password**:
1. Go to Google Account settings
2. Security → 2-Step Verification (enable it)
3. Security → App passwords
4. Generate a new app password
5. Copy the 16-character password to your `.env` file

### Frontend Configuration

```bash
cp frontend/.env.example frontend/.env
```

No changes needed for development!

## Step 4: Start the Application

```bash
# Start all services (database, backend, frontend)
docker compose -f docker-compose.dev.yml up -d
```

**Important**: Modern Docker Desktop uses `docker compose` (space), not `docker-compose` (hyphen).

Wait for all services to start (about 1-2 minutes first time).

## Step 5: Initialize Database

```bash
# Run database migrations
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate

# Create admin account
docker compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser
```

Follow the prompts to create your admin account.

## Step 6: Access the Application

Open your browser and go to:

- **Frontend (User Interface)**: http://localhost:5173
- **Backend API**: http://localhost:8000/api
- **Django Admin Panel**: http://localhost:8000/admin

## Step 7: Test the System

1. **Register a new account** at http://localhost:5173/register
2. **Check your terminal** for the verification email (in development, emails are printed to console)
3. **Copy the verification link** from the console output
4. **Paste it in your browser** to verify your email
5. **Login** with your credentials
6. **Explore** the dashboard!

## Common Commands

### View Application Logs

```bash
# All services
docker compose -f docker-compose.dev.yml logs -f

# Backend only
docker compose -f docker-compose.dev.yml logs -f backend

# Frontend only
docker compose -f docker-compose.dev.yml logs -f frontend
```

### Stop the Application

```bash
docker compose -f docker-compose.dev.yml down
```

### Restart After Code Changes

Backend changes require restart:
```bash
docker compose -f docker-compose.dev.yml restart backend
```

Frontend changes auto-reload (no restart needed)!

### Reset Database (Start Fresh)

```bash
docker compose -f docker-compose.dev.yml down -v
docker compose -f docker-compose.dev.yml up -d
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate
docker compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser
```

## Troubleshooting

### Port Already in Use

If you get port errors:

```bash
# Check what's using the port (Windows)
netstat -ano | findstr :8000
netstat -ano | findstr :5173

# Kill the process or stop the conflicting service
```

### Docker Issues

```bash
# Restart Docker Desktop
# Then rebuild containers
docker compose -f docker-compose.dev.yml down
docker compose -f docker-compose.dev.yml up --build -d
```

### Database Connection Error

```bash
# Make sure PostgreSQL container is healthy
docker compose -f docker-compose.dev.yml ps

# Check logs
docker compose -f docker-compose.dev.yml logs postgres
```

## Next Steps

Now that you have the foundation running:

1. **Explore the code**: Start with `backend/apps/users/` and `frontend/src/pages/`
2. **Run the tests**: See how testing works
3. **Read the main README**: Understand the architecture
4. **Plan your features**: What will you add to make it yours?

### Suggested First Features to Add

1. **Document Upload Module**
   - Create `apps/documents/models.py` with Document model
   - Add file upload API endpoint
   - Create upload UI in React

2. **Profile Picture Upload**
   - Extend the profile page
   - Add image preview
   - Handle file uploads

3. **User List for Admins**
   - Create admin page showing all users
   - Add search and filtering
   - Implement pagination

4. **Dashboard Statistics**
   - Replace placeholder stats with real data
   - Add charts with Chart.js or Recharts

## Need Help?

- Check the [README.md](README.md) for detailed documentation
- Review [CONTRIBUTING.md](CONTRIBUTING.md) for code standards
- Look at existing code for patterns and examples
- Test your changes thoroughly

**Good luck building your job-ready project!** 🚀
