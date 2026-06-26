from rest_framework import generics
from .models import Doctor
from .serializers import DoctorSerializer


class DoctorListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/doctors/   — List all doctors.
    POST /api/doctors/   — Create a new doctor.
    """

    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer


class DoctorDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/doctors/{id}/  — Retrieve a specific doctor.
    PUT    /api/doctors/{id}/  — Update a specific doctor.
    DELETE /api/doctors/{id}/  — Delete a specific doctor.
    """

    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
