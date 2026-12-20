from django.contrib import admin
from .models import Referral

@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = ("inviter", "invitee", "rewarded_at", "created_at")
    readonly_fields = ("inviter", "invitee", "rewarded_at", "created_at")
