import pytest
from django.test import RequestFactory
from apps.users.models import User, UserRole
from apps.users.permissions import IsOwnerOrAdmin, IsAdmin, IsReviewerOrAdmin, IsEmailVerified


@pytest.fixture
def factory():
    return RequestFactory()


@pytest.fixture
def user():
    return User.objects.create_user(
        email='user@example.com',
        password='pass123',
        role=UserRole.USER,
        email_verified=True,
        is_active=True
    )


@pytest.fixture
def reviewer():
    return User.objects.create_user(
        email='reviewer@example.com',
        password='pass123',
        role=UserRole.REVIEWER,
        email_verified=True,
        is_active=True
    )


@pytest.fixture
def admin():
    return User.objects.create_user(
        email='admin@example.com',
        password='pass123',
        role=UserRole.ADMIN,
        email_verified=True,
        is_active=True
    )


@pytest.mark.django_db
class TestIsOwnerOrAdmin:
    def test_owner_can_access_own_object(self, factory, user):
        request = factory.get('/')
        request.user = user
        
        permission = IsOwnerOrAdmin()
        assert permission.has_object_permission(request, None, user)

    def test_user_cannot_access_other_user_object(self, factory, user):
        request = factory.get('/')
        request.user = user
        
        other_user = User.objects.create_user(
            email='other@example.com',
            password='pass123'
        )
        
        permission = IsOwnerOrAdmin()
        assert not permission.has_object_permission(request, None, other_user)

    def test_admin_can_access_any_object(self, factory, admin, user):
        request = factory.get('/')
        request.user = admin
        
        permission = IsOwnerOrAdmin()
        assert permission.has_object_permission(request, None, user)


@pytest.mark.django_db
class TestIsAdmin:
    def test_admin_has_permission(self, factory, admin):
        request = factory.get('/')
        request.user = admin
        
        permission = IsAdmin()
        assert permission.has_permission(request, None)

    def test_user_no_permission(self, factory, user):
        request = factory.get('/')
        request.user = user
        
        permission = IsAdmin()
        assert not permission.has_permission(request, None)

    def test_reviewer_no_permission(self, factory, reviewer):
        request = factory.get('/')
        request.user = reviewer
        
        permission = IsAdmin()
        assert not permission.has_permission(request, None)


@pytest.mark.django_db
class TestIsReviewerOrAdmin:
    def test_reviewer_has_permission(self, factory, reviewer):
        request = factory.get('/')
        request.user = reviewer
        
        permission = IsReviewerOrAdmin()
        assert permission.has_permission(request, None)

    def test_admin_has_permission(self, factory, admin):
        request = factory.get('/')
        request.user = admin
        
        permission = IsReviewerOrAdmin()
        assert permission.has_permission(request, None)

    def test_user_no_permission(self, factory, user):
        request = factory.get('/')
        request.user = user
        
        permission = IsReviewerOrAdmin()
        assert not permission.has_permission(request, None)


@pytest.mark.django_db
class TestIsEmailVerified:
    def test_verified_user_has_permission(self, factory, user):
        request = factory.get('/')
        request.user = user
        
        permission = IsEmailVerified()
        assert permission.has_permission(request, None)

    def test_unverified_user_no_permission(self, factory):
        unverified_user = User.objects.create_user(
            email='unverified@example.com',
            password='pass123',
            email_verified=False
        )
        request = factory.get('/')
        request.user = unverified_user
        
        permission = IsEmailVerified()
        assert not permission.has_permission(request, None)
