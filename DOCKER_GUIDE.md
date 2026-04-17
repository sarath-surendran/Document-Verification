# Docker Setup Guide

## Docker Command Changes (Important!)

**Modern Docker Desktop (2024+)** uses `docker compose` (with a space), not `docker-compose` (with a hyphen).

### Command Comparison

| Old Command (v1) | New Command (v2+) |
|------------------|-------------------|
| `docker-compose up` | `docker compose up` |
| `docker-compose down` | `docker compose down` |
| `docker-compose ps` | `docker compose ps` |
| `docker-compose logs` | `docker compose logs` |
| `docker-compose exec` | `docker compose exec` |

**All documentation in this project uses the modern `docker compose` syntax.**

## Quick Start

### 1. Verify Docker is Installed and Running

```powershell
# Check Docker version
docker --version

# Check Docker Compose version
docker compose version

# Check Docker is running
docker ps
```

If these commands fail, install or start Docker Desktop.

### 2. Start the Application

```powershell
# Copy environment files
cp backend\.env.example backend\.env
cp frontend\.env.example frontend\.env

# Start all services
docker compose -f docker-compose.dev.yml up -d

# Wait for services to start (30-60 seconds)
Start-Sleep -Seconds 30

# Check status
docker compose -f docker-compose.dev.yml ps
```

### 3. Initialize Database

```powershell
# Run migrations
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate

# Create admin user (interactive)
docker compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser
```

### 4. Access the Application

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000/api
- **Admin Panel**: http://localhost:8000/admin

## Common Docker Commands

### Service Management

```powershell
# Start services
docker compose -f docker-compose.dev.yml up -d

# Stop services
docker compose -f docker-compose.dev.yml down

# Restart a specific service
docker compose -f docker-compose.dev.yml restart backend

# Rebuild and start
docker compose -f docker-compose.dev.yml up -d --build
```

### Viewing Logs

```powershell
# All services
docker compose -f docker-compose.dev.yml logs -f

# Specific service
docker compose -f docker-compose.dev.yml logs -f backend
docker compose -f docker-compose.dev.yml logs -f frontend
docker compose -f docker-compose.dev.yml logs -f postgres

# Last 100 lines
docker compose -f docker-compose.dev.yml logs --tail=100
```

### Container Management

```powershell
# List running containers
docker compose -f docker-compose.dev.yml ps

# Execute command in container
docker compose -f docker-compose.dev.yml exec backend python manage.py shell
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate
docker compose -f docker-compose.dev.yml exec postgres psql -U postgres -d document_verification

# View container resource usage
docker stats
```

### Database Operations

```powershell
# Access PostgreSQL shell
docker compose -f docker-compose.dev.yml exec postgres psql -U postgres -d document_verification

# Run migrations
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate

# Create migrations
docker compose -f docker-compose.dev.yml exec backend python manage.py makemigrations

# Reset database (WARNING: Deletes all data)
docker compose -f docker-compose.dev.yml down -v
docker compose -f docker-compose.dev.yml up -d
docker compose -f docker-compose.dev.yml exec backend python manage.py migrate
```

### Cleanup

```powershell
# Stop and remove containers (keeps data)
docker compose -f docker-compose.dev.yml down

# Stop and remove containers + volumes (deletes data)
docker compose -f docker-compose.dev.yml down -v

# Remove all unused Docker resources
docker system prune -a

# Remove all volumes (WARNING: Deletes all data)
docker volume prune
```

## Troubleshooting

### Issue: "docker-compose is not recognized"

**Solution**: Use `docker compose` (space) instead of `docker-compose` (hyphen).

Modern Docker Desktop includes Compose V2 as a plugin, accessed via `docker compose`.

### Issue: Port Already in Use

**Symptom**: Error like "port 5173 is already allocated"

**Solution**:
```powershell
# Check what's using the port
netstat -ano | findstr :5173
netstat -ano | findstr :8000

# Kill the process or change ports in docker-compose.dev.yml
```

### Issue: Containers Won't Start

**Solution**:
```powershell
# Check Docker Desktop is running
docker ps

# View detailed logs
docker compose -f docker-compose.dev.yml logs

# Rebuild containers
docker compose -f docker-compose.dev.yml down
docker compose -f docker-compose.dev.yml up --build -d
```

### Issue: Backend Can't Connect to Database

**Symptom**: "could not connect to server"

**Solution**:
```powershell
# Check PostgreSQL is running
docker compose -f docker-compose.dev.yml ps postgres

# Check PostgreSQL logs
docker compose -f docker-compose.dev.yml logs postgres

# Ensure DB_HOST=postgres in backend/.env (not localhost)
```

### Issue: Frontend Can't Reach Backend

**Symptom**: Network errors in browser console

**Solution**:
1. Check backend is running: `docker compose -f docker-compose.dev.yml ps`
2. Verify VITE_API_URL in `frontend/.env` is `http://localhost:8000/api`
3. Check CORS settings in backend allow `http://localhost:5173`

### Issue: Changes Not Reflecting

**Backend Changes**:
```powershell
docker compose -f docker-compose.dev.yml restart backend
```

**Frontend Changes**:
- Should auto-reload (Vite HMR)
- If not, check browser console for errors

**Dependency Changes**:
```powershell
# Backend
docker compose -f docker-compose.dev.yml down
docker compose -f docker-compose.dev.yml up --build -d

# Frontend
docker compose -f docker-compose.dev.yml restart frontend
```

## Production Deployment

### Build for Production

```powershell
# Build production images
docker compose build

# Start production services
docker compose up -d

# Run migrations
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py collectstatic --noinput

# Create superuser
docker compose exec backend python manage.py createsuperuser
```

### Health Checks

```powershell
# Check all services are healthy
docker compose ps

# Test backend
curl http://localhost/api/

# Test frontend
curl http://localhost/
```

## Docker Compose File Differences

### Development (`docker-compose.dev.yml`)
- ✅ Hot reload enabled
- ✅ Ports exposed for debugging
- ✅ Volume mounts for code changes
- ✅ Console email backend
- ✅ Debug mode enabled

### Production (`docker-compose.yml`)
- ✅ Optimized builds
- ✅ Gunicorn for backend
- ✅ Nginx for frontend
- ✅ Health checks
- ✅ Security hardened
- ✅ No port exposure (via Nginx only)

## Performance Tips

### Speed Up Build Times

```powershell
# Use build cache
docker compose -f docker-compose.dev.yml build

# Build specific service only
docker compose -f docker-compose.dev.yml build backend
```

### Reduce Container Size

- Backend: Uses Python slim image
- Frontend: Multi-stage build (Node → Nginx)
- PostgreSQL: Alpine variant

### Volume Performance

On Windows, use WSL2 backend for better performance:
- Docker Desktop → Settings → General → Use WSL 2

## Useful Docker Desktop Features

1. **Dashboard**: View all containers, logs, and resource usage
2. **Volumes**: Manage persistent data
3. **Images**: View and clean up images
4. **Dev Environments**: (Optional) Cloud-based development

## Getting Help

If Docker issues persist:

1. **Restart Docker Desktop**: Often fixes connection issues
2. **Check Docker Desktop Settings**: Ensure resources (CPU, Memory) are adequate
3. **Update Docker Desktop**: Ensure you're on the latest version
4. **Check Docker Docs**: https://docs.docker.com/compose/

---

**Quick Reference**: Always use `docker compose` (space) for modern Docker Desktop!
