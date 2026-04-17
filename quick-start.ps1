# Quick Start Script for Document Verification System
# Run this script to set up the project quickly

# Ensure the console can render the Unicode glyphs (checkmarks, arrows) used below
try {
    [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
    $OutputEncoding = [System.Text.UTF8Encoding]::new()
} catch {}

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Document Verification System Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Docker is running
Write-Host "Checking Docker..." -ForegroundColor Yellow
try {
    docker --version | Out-Null
    Write-Host "✓ Docker is installed" -ForegroundColor Green
} catch {
    Write-Host "✗ Docker is not installed or not running" -ForegroundColor Red
    Write-Host "Please install Docker Desktop and try again" -ForegroundColor Red
    exit 1
}

# Check if Docker Compose is available
try {
    docker compose version | Out-Null
    Write-Host "✓ Docker Compose is available" -ForegroundColor Green
} catch {
    Write-Host "✗ Docker Compose is not available" -ForegroundColor Red
    Write-Host "Please ensure Docker Desktop is installed and running" -ForegroundColor Red
    exit 1
}

Write-Host ""

# Copy environment files
Write-Host "Setting up environment files..." -ForegroundColor Yellow

if (-Not (Test-Path "backend\.env")) {
    Copy-Item "backend\.env.example" "backend\.env"
    Write-Host "✓ Created backend/.env" -ForegroundColor Green
} else {
    Write-Host "→ backend/.env already exists" -ForegroundColor Gray
}

if (-Not (Test-Path "frontend\.env")) {
    Copy-Item "frontend\.env.example" "frontend\.env"
    Write-Host "✓ Created frontend/.env" -ForegroundColor Green
} else {
    Write-Host "→ frontend/.env already exists" -ForegroundColor Gray
}

Write-Host ""

# Start Docker services
Write-Host "Starting Docker services..." -ForegroundColor Yellow
Write-Host "This may take a few minutes on first run..." -ForegroundColor Gray
docker compose -f docker-compose.dev.yml up -d

Write-Host ""
Write-Host "Waiting for services to be ready..." -ForegroundColor Yellow
Start-Sleep -Seconds 10

# Generate any missing migrations (e.g. for the custom users app on first run)
Write-Host ""
Write-Host "Generating database migrations..." -ForegroundColor Yellow
docker compose -f docker-compose.dev.yml exec -T backend python manage.py makemigrations

# Run migrations
Write-Host ""
Write-Host "Running database migrations..." -ForegroundColor Yellow
docker compose -f docker-compose.dev.yml exec -T backend python manage.py migrate

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Create an admin user:" -ForegroundColor White
Write-Host "   docker compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Access the application:" -ForegroundColor White
Write-Host "   Frontend:  http://localhost:5173" -ForegroundColor Gray
Write-Host "   Backend:   http://localhost:8000/api" -ForegroundColor Gray
Write-Host "   Admin:     http://localhost:8000/admin" -ForegroundColor Gray
Write-Host ""
Write-Host "3. View logs:" -ForegroundColor White
Write-Host "   docker compose -f docker-compose.dev.yml logs -f" -ForegroundColor Gray
Write-Host ""
Write-Host "4. Stop services:" -ForegroundColor White
Write-Host "   docker compose -f docker-compose.dev.yml down" -ForegroundColor Gray
Write-Host ""
Write-Host "For detailed instructions, see SETUP_GUIDE.md" -ForegroundColor Cyan
Write-Host ""
