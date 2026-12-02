from django.contrib.auth.models import User

from django.contrib.auth.password_validation import (validate_password)

from rest_framework import serializers


class UserRegistrationSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True,validators=[validate_password])

    class Meta:

        model = User

        fields = [
            'id',
            'first_name',
            'username',
            'email',
            'password'
        ]

        read_only_fields = ['id']

    def create(self, validated_data):

        user = User.objects.create_user(**validated_data)

        return user