from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password

# 
class UserRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True, validate=[validate_password])

    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'password']

    def create(self, validated_data):
        # Create user securely and hash the password
        user = User.objects.create_user(**validated_data)
        return user