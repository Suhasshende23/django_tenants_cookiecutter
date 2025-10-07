from django.urls import path
from .views import UserCreateAPIView, UserOrganizationRoleCreateAPIView

urlpatterns = [
    path('create/', UserCreateAPIView.as_view(), name='create-user'),
    path('user-roles/create/', UserOrganizationRoleCreateAPIView.as_view(), name='assign-role'),
]
