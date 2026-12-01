
from rest_framework import serializers
from django.contrib.auth.models import User
from django.db import transaction

from .models import Profile


class CurrentUserSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']

    def get_role(self, obj):
        if obj.is_superuser:
            return 'admin'

        profile = getattr(obj, 'profile', None)

        if profile:
            return profile.role

        return None


class UserManagementSerializer(serializers.ModelSerializer):
    role = serializers.ChoiceField(
        choices=Profile.ROLE_CHOICES,
        write_only=True,
        required=False
    )

    display_role = serializers.SerializerMethodField()
    password = serializers.CharField(
        write_only=True,
        required=False,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'password',
            'role',
            'display_role',
            'is_active',
        ]
        read_only_fields = ['id', 'display_role']

    def get_display_role(self, obj):
        if obj.is_superuser:
            return 'admin'

        profile = getattr(obj, 'profile', None)
        return profile.role if profile else None

    @transaction.atomic
    def create(self, validated_data):
        password = validated_data.pop('password')
        role = validated_data.pop('role', 'technician')

        user = User(**validated_data)
        user.set_password(password)
        user.save()

        Profile.objects.create(user=user, role=role)

        return user

    @transaction.atomic
    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        role = validated_data.pop('role', None)

        for field, value in validated_data.items():
            setattr(instance, field, value)

        if password:
            instance.set_password(password)

        instance.save()

        if role:
            Profile.objects.update_or_create(
                user=instance,
                defaults={'role': role}
            )

        return instance
