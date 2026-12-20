from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .api import MeView, TelegramLoginView, WebLoginView, WebRegisterView

urlpatterns = [path("telegram/", TelegramLoginView.as_view(), name="telegram-login"),
               path("register/", WebRegisterView.as_view(), name="register"),
               path("login/", WebLoginView.as_view(), name="login"),
               path("refresh/", TokenRefreshView.as_view(), name="token-refresh"),
               path("me/", MeView.as_view(), name="profile")]
