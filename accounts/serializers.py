from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from .models import User

class TelegramLoginSerializer(serializers.Serializer):
    init_data = serializers.CharField(trim_whitespace=False)

class ProfileSerializer(serializers.ModelSerializer):
    energy_balance = serializers.IntegerField(source="wallet.energy_balance", read_only=True)
    coin_balance = serializers.IntegerField(source="wallet.coin_balance", read_only=True)
    class Meta:
        model = User
        fields = ("id", "username", "first_name", "telegram_id", "energy_balance", "coin_balance")

class WebLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    def validate(self, attrs):
        user = authenticate(username=attrs["username"], password=attrs["password"])
        if not user or not user.is_active: raise serializers.ValidationError("Login yoki parol noto‘g‘ri.")
        attrs["user"] = user
        return attrs

class WebRegisterSerializer(serializers.Serializer):
    username = serializers.RegexField(r"^[a-zA-Z0-9_]{3,30}$")
    password = serializers.CharField(min_length=8, max_length=128, write_only=True, trim_whitespace=False)
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    def validate_password(self, value):
        validate_password(value)
        return value
