"""
Database initialization script for development.
Creates sample users with different roles for testing.
"""
import os
import sys
import django

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.development')
django.setup()

from apps.users.models import User, UserRole


def create_sample_users():
    print("Creating sample users...")
    
    if User.objects.filter(email='admin@example.com').exists():
        print("Sample users already exist. Skipping...")
        return
    
    admin = User.objects.create_user(
        email='admin@example.com',
        password='Admin123!',
        first_name='Admin',
        last_name='User',
        role=UserRole.ADMIN,
        email_verified=True,
        is_active=True,
        is_staff=True,
        is_superuser=True
    )
    print(f"✓ Created admin: {admin.email}")
    
    reviewer = User.objects.create_user(
        email='reviewer@example.com',
        password='Reviewer123!',
        first_name='Reviewer',
        last_name='User',
        role=UserRole.REVIEWER,
        email_verified=True,
        is_active=True
    )
    print(f"✓ Created reviewer: {reviewer.email}")
    
    user = User.objects.create_user(
        email='user@example.com',
        password='User123!',
        first_name='Regular',
        last_name='User',
        role=UserRole.USER,
        email_verified=True,
        is_active=True
    )
    print(f"✓ Created user: {user.email}")
    
    print("\n" + "="*50)
    print("Sample users created successfully!")
    print("="*50)
    print("\nLogin credentials:")
    print("-" * 50)
    print(f"Admin:    admin@example.com / Admin123!")
    print(f"Reviewer: reviewer@example.com / Reviewer123!")
    print(f"User:     user@example.com / User123!")
    print("-" * 50)


if __name__ == '__main__':
    create_sample_users()
