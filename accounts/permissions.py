
from rest_framework.permissions import BasePermission


def get_user_role(user):
    if not user or not user.is_authenticated:
        return None

    # Django superusers always have admin access
    if user.is_superuser:
        return 'admin'

    # Safely handle users without a Profile
    profile = getattr(user, 'profile', None)

    if profile:
        return profile.role

    return None


class IsAdmin(BasePermission):
    message = "Only administrators can perform this action."

    def has_permission(self, request, view):
        return get_user_role(request.user) == 'admin'


class IsAuditor(BasePermission):
    message = "Only auditors can perform this action."

    def has_permission(self, request, view):
        return get_user_role(request.user) == 'auditor'


class IsTechnician(BasePermission):
    message = "Only technicians can perform this action."

    def has_permission(self, request, view):
        return get_user_role(request.user) == 'technician'


class IsAdminOrTechnician(BasePermission):
    message = "Only administrators and technicians can perform this action."

    def has_permission(self, request, view):
        return get_user_role(request.user) in [
            'admin',
            'technician'
        ]


class IsAdminOrAuditor(BasePermission):
    message = "Only administrators and auditors can access this information."

    def has_permission(self, request, view):
        return get_user_role(request.user) in [
            'admin',
            'auditor'
        ]
