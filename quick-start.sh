#!/bin/bash
# Quick Start Script for Document Verification System
# Run this script to set up the project quickly

echo "========================================"
echo "Document Verification System Setup"
echo "========================================"
echo ""

# Check if Docker is running
echo "Checking Docker..."
if ! command -v docker &> /dev/null; then
    echo "✗ Docker is not installed"
    echo "Please install Docker and try again"
    exit 1
fi
echo "✓ Docker is installed"

# Check if Docker Compose is available
if ! docker compose version &> /dev/null; then
    echo "✗ Docker Compose is not available"
    echo "Please ensure Docker Desktop is installed and running"
    exit 1
fi
echo "✓ Docker Compose is available"
echo ""

# Copy environment files
echo "Setting up environment files..."
if [ ! -f "backend/.env" ]; then
    cp backend/.env.example backend/.env
    echo "✓ Created backend/.env"
else
    echo "→ backend/.env already exists"
fi

if [ ! -f "frontend/.env" ]; then
    cp frontend/.env.example frontend/.env
    echo "✓ Created frontend/.env"
else
    echo "→ frontend/.env already exists"
fi

echo ""

# Start Docker services
echo "Starting Docker services..."
echo "This may take a few minutes on first run..."
docker compose -f docker-compose.dev.yml up -d

echo ""
echo "Waiting for services to be ready..."
sleep 10

# Generate any missing migrations (e.g. for the custom users app on first run)
echo ""
echo "Generating database migrations..."
docker compose -f docker-compose.dev.yml exec -T backend python manage.py makemigrations

# Run migrations
echo ""
echo "Running database migrations..."
docker compose -f docker-compose.dev.yml exec -T backend python manage.py migrate

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Create an admin user:"
echo "   docker compose -f docker-compose.dev.yml exec backend python manage.py createsuperuser"
echo ""
echo "2. Access the application:"
echo "   Frontend:  http://localhost:5173"
echo "   Backend:   http://localhost:8000/api"
echo "   Admin:     http://localhost:8000/admin"
echo ""
echo "3. View logs:"
echo "   docker compose -f docker-compose.dev.yml logs -f"
echo ""
echo "4. Stop services:"
echo "   docker compose -f docker-compose.dev.yml down"
echo ""
echo "For detailed instructions, see SETUP_GUIDE.md"
echo ""
