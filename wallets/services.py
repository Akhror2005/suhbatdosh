from django.db import transaction
from django.db.models import F
from django.core.exceptions import ValidationError

from .models import Wallet, WalletTransaction

@transaction.atomic
def change_balance(*, user, currency, amount, reason, description="", idempotency_key=None):
    """Apply a positive credit or negative debit and record the resulting balance."""
    if currency not in WalletTransaction.Currency.values or amount == 0:
        raise ValidationError("Currency noma’lum yoki summa nol.")
    wallet, _ = Wallet.objects.get_or_create(user=user)
    wallet = Wallet.objects.select_for_update().get(pk=wallet.pk)
    field = "energy_balance" if currency == WalletTransaction.Currency.ENERGY else "coin_balance"
    current = getattr(wallet, field)
    updated = current + amount
    if updated < 0:
        raise ValidationError("Balans yetarli emas.")
    setattr(wallet, field, updated)
    wallet.save(update_fields=[field, "updated_at"])
    return WalletTransaction.objects.create(wallet=wallet, currency=currency,
        kind=WalletTransaction.Kind.CREDIT if amount > 0 else WalletTransaction.Kind.DEBIT,
        amount=abs(amount), balance_after=updated, reason=reason, description=description,
        idempotency_key=idempotency_key)
