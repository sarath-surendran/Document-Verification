from rest_framework import permissions
from .models import UserRole


class IsOwnerOrAdmin(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user.role == UserRole.ADMIN:
            return True
        return obj == request.user


class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == UserRole.ADMIN


class IsReviewerOrAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role in [UserRole.REVIEWER, UserRole.ADMIN]


class IsEmailVerified(permissions.BasePermission):
    message = 'Email address must be verified to perform this action.'
    
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.email_verified
