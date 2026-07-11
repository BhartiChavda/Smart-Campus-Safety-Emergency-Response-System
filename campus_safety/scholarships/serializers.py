from rest_framework import serializers
from .models import Scholarship

class ScholarshipSerializer(serializers.ModelSerializer):
    class Meta:
        model = Scholarship
        fields = ('id', 'name', 'provider', 'amount', 'eligibility', 'deadline', 'description', 'is_active', 'created_at')
