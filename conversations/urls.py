from django.urls import path
from .api import ChatView
urlpatterns = [path("chat/", ChatView.as_view(), name="chat")]
