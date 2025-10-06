from django_tenants.models import TenantMixin, DomainMixin
from django.db import models

class Organization(TenantMixin):
    name = models.CharField(max_length=100)
    created_on = models.DateField(auto_now_add=True)

    # required fields by django-tenants
    auto_create_schema = True

    def __str__(self):
        return self.name


class Domain(DomainMixin):
    pass
