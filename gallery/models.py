from django.conf import settings
from django.db import models

class Photo(models.Model):
    character = models.ForeignKey("characters.Character", on_delete=models.PROTECT, related_name="photos")
    title = models.CharField(max_length=140)
    preview_url = models.URLField()
    protected_storage_key = models.CharField(max_length=500)
    coin_price = models.PositiveIntegerField(default=5)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

class GalleryUnlock(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="gallery_unlocks")
    photo = models.ForeignKey(Photo, on_delete=models.PROTECT, related_name="unlocks")
    source = models.CharField(max_length=20, default="purchase")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=("user", "photo"), name="unique_photo_unlock_per_user")]
