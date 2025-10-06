from django.contrib import admin

# Register your models here.
from .models import *
admin.site.register(Patient)
admin.site.register(Medication)
admin.site.register(Allergy)