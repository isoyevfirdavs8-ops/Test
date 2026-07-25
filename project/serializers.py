from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Project
        fields = [
            "id", "title", "description",
            "owner", "is_active", "created_at"
        ]
        read_only_fields = ["id", "owner", "created_at"]

    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                "Title kamida 3 ta belgidan iborat bo‘lishi kerak."
            )
        return value