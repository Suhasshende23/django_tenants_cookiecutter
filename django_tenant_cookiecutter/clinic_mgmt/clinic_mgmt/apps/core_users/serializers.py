from rest_framework import serializers
from .models import User, UserOrganizationRole
from tenant_organizations.serializers import OrganizationSerializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class UserOrganizationRoleSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    organization = OrganizationSerializer()

    class Meta:
        model = UserOrganizationRole
        fields = ['user', 'organization', 'role']
