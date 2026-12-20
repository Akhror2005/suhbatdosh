from django.contrib import admin
from .models import Conversation, Message

class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ("role", "content", "model_name", "input_tokens", "output_tokens", "api_cost_usd", "created_at")
    can_delete = False

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "character", "updated_at")
    search_fields = ("user__username", "character__name", "title")
    inlines = (MessageInline,)
