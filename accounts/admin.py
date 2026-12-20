from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("AI Companion", {"fields": ("public_id", "telegram_id", "referred_by", "created_at")}),)
    readonly_fields = ("public_id", "created_at")
    list_display = ("username", "email", "telegram_id", "is_staff", "created_at")
