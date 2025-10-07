from django.urls import path
from .views import OrganizationCreateAPIView, DomainCreateAPIView

urlpatterns = [
    path('create/', OrganizationCreateAPIView.as_view(), name='create-org'),
    path('domains/create/', DomainCreateAPIView.as_view(), name='create-domain'),
]
