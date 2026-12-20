from django.urls import path
from .api import CharacterListView
urlpatterns = [path("characters/", CharacterListView.as_view(), name="characters")]
