from django.conf import settings
from django.db import models

class Wallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="wallet")
    energy_balance = models.PositiveIntegerField(default=0)
    coin_balance = models.PositiveIntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): return f"Wallet({self.user_id})"

class WalletTransaction(models.Model):
    class Currency(models.TextChoices): ENERGY = "energy", "Energy"; COIN = "coin", "Coin"
    class Kind(models.TextChoices): CREDIT = "credit", "Credit"; DEBIT = "debit", "Debit"
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name="transactions")
    currency = models.CharField(max_length=10, choices=Currency.choices)
    kind = models.CharField(max_length=10, choices=Kind.choices)
    amount = models.PositiveIntegerField()
    balance_after = models.PositiveIntegerField()
    reason = models.CharField(max_length=40)
    description = models.CharField(max_length=255, blank=True)
    idempotency_key = models.CharField(max_length=120, null=True, blank=True, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta: ordering = ["-created_at"]
