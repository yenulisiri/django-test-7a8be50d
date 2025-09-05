from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'error', 'timestamp']

    def validate(self, data):
        operation = data.get('operation')
        if operation not in ['add', 'subtract', 'multiply', 'divide']:
            raise serializers.ValidationError("Invalid operation.")
        return data