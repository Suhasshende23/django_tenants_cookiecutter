from django.urls import path
from .views import (
    PatientListCreateAPIView,
    PatientRetrieveUpdateDestroyAPIView,
    MedicationListCreateAPIView,
    MedicationRetrieveUpdateDestroyAPIView,
    AllergyListCreateAPIView,
    AllergyRetrieveUpdateDestroyAPIView
)

urlpatterns = [
    # Patient
    path('patients/', PatientListCreateAPIView.as_view(), name='patient-list-create'),
    path('patients/<int:pk>/', PatientRetrieveUpdateDestroyAPIView.as_view(), name='patient-detail'),

    # Medication
    path('medications/', MedicationListCreateAPIView.as_view(), name='medication-list-create'),
    path('medications/<int:pk>/', MedicationRetrieveUpdateDestroyAPIView.as_view(), name='medication-detail'),

    # Allergy
    path('allergies/', AllergyListCreateAPIView.as_view(), name='allergy-list-create'),
    path('allergies/<int:pk>/', AllergyRetrieveUpdateDestroyAPIView.as_view(), name='allergy-detail'),
]
