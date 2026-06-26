from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    """Serializer for Patient CRUD operations."""

    class Meta:
        model = Patient
        fields = [
            'id', 'first_name', 'last_name', 'age',
            'gender', 'phone', 'address',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_age(self, value):
        if value <= 0:
            raise serializers.ValidationError('Age must be a positive number.')
        return value
