from django.conf import settings
from django.db import models

class Task(models.Model):
    class Kind(models.TextChoices): CHANNEL = "channel", "Telegram channel"; CUSTOM = "custom", "Custom"
    title = models.CharField(max_length=140)
    description = models.TextField(blank=True)
    kind = models.CharField(max_length=20, choices=Kind.choices, default=Kind.CUSTOM)
    target_url = models.URLField(blank=True)
    reward_coins = models.PositiveIntegerField(default=5)
    is_active = models.BooleanField(default=True)
    is_one_time = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title

class TaskCompletion(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="completions")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="task_completions")
    verified_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=("task", "user"), name="unique_task_completion_per_user")]
