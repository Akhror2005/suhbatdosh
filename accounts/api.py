from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.text import slugify
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from wallets.models import Wallet
from .serializers import ProfileSerializer, TelegramLoginSerializer, WebLoginSerializer, WebRegisterSerializer
from .telegram_auth import validate_telegram_init_data

User = get_user_model()

class TelegramLoginView(APIView):
    permission_classes = [permissions.AllowAny]
    @transaction.atomic
    def post(self, request):
        serializer = TelegramLoginSerializer(data=request.data); serializer.is_valid(raise_exception=True)
        tg = validate_telegram_init_data(serializer.validated_data["init_data"])
        user, created = User.objects.get_or_create(telegram_id=tg["id"], defaults={
            "username": f"tg_{tg['id']}", "first_name": tg.get("first_name", "")[:150],
        })
        changed = []
        first_name = tg.get("first_name", "")[:150]
        if first_name and user.first_name != first_name: user.first_name = first_name; changed.append("first_name")
        username = tg.get("username")
        if username and not User.objects.exclude(pk=user.pk).filter(username=username).exists() and user.username != username:
            user.username = username; changed.append("username")
        if changed: user.save(update_fields=changed)
        Wallet.objects.get_or_create(user=user)
        refresh = RefreshToken.for_user(user)
        return Response({"access": str(refresh.access_token), "refresh": str(refresh),
                         "profile": ProfileSerializer(user).data, "created": created})

class MeView(APIView):
    def get(self, request): return Response(ProfileSerializer(request.user).data)

class WebRegisterView(APIView):
    permission_classes = [permissions.AllowAny]
    @transaction.atomic
    def post(self, request):
        serializer = WebRegisterSerializer(data=request.data); serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        if User.objects.filter(username__iexact=data["username"]).exists():
            return Response({"username": ["Bu username band."]}, status=status.HTTP_400_BAD_REQUEST)
        user = User.objects.create_user(username=data["username"], password=data["password"], first_name=data.get("first_name", ""))
        Wallet.objects.get_or_create(user=user)
        refresh = RefreshToken.for_user(user)
        return Response({"access": str(refresh.access_token), "refresh": str(refresh), "profile": ProfileSerializer(user).data}, status=status.HTTP_201_CREATED)

class WebLoginView(APIView):
    permission_classes = [permissions.AllowAny]
    def post(self, request):
        serializer = WebLoginSerializer(data=request.data); serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        refresh = RefreshToken.for_user(user)
        return Response({"access": str(refresh.access_token), "refresh": str(refresh), "profile": ProfileSerializer(user).data})
