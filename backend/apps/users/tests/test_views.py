import pytest
from datetime import timedelta
from django.utils import timezone
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from apps.users.models import User, UserRole, EmailVerificationToken, PasswordResetToken


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    return User.objects.create_user(
        email='user@example.com',
        password='TestPass123!',
        first_name='Test',
        last_name='User',
        role=UserRole.USER,
        email_verified=True,
        is_active=True
    )


@pytest.fixture
def admin():
    return User.objects.create_user(
        email='admin@example.com',
        password='AdminPass123!',
        first_name='Admin',
        last_name='User',
        role=UserRole.ADMIN,
        email_verified=True,
        is_active=True
    )


@pytest.mark.django_db
class TestRegistrationView:
    def test_successful_registration(self, api_client):
        data = {
            'email': 'newuser@example.com',
            'password': 'StrongPass123!',
            'password_confirm': 'StrongPass123!',
            'first_name': 'New',
            'last_name': 'User',
            'phone': '+1234567890'
        }
        response = api_client.post('/api/auth/register/', data)
        
        assert response.status_code == status.HTTP_201_CREATED
        assert 'message' in response.data
        assert User.objects.filter(email='newuser@example.com').exists()
        
        user = User.objects.get(email='newuser@example.com')
        assert not user.is_active
        assert not user.email_verified
        assert EmailVerificationToken.objects.filter(user=user).exists()

    def test_registration_with_existing_email(self, api_client, user):
        data = {
            'email': user.email,
            'password': 'StrongPass123!',
            'password_confirm': 'StrongPass123!',
            'first_name': 'New',
            'last_name': 'User'
        }
        response = api_client.post('/api/auth/register/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_registration_with_weak_password(self, api_client):
        data = {
            'email': 'newuser@example.com',
            'password': '123',
            'password_confirm': '123',
            'first_name': 'New',
            'last_name': 'User'
        }
        response = api_client.post('/api/auth/register/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'password' in response.data


@pytest.mark.django_db
class TestEmailVerificationView:
    def test_successful_verification(self, api_client):
        user = User.objects.create_user(
            email='test@example.com',
            password='pass',
            is_active=False
        )
        expires_at = timezone.now() + timedelta(hours=24)
        token = EmailVerificationToken.objects.create(
            user=user,
            token='valid-token',
            expires_at=expires_at
        )
        
        response = api_client.post(f'/api/auth/verify-email/valid-token/')
        
        assert response.status_code == status.HTTP_200_OK
        user.refresh_from_db()
        assert user.email_verified
        assert user.is_active
        
        token.refresh_from_db()
        assert token.used

    def test_expired_token_verification(self, api_client):
        user = User.objects.create_user(
            email='test@example.com',
            password='pass',
            is_active=False
        )
        expires_at = timezone.now() - timedelta(hours=1)
        EmailVerificationToken.objects.create(
            user=user,
            token='expired-token',
            expires_at=expires_at
        )
        
        response = api_client.post(f'/api/auth/verify-email/expired-token/')
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_invalid_token_verification(self, api_client):
        response = api_client.post(f'/api/auth/verify-email/nonexistent-token/')
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestLoginView:
    def test_successful_login(self, api_client, user):
        data = {
            'email': 'user@example.com',
            'password': 'TestPass123!'
        }
        response = api_client.post('/api/auth/login/', data)
        
        assert response.status_code == status.HTTP_200_OK
        assert 'access' in response.data
        assert 'refresh' in response.data
        assert 'user' in response.data
        assert response.data['user']['email'] == user.email

    def test_login_with_invalid_credentials(self, api_client, user):
        data = {
            'email': 'user@example.com',
            'password': 'WrongPassword'
        }
        response = api_client.post('/api/auth/login/', data)
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_login_with_unverified_email(self, api_client):
        user = User.objects.create_user(
            email='unverified@example.com',
            password='TestPass123!',
            is_active=True,
            email_verified=False
        )
        data = {
            'email': 'unverified@example.com',
            'password': 'TestPass123!'
        }
        response = api_client.post('/api/auth/login/', data)
        assert response.status_code == status.HTTP_403_FORBIDDEN
        assert 'Email not verified' in response.data['error']

    def test_login_with_inactive_account(self, api_client):
        user = User.objects.create_user(
            email='inactive@example.com',
            password='TestPass123!',
            is_active=False
        )
        data = {
            'email': 'inactive@example.com',
            'password': 'TestPass123!'
        }
        response = api_client.post('/api/auth/login/', data)
        assert response.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
class TestLogoutView:
    def test_successful_logout(self, api_client, user):
        api_client.force_authenticate(user=user)
        
        from rest_framework_simplejwt.tokens import RefreshToken
        refresh = RefreshToken.for_user(user)
        
        data = {'refresh': str(refresh)}
        response = api_client.post('/api/auth/logout/', data)
        
        assert response.status_code == status.HTTP_200_OK

    def test_logout_without_token(self, api_client, user):
        api_client.force_authenticate(user=user)
        response = api_client.post('/api/auth/logout/', {})
        assert response.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
class TestPasswordResetFlow:
    def test_password_reset_request(self, api_client, user):
        data = {'email': user.email}
        response = api_client.post('/api/auth/password-reset/', data)
        
        assert response.status_code == status.HTTP_200_OK
        assert PasswordResetToken.objects.filter(user=user).exists()

    def test_password_reset_request_nonexistent_email(self, api_client):
        data = {'email': 'nonexistent@example.com'}
        response = api_client.post('/api/auth/password-reset/', data)
        assert response.status_code == status.HTTP_200_OK

    def test_password_reset_confirm(self, api_client, user):
        expires_at = timezone.now() + timedelta(hours=1)
        reset_token = PasswordResetToken.objects.create(
            user=user,
            token='reset-token',
            expires_at=expires_at
        )
        
        data = {
            'token': 'reset-token',
            'password': 'NewStrongPass123!',
            'password_confirm': 'NewStrongPass123!'
        }
        response = api_client.post('/api/auth/password-reset-confirm/', data)
        
        assert response.status_code == status.HTTP_200_OK
        user.refresh_from_db()
        assert user.check_password('NewStrongPass123!')
        
        reset_token.refresh_from_db()
        assert reset_token.used


@pytest.mark.django_db
class TestCurrentUserView:
    def test_get_current_user(self, api_client, user):
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/users/me/')
        
        assert response.status_code == status.HTTP_200_OK
        assert response.data['email'] == user.email

    def test_update_current_user(self, api_client, user):
        api_client.force_authenticate(user=user)
        data = {
            'first_name': 'Updated',
            'last_name': 'Name',
            'phone': '+9876543210'
        }
        response = api_client.put('/api/users/me/', data)
        
        assert response.status_code == status.HTTP_200_OK
        user.refresh_from_db()
        assert user.first_name == 'Updated'
        assert user.last_name == 'Name'
        assert user.phone == '+9876543210'


@pytest.mark.django_db
class TestUserViewSet:
    def test_admin_can_list_users(self, api_client, admin, user):
        api_client.force_authenticate(user=admin)
        response = api_client.get('/api/users/')
        
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) >= 2

    def test_user_cannot_list_users(self, api_client, user):
        api_client.force_authenticate(user=user)
        response = api_client.get('/api/users/')
        
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_admin_can_delete_user(self, api_client, admin, user):
        api_client.force_authenticate(user=admin)
        response = api_client.delete(f'/api/users/{user.id}/')
        
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not User.objects.filter(id=user.id).exists()
