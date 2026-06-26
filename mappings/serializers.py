from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.models import Patient
from doctors.models import Doctor


class MappingSerializer(serializers.ModelSerializer):
    """Serializer for creating and listing patient-doctor mappings."""

    patient_id = serializers.PrimaryKeyRelatedField(
        queryset=Patient.objects.all(),
        source='patient',
        write_only=True,
    )
    doctor_id = serializers.PrimaryKeyRelatedField(
        queryset=Doctor.objects.all(),
        source='doctor',
        write_only=True,
    )

    class Meta:
        model = PatientDoctorMapping
        fields = ['id', 'patient_id', 'doctor_id', 'patient', 'doctor', 'assigned_at']
        read_only_fields = ['id', 'assigned_at']

    # Nested read-only representation for GET responses
    patient = serializers.SerializerMethodField()
    doctor = serializers.SerializerMethodField()

    def get_patient(self, obj):
        return {
            'id': obj.patient.id,
            'first_name': obj.patient.first_name,
            'last_name': obj.patient.last_name,
        }

    def get_doctor(self, obj):
        return {
            'id': obj.doctor.id,
            'first_name': obj.doctor.first_name,
            'last_name': obj.doctor.last_name,
            'specialization': obj.doctor.specialization,
        }

    def validate(self, data):
        patient = data.get('patient')
        doctor = data.get('doctor')
        if PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exists():
            raise serializers.ValidationError(
                'This patient-doctor mapping already exists.'
            )
        return data
