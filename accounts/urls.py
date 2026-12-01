from django.urls import path
from .views import (
    CSRFTokenView,
    LoginView,
    CurrentUserView,
    LogoutView,
    UserManagementListCreateView,
    UserManagementDetailView,
)

urlpatterns = [
    path('csrf/', CSRFTokenView.as_view(), name='csrf'),
    path('login/', LoginView.as_view(), name='login'),
    path('me/', CurrentUserView.as_view(), name='current-user'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Admin User Management
    path('users/', UserManagementListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserManagementDetailView.as_view(), name='user-detail'),
]