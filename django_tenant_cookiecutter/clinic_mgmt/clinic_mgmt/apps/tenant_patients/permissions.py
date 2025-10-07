# patients/permissions.py
from rest_framework import permissions
from django.db import connection
from core_users.models import UserOrganizationRole

class IsTenantUser(permissions.BasePermission):
    """
    Allows access only to users who belong to the current tenant.
    """
    def has_permission(self, request, view):
        schema_name = connection.schema_name  # current tenant schema
        user_roles = UserOrganizationRole.objects.filter(
            user=request.user, 
            organization__schema_name=schema_name
        )
        return user_roles.exists()
