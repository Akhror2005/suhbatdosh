from django.contrib import admin
from .models import Task, TaskCompletion

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "kind", "reward_coins", "is_active", "is_one_time")
    list_editable = ("reward_coins", "is_active", "is_one_time")

@admin.register(TaskCompletion)
class TaskCompletionAdmin(admin.ModelAdmin):
    list_display = ("task", "user", "verified_at")
    readonly_fields = ("task", "user", "verified_at")
