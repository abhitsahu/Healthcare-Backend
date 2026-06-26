from rest_framework import generics
from .models import PatientDoctorMapping
from .serializers import MappingSerializer


class MappingListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/mappings/   — List all patient-doctor mappings.
    POST /api/mappings/   — Assign a doctor to a patient.
    """

    queryset = PatientDoctorMapping.objects.all()
    serializer_class = MappingSerializer


class MappingByPatientView(generics.ListAPIView):
    """
    GET /api/mappings/{patient_id}/  — Get all doctors assigned to a specific patient.
    """

    serializer_class = MappingSerializer

    def get_queryset(self):
        patient_id = self.kwargs['patient_id']
        return PatientDoctorMapping.objects.filter(patient_id=patient_id)


class MappingDeleteView(generics.DestroyAPIView):
    """
    DELETE /api/mappings/{id}/  — Remove a doctor from a patient.
    """

    queryset = PatientDoctorMapping.objects.all()
    serializer_class = MappingSerializer
