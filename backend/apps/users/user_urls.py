from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'users'

router = DefaultRouter()
router.register(r'', views.UserViewSet, basename='user')

urlpatterns = [
    path('me/', views.CurrentUserView.as_view(), name='current_user'),
    path('', include(router.urls)),
]
