from rest_framework import generics, permissions, serializers
from .models import Character

class CharacterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Character
        fields = ("id", "name", "slug", "tagline", "description", "avatar_url")

class CharacterListView(generics.ListAPIView):
    serializer_class = CharacterSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self): return Character.objects.filter(is_active=True)
