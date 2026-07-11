from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import EmergencyAlert, UserLocation
from common.validators import validate_latitude, validate_longitude

User = get_user_model()

class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'full_name', 'phone_number', 'role')


class EmergencyAlertSerializer(serializers.ModelSerializer):
    student = UserShortSerializer(read_only=True)
    assigned_staff = UserShortSerializer(read_only=True)
    latitude = serializers.DecimalField(max_digits=9, decimal_places=6, validators=[validate_latitude])
    longitude = serializers.DecimalField(max_digits=9, decimal_places=6, validators=[validate_longitude])

    class Meta:
        model = EmergencyAlert
        fields = (
            'id', 'student', 'emergency_type', 'description', 
            'latitude', 'longitude', 'address', 'status', 'priority',
            'assigned_staff', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'student', 'status', 'assigned_staff', 'created_at', 'updated_at')

    def to_internal_value(self, data):
        # Create a mutable copy of data if it is a QueryDict or dict
        data = data.copy() if hasattr(data, 'copy') else data
        
        # Auto-round latitude if provided
        if 'latitude' in data and data['latitude'] is not None:
            try:
                lat = float(data['latitude'])
                data['latitude'] = round(lat, 6)
            except (ValueError, TypeError):
                pass
                
        # Auto-round longitude if provided
        if 'longitude' in data and data['longitude'] is not None:
            try:
                lon = float(data['longitude'])
                data['longitude'] = round(lon, 6)
            except (ValueError, TypeError):
                pass
                
        return super().to_internal_value(data)

    def create(self, validated_data):
        # Automatically assign student as the current request user
        request = self.context.get('request')
        if request and request.user:
            validated_data['student'] = request.user
        return super().create(validated_data)


class UserLocationSerializer(serializers.ModelSerializer):
    user = UserShortSerializer(read_only=True)
    latitude = serializers.DecimalField(max_digits=9, decimal_places=6, validators=[validate_latitude])
    longitude = serializers.DecimalField(max_digits=9, decimal_places=6, validators=[validate_longitude])

    class Meta:
        model = UserLocation
        fields = ('id', 'user', 'latitude', 'longitude', 'accuracy', 'timestamp')
        read_only_fields = ('id', 'user', 'timestamp')

    def to_internal_value(self, data):
        # Create a mutable copy of data if it is a QueryDict or dict
        data = data.copy() if hasattr(data, 'copy') else data
        
        # Auto-round latitude if provided
        if 'latitude' in data and data['latitude'] is not None:
            try:
                lat = float(data['latitude'])
                data['latitude'] = round(lat, 6)
            except (ValueError, TypeError):
                pass
                
        # Auto-round longitude if provided
        if 'longitude' in data and data['longitude'] is not None:
            try:
                lon = float(data['longitude'])
                data['longitude'] = round(lon, 6)
            except (ValueError, TypeError):
                pass
                
        return super().to_internal_value(data)

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user:
            validated_data['user'] = request.user
        return super().create(validated_data)
