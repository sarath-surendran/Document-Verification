import pytest
from datetime import timedelta
from django.utils import timezone
from django.core.exceptions import ValidationError
from apps.users.models import User, UserRole, EmailVerificationToken, PasswordResetToken


@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self):
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User'
        )
        assert user.email == 'test@example.com'
        assert user.check_password('testpass123')
        assert user.role == UserRole.USER
        assert not user.email_verified
        assert user.full_name == 'Test User'

    def test_create_superuser(self):
        user = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123',
            first_name='Admin',
            last_name='User'
        )
        assert user.is_superuser
        assert user.is_staff
        assert user.is_active
        assert user.email_verified
        assert user.role == UserRole.ADMIN

    def test_user_email_must_be_unique(self):
        User.objects.create_user(
            email='test@example.com',
            password='testpass123'
        )
        with pytest.raises(Exception):
            User.objects.create_user(
                email='test@example.com',
                password='testpass456'
            )

    def test_user_without_email_fails(self):
        with pytest.raises(ValueError, match='The Email field must be set'):
            User.objects.create_user(email='', password='testpass123')

    def test_user_full_name(self):
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123',
            first_name='John',
            last_name='Doe'
        )
        assert user.full_name == 'John Doe'
        
        user_no_name = User.objects.create_user(
            email='noname@example.com',
            password='testpass123'
        )
        assert user_no_name.full_name == 'noname@example.com'

    def test_is_reviewer_or_admin(self):
        user = User.objects.create_user(email='user@example.com', password='pass', role=UserRole.USER)
        reviewer = User.objects.create_user(email='reviewer@example.com', password='pass', role=UserRole.REVIEWER)
        admin = User.objects.create_user(email='admin@example.com', password='pass', role=UserRole.ADMIN)
        
        assert not user.is_reviewer_or_admin()
        assert reviewer.is_reviewer_or_admin()
        assert admin.is_reviewer_or_admin()

    def test_is_admin_user(self):
        user = User.objects.create_user(email='user@example.com', password='pass', role=UserRole.USER)
        admin = User.objects.create_user(email='admin@example.com', password='pass', role=UserRole.ADMIN)
        
        assert not user.is_admin_user()
        assert admin.is_admin_user()


@pytest.mark.django_db
class TestEmailVerificationToken:
    def test_create_verification_token(self):
        user = User.objects.create_user(email='test@example.com', password='pass')
        expires_at = timezone.now() + timedelta(hours=24)
        token = EmailVerificationToken.objects.create(
            user=user,
            token='test-token',
            expires_at=expires_at
        )
        assert token.user == user
        assert token.is_valid()

    def test_expired_token_is_invalid(self):
        user = User.objects.create_user(email='test@example.com', password='pass')
        expires_at = timezone.now() - timedelta(hours=1)
        token = EmailVerificationToken.objects.create(
            user=user,
            token='expired-token',
            expires_at=expires_at
        )
        assert not token.is_valid()

    def test_used_token_is_invalid(self):
        user = User.objects.create_user(email='test@example.com', password='pass')
        expires_at = timezone.now() + timedelta(hours=24)
        token = EmailVerificationToken.objects.create(
            user=user,
            token='used-token',
            expires_at=expires_at,
            used=True
        )
        assert not token.is_valid()


@pytest.mark.django_db
class TestPasswordResetToken:
    def test_create_reset_token(self):
        user = User.objects.create_user(email='test@example.com', password='pass')
        expires_at = timezone.now() + timedelta(hours=1)
        token = PasswordResetToken.objects.create(
            user=user,
            token='reset-token',
            expires_at=expires_at
        )
        assert token.user == user
        assert token.is_valid()

    def test_expired_reset_token_is_invalid(self):
        user = User.objects.create_user(email='test@example.com', password='pass')
        expires_at = timezone.now() - timedelta(minutes=30)
        token = PasswordResetToken.objects.create(
            user=user,
            token='expired-token',
            expires_at=expires_at
        )
        assert not token.is_valid()
