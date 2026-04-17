# Backend - Django REST API

This is the backend API for the Document Verification System.

## Structure

```
backend/
├── config/              # Project configuration
│   ├── settings/       # Environment-specific settings
│   │   ├── base.py    # Shared configuration
│   │   ├── development.py
│   │   └── production.py
│   ├── urls.py        # Root URL configuration
│   ├── wsgi.py        # WSGI configuration
│   └── asgi.py        # ASGI configuration
├── apps/               # Django applications
│   ├── users/         # User management & authentication
│   └── documents/     # Placeholder for document features
└── requirements/       # Python dependencies
```

## Local Development

### 1. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux
```

### 2. Install Dependencies

```bash
pip install -r requirements/development.txt
```

### 3. Configure Environment

```bash
cp .env.example .env
```

### 4. Run Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov

# Run specific app tests
pytest apps/users/tests/
```

## Code Formatting

```bash
# Format code
black .

# Check style
flake8 .
```

## Creating New Apps

```bash
# Create new Django app
mkdir apps/your_app
cd apps/your_app

# Create necessary files (see users app as reference)
```

## API Endpoints

See main [README.md](../README.md) for complete API documentation.

## Adding New Features

1. Create models in `apps/your_app/models.py`
2. Create serializers in `apps/your_app/serializers.py`
3. Create views in `apps/your_app/views.py`
4. Add URL patterns in `apps/your_app/urls.py`
5. Register in admin in `apps/your_app/admin.py`
6. Write tests in `apps/your_app/tests/`
7. Add app to `INSTALLED_APPS` in `config/settings/base.py`
