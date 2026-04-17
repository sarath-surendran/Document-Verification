# Development Guide

Detailed guide for developers working on the Document Verification System.

## Architecture Overview

### Backend Architecture

The backend follows a modular architecture with clear separation of concerns:

**Layer Structure**:
1. **Models Layer** (`models.py`) - Data structures and business logic
2. **Serializers Layer** (`serializers.py`) - Data validation and transformation
3. **Views Layer** (`views.py`) - Request handling and response
4. **Permissions Layer** (`permissions.py`) - Access control
5. **URL Layer** (`urls.py`) - Routing

**Key Patterns**:
- Each app is self-contained and focused on a single domain
- Business logic lives in models, not views
- Views are thin and delegate to serializers/models
- Permissions are declarative and reusable

### Frontend Architecture

The frontend uses modern React patterns:

**Component Hierarchy**:
```
App
├── AuthProvider (Context)
├── BrowserRouter
    ├── Public Routes (Login, Register)
    └── Protected Routes
        └── DashboardLayout
            └── Page Components
```

**Data Flow**:
1. User interacts with UI component
2. Component calls service layer
3. Service makes API request (with auth token)
4. Response updates React state
5. UI re-renders

## Development Workflow

### Starting Development

1. **Start Docker services**:
   ```bash
   docker compose -f docker-compose.dev.yml up -d
   ```

2. **Watch logs**:
   ```bash
   docker compose -f docker-compose.dev.yml logs -f
   ```

**Note**: Use `docker compose` (space) for Docker Desktop v2.0+.

3. **Access services**:
   - Frontend: http://localhost:5173 (auto-reload)
   - Backend: http://localhost:8000
   - Database: localhost:5432

### Making Changes

**Backend Changes**:
1. Edit files in `backend/`
2. Restart backend container:
   ```bash
   docker compose -f docker-compose.dev.yml restart backend
   ```

**Frontend Changes**:
- Changes auto-reload via Vite HMR
- No restart needed!

**Database Changes**:
1. Edit models in `models.py`
2. Create migration:
   ```bash
   docker-compose exec backend python manage.py makemigrations
   ```
3. Apply migration:
   ```bash
   docker-compose exec backend python manage.py migrate
   ```

## Testing Strategy

### Backend Testing

**Unit Tests** - Test individual components:
- Model methods
- Serializer validation
- Permission logic

**Integration Tests** - Test API endpoints:
- Authentication flow
- CRUD operations
- Permission enforcement

**Run Tests**:
```bash
# All tests
docker-compose exec backend pytest

# Specific module
docker-compose exec backend pytest apps/users/

# With output
docker-compose exec backend pytest -v

# With coverage
docker-compose exec backend pytest --cov
```

### Frontend Testing

**Component Tests**:
- Rendering
- User interactions
- Props validation

**Service Tests**:
- API calls (mocked)
- Error handling
- Token management

**Run Tests**:
```bash
cd frontend
npm run test

# Watch mode
npm run test -- --watch
```

## Debugging

### Backend Debugging

**Print Debugging**:
```python
import logging
logger = logging.getLogger(__name__)

logger.info(f"User {user.email} logged in")
logger.error(f"Error: {str(e)}")
```

**Django Shell**:
```bash
docker-compose exec backend python manage.py shell

# Then in shell:
from apps.users.models import User
users = User.objects.all()
```

**View Database**:
```bash
docker-compose exec postgres psql -U postgres -d document_verification

# Then in psql:
\dt                    # List tables
\d users              # Describe table
SELECT * FROM users;  # Query
```

### Frontend Debugging

**Browser DevTools**:
- Console for logs
- Network tab for API calls
- React DevTools extension

**Debug API Calls**:
```typescript
// In service files
console.log('Request:', data);
console.log('Response:', response.data);
```

## Code Quality

### Backend Quality Checks

```bash
# Format code
docker-compose exec backend black .

# Check linting
docker-compose exec backend flake8 .

# Type checking (if using mypy)
docker-compose exec backend mypy .
```

### Frontend Quality Checks

```bash
cd frontend

# Lint
npm run lint

# Type check
npm run build  # TypeScript checks during build
```

## Performance Optimization

### Backend

1. **Database Queries**:
   - Use `select_related()` for foreign keys
   - Use `prefetch_related()` for many-to-many
   - Add database indexes on frequently queried fields

2. **API Response Time**:
   - Use pagination for list endpoints
   - Implement caching with Redis (future)
   - Optimize serializers (use `only()` fields)

### Frontend

1. **Bundle Size**:
   - Code splitting with React.lazy()
   - Tree shaking (automatic with Vite)
   - Optimize images

2. **Rendering Performance**:
   - Use React.memo() for expensive components
   - Implement virtualization for long lists
   - Debounce search inputs

## Security Checklist

- [ ] Never commit `.env` files
- [ ] Use environment variables for secrets
- [ ] Validate all user inputs
- [ ] Sanitize data before rendering
- [ ] Use parameterized queries (Django ORM handles this)
- [ ] Implement rate limiting
- [ ] Keep dependencies updated
- [ ] Use HTTPS in production
- [ ] Enable CORS only for trusted origins
- [ ] Implement CSRF protection

## Database Management

### Creating Migrations

```bash
# After model changes
docker-compose exec backend python manage.py makemigrations

# Name migrations descriptively
docker-compose exec backend python manage.py makemigrations --name add_subscription_fields
```

### Applying Migrations

```bash
# Apply all pending migrations
docker-compose exec backend python manage.py migrate

# Apply specific app migrations
docker-compose exec backend python manage.py migrate users

# Rollback migration
docker-compose exec backend python manage.py migrate users 0001
```

### Database Backups

```bash
# Backup
docker-compose exec postgres pg_dump -U postgres document_verification > backup.sql

# Restore
docker-compose exec -T postgres psql -U postgres document_verification < backup.sql
```

## Adding New Django Apps

Follow this checklist when creating a new app:

1. **Create Directory Structure**:
   ```
   backend/apps/your_app/
   ├── __init__.py
   ├── apps.py
   ├── models.py
   ├── serializers.py
   ├── views.py
   ├── urls.py
   ├── permissions.py
   ├── admin.py
   └── tests/
       ├── __init__.py
       ├── test_models.py
       ├── test_serializers.py
       └── test_views.py
   ```

2. **Register App** in `config/settings/base.py`
3. **Create Models** with proper relationships
4. **Create Serializers** for API
5. **Create Views** (ViewSets or APIViews)
6. **Add URL Patterns** in app and root urls.py
7. **Register in Admin** for admin panel access
8. **Write Tests** for all functionality

## API Design Guidelines

### RESTful Conventions

- Use proper HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Use plural nouns for resources (`/users/`, not `/user/`)
- Use nested routes for relationships (`/users/123/documents/`)
- Return appropriate status codes

### Response Format

**Success Responses**:
```json
{
  "id": "uuid",
  "field": "value",
  ...
}
```

**List Responses**:
```json
{
  "count": 100,
  "next": "http://api.example.org/users/?page=2",
  "previous": null,
  "results": [...]
}
```

**Error Responses**:
```json
{
  "error": "Error message",
  "detail": "More details if applicable"
}
```

or for validation errors:
```json
{
  "field_name": ["Error message 1", "Error message 2"]
}
```

## Git Best Practices

### Commit Messages

Format: `<type>: <description>`

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Test additions/updates
- `chore`: Build process or auxiliary tool changes

Examples:
```
feat: Add document upload API endpoint
fix: Resolve token refresh race condition
docs: Update API documentation with new endpoints
refactor: Extract email sending to separate service
test: Add integration tests for review workflow
```

### Branch Strategy

- `main` - Production-ready code
- `develop` - Development branch
- `feature/*` - New features
- `fix/*` - Bug fixes
- `hotfix/*` - Urgent production fixes

## Useful Commands

### Django Management

```bash
# Create app
python manage.py startapp app_name

# Database shell
python manage.py dbshell

# Python shell with Django context
python manage.py shell

# Check for issues
python manage.py check

# Show migrations
python manage.py showmigrations

# Create admin user
python manage.py createsuperuser
```

### Docker Management

```bash
# View running containers
docker compose ps

# View resource usage
docker stats

# Clean up
docker compose down -v  # Remove volumes
docker system prune     # Clean up unused images

# Rebuild specific service
docker compose up --build backend
```

## Resources

### Documentation
- [Django Docs](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [React Docs](https://react.dev/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [shadcn/ui](https://ui.shadcn.com/)

### Learning Resources
- Django REST Framework tutorial
- React TypeScript best practices
- JWT authentication explained
- Docker compose networking
- PostgreSQL optimization

## Next Steps for Students

Ready to extend the project? Here are suggested learning paths:

**Beginner**:
1. Add user profile picture upload
2. Implement basic document model
3. Create document list page

**Intermediate**:
1. Add document upload with S3
2. Implement review workflow
3. Add email notifications

**Advanced**:
1. Integrate AI for document analysis
2. Add payment system with Stripe
3. Implement real-time updates with WebSocket
4. Add comprehensive analytics

Good luck and happy coding! 🚀
