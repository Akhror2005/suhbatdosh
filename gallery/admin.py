from django.contrib import admin
from .models import GalleryUnlock, Photo

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ("title", "character", "coin_price", "is_active")
    list_editable = ("coin_price", "is_active")

@admin.register(GalleryUnlock)
class GalleryUnlockAdmin(admin.ModelAdmin):
    list_display = ("user", "photo", "source", "created_at")
    readonly_fields = ("user", "photo", "source", "created_at")
