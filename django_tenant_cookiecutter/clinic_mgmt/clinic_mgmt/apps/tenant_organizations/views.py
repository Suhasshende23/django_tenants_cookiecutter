from rest_framework import generics
from .models import Organization, Domain
from .serializers import OrganizationSerializer, DomainSerializer

class OrganizationCreateAPIView(generics.CreateAPIView):
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer

class DomainCreateAPIView(generics.CreateAPIView):
    queryset = Domain.objects.all()
    serializer_class = DomainSerializer
