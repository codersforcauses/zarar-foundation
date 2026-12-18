from rest_framework import serializers

from .models import VolunteerApplication


class VolunteerApplicationSerializer(serializers.ModelSerializer):
    """Validates a public volunteer application. Only id is ever returned."""

    class Meta:
        model = VolunteerApplication
        fields = [
            "id",
            "full_name",
            "email",
            "phone",
            "skills",
            "availability",
            "interests",
            "privacy_consent",
        ]
        read_only_fields = ["id"]

    def validate_privacy_consent(self, value):
        if value is not True:
            raise serializers.ValidationError(
                "You must agree to the privacy policy to apply."
            )
        return value