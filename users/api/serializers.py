# serializers.py
from rest_framework import serializers
from users.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password', 'is_active', 'is_staff']
        extra_kwargs = {
            'password': {'write_only': True},
            'is_active': {'read_only': True},  # Prevenir cambios desde API
            'is_staff': {'read_only': True},   # Prevenir cambios desde API
        }

    def create(self, validated_data):
        """Usar create_user para hashear contraseña"""
        user = User.objects.create_user(**validated_data)
        return user

    def update(self, instance, validated_data):
        """Actualizar con set_password si hay nueva contraseña"""
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance