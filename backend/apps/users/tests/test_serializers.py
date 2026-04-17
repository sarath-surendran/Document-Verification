import pytest
from apps.users.models import User, UserRole
from apps.users.serializers import (
    UserSerializer,
    UserRegistrationSerializer,
    UserLoginSerializer,
    PasswordResetConfirmSerializer,
)


@pytest.mark.django_db
class TestUserSerializer:
    def test_user_serialization(self):
        user = User.objects.create_user(
            email='test@example.com',
            password='testpass123',
            first_name='Test',
            last_name='User',
            role=UserRole.USER
        )
        serializer = UserSerializer(user)
        data = serializer.data
        
        assert data['email'] == 'test@example.com'
        assert data['first_name'] == 'Test'
        assert data['last_name'] == 'User'
        assert data['full_name'] == 'Test User'
        assert data['role'] == UserRole.USER
        assert 'password' not in data


@pytest.mark.django_db
class TestUserRegistrationSerializer:
    def test_valid_registration(self):
        data = {
            'email': 'newuser@example.com',
            'password': 'StrongPass123!',
            'password_confirm': 'StrongPass123!',
            'first_name': 'New',
            'last_name': 'User',
            'phone': '+1234567890'
        }
        serializer = UserRegistrationSerializer(data=data)
        assert serializer.is_valid()
        user = serializer.save()
        assert user.email == 'newuser@example.com'
        assert user.check_password('StrongPass123!')
        assert not user.is_active

    def test_password_mismatch(self):
        data = {
            'email': 'test@example.com',
            'password': 'StrongPass123!',
            'password_confirm': 'DifferentPass123!',
            'first_name': 'Test',
            'last_name': 'User'
        }
        serializer = UserRegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors

    def test_weak_password_validation(self):
        data = {
            'email': 'test@example.com',
            'password': '123',
            'password_confirm': '123',
            'first_name': 'Test',
            'last_name': 'User'
        }
        serializer = UserRegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors

    def test_missing_required_fields(self):
        data = {
            'email': 'test@example.com',
            'password': 'StrongPass123!',
            'password_confirm': 'StrongPass123!',
        }
        serializer = UserRegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'first_name' in serializer.errors
        assert 'last_name' in serializer.errors


class TestUserLoginSerializer:
    def test_valid_login_data(self):
        data = {
            'email': 'test@example.com',
            'password': 'testpass123'
        }
        serializer = UserLoginSerializer(data=data)
        assert serializer.is_valid()

    def test_missing_email(self):
        data = {'password': 'testpass123'}
        serializer = UserLoginSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors

    def test_missing_password(self):
        data = {'email': 'test@example.com'}
        serializer = UserLoginSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors


class TestPasswordResetConfirmSerializer:
    def test_valid_reset_data(self):
        data = {
            'token': 'some-token',
            'password': 'NewStrongPass123!',
            'password_confirm': 'NewStrongPass123!'
        }
        serializer = PasswordResetConfirmSerializer(data=data)
        assert serializer.is_valid()

    def test_password_mismatch(self):
        data = {
            'token': 'some-token',
            'password': 'NewStrongPass123!',
            'password_confirm': 'DifferentPass123!'
        }
        serializer = PasswordResetConfirmSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors
