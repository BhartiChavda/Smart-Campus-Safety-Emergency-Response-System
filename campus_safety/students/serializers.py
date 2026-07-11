from rest_framework import serializers
from .models import EmergencyContact

class EmergencyContactSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=False, allow_blank=True, default='')

    class Meta:
        model = EmergencyContact
        fields = ('id', 'name', 'relation', 'phone_number', 'email')

    def validate(self, attrs):
        request = self.context.get('request')
        if request and request.user:
            # During creation, verify the student has not exceeded the 5 contact limit
            if not self.instance:
                existing_count = EmergencyContact.objects.filter(student=request.user).count()
                if existing_count >= 5:
                    raise serializers.ValidationError("You can only register a maximum of 5 emergency contacts.")
            
            # Check unique together constraint for student and phone_number
            phone_number = attrs.get('phone_number')
            if phone_number:
                qs = EmergencyContact.objects.filter(student=request.user, phone_number=phone_number)
                if self.instance:
                    qs = qs.exclude(pk=self.instance.pk)
                if qs.exists():
                    raise serializers.ValidationError({"phone_number": "You have already registered this phone number as an emergency contact."})
        return attrs

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user:
            validated_data['student'] = request.user
        return super().create(validated_data)
