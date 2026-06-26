from rest_framework import generics
from .models import Patient
from .serializers import PatientSerializer


class PatientListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/patients/   — List all patients created by the authenticated user.
    POST /api/patients/   — Create a new patient for the authenticated user.
    """

    serializer_class = PatientSerializer

    def get_queryset(self):
        return Patient.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PatientDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/patients/{id}/  — Retrieve a specific patient.
    PUT    /api/patients/{id}/  — Update a specific patient.
    DELETE /api/patients/{id}/  — Delete a specific patient.
    """

    serializer_class = PatientSerializer

    def get_queryset(self):
        return Patient.objects.filter(user=self.request.user)
