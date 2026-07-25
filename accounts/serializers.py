from django.contrib.auth import get_user_model
# from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from accounts.models import CustomUser

# from projects.serializers import ProjectSerializer

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    # project = ProjectSerializer(read_only=True)
    class Meta:
        model = User
        fields = ( 'username', 'email', 'first_name', 'last_name','password')


    def create(self, validated_data):
        return CustomUser.objects.create_user(**validated_data)