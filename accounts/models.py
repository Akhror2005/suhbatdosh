import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    telegram_id = models.BigIntegerField(null=True, blank=True, unique=True)
    referred_by = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="referrals")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.username or str(self.public_id)
