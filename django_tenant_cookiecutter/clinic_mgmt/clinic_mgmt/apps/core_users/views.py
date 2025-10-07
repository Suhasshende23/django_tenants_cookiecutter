from rest_framework import generics
from .models import User, UserOrganizationRole
from .serializers import UserSerializer, UserOrganizationRoleSerializer

class UserCreateAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserOrganizationRoleCreateAPIView(generics.CreateAPIView):
    queryset = UserOrganizationRole.objects.all()
    serializer_class = UserOrganizationRoleSerializer
