# Contributing Guide

Thank you for your interest in contributing to the Document Verification System! This guide will help you get started.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Set up the development environment following the README
4. Create a new branch for your feature

## Development Workflow

### 1. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
```

Use branch naming conventions:
- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation updates
- `refactor/` - Code refactoring
- `test/` - Test additions or updates

### 2. Make Your Changes

- Write clean, readable code
- Follow existing code style and patterns
- Add comments for complex logic
- Update documentation if needed

### 3. Write Tests

All new features and bug fixes should include tests:

**Backend (Python)**:
```bash
# Run tests
pytest

# Run specific test file
pytest apps/users/tests/test_models.py

# Run with coverage
pytest --cov
```

**Frontend (TypeScript)**:
```bash
# Run tests
npm run test

# Run with coverage
npm run test:coverage
```

### 4. Code Quality

**Backend**:
```bash
# Format code with Black
black .

# Check linting
flake8 .
```

**Frontend**:
```bash
# Check linting
npm run lint
```

### 5. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git add .
git commit -m "Add document upload feature with S3 integration"
```

Good commit messages:
- Start with a verb (Add, Update, Fix, Remove, Refactor)
- Be concise but descriptive
- Explain the "why" if not obvious

Examples:
- ✅ "Add document upload API endpoint with file validation"
- ✅ "Fix token refresh race condition in axios interceptor"
- ✅ "Update user profile form with avatar upload"
- ❌ "Update stuff"
- ❌ "Fixed bug"

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub with:
- Clear title describing the change
- Description of what was changed and why
- Any relevant issue numbers
- Screenshots (for UI changes)

## Code Style Guidelines

### Backend (Python/Django)

1. **Follow PEP 8**
   - 4 spaces for indentation
   - Max line length: 88 characters (Black default)
   - Use descriptive variable names

2. **Django Conventions**
   - Use class-based views for complex logic
   - Function-based views for simple endpoints
   - Keep views thin, put business logic in services or models
   - Use serializers for validation

3. **Code Organization**
   ```python
   # Order: stdlib, third-party, local
   import os
   from datetime import datetime
   
   from django.db import models
   from rest_framework import serializers
   
   from apps.users.models import User
   ```

### Frontend (TypeScript/React)

1. **TypeScript**
   - Always define types/interfaces
   - Avoid using `any` type
   - Use meaningful type names

2. **React Components**
   - Use functional components with hooks
   - One component per file
   - Props interfaces at the top
   - Use destructuring for props

3. **Naming Conventions**
   - Components: PascalCase (`UserProfile.tsx`)
   - Hooks: camelCase with 'use' prefix (`useAuth.ts`)
   - Utils/Services: camelCase (`storage.ts`, `auth.service.ts`)
   - Types: PascalCase with descriptive names

4. **File Organization**
   ```typescript
   // Order: React, third-party, local components, local utils
   import { useState, useEffect } from 'react';
   import { useNavigate } from 'react-router-dom';
   
   import { Button } from '@/components/ui/button';
   import { useAuth } from '@/hooks/useAuth';
   ```

## Adding New Features

### Adding a New Django App

1. Create app structure in `backend/apps/`:
   ```bash
   mkdir -p backend/apps/your_app
   ```

2. Create necessary files:
   - `__init__.py`
   - `apps.py`
   - `models.py`
   - `serializers.py`
   - `views.py`
   - `urls.py`
   - `admin.py`
   - `tests/`

3. Register in `config/settings/base.py`:
   ```python
   INSTALLED_APPS = [
       ...
       'apps.your_app',
   ]
   ```

4. Add URL patterns in `config/urls.py`

### Adding a New React Page

1. Create page component in `src/pages/`:
   ```typescript
   // src/pages/YourPage.tsx
   export function YourPage() {
     return <div>Your content</div>;
   }
   ```

2. Add route in `src/App.tsx`:
   ```typescript
   <Route path="/your-route" element={<YourPage />} />
   ```

3. For protected routes:
   ```typescript
   <Route
     path="/your-route"
     element={
       <ProtectedRoute>
         <YourPage />
       </ProtectedRoute>
     }
   />
   ```

## Testing Guidelines

### Backend Tests

**Test File Naming**: `test_*.py` in `apps/*/tests/` directory

**What to Test**:
- Model methods and properties
- Serializer validation
- API endpoint responses
- Permission checks
- Business logic

**Example Test Structure**:
```python
import pytest
from apps.users.models import User

@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self):
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        assert user.email == 'test@example.com'
```

### Frontend Tests

**Test File Naming**: `*.test.ts` or `*.test.tsx` in `__tests__/` directories

**What to Test**:
- Component rendering
- User interactions
- Form validation
- API service calls (mocked)
- Hooks behavior

**Example Test Structure**:
```typescript
import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import { Button } from './button';

describe('Button', () => {
  it('renders correctly', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByText('Click me')).toBeInTheDocument();
  });
});
```

## Pull Request Guidelines

### Before Submitting

- [ ] All tests pass
- [ ] Code is formatted (Black/ESLint)
- [ ] No linting errors
- [ ] Documentation updated (if needed)
- [ ] Changes are focused and related
- [ ] Commit messages are clear

### PR Description Template

```markdown
## Description
Brief description of what this PR does

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Changes Made
- Change 1
- Change 2
- Change 3

## Testing
Describe how you tested these changes

## Screenshots (if applicable)
Add screenshots for UI changes

## Related Issues
Closes #issue_number
```

## Code Review Process

1. At least one approval required
2. All tests must pass
3. No merge conflicts
4. Code style checks pass
5. Documentation is updated

## Questions?

- Check the README for basic setup
- Review existing code for patterns
- Ask in discussions or issues

## Recognition

Contributors will be recognized in the project documentation. Thank you for helping make this project better for students worldwide!
