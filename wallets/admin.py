from django.contrib import admin
from .models import Wallet, WalletTransaction

class TransactionInline(admin.TabularInline):
    model = WalletTransaction
    extra = 0
    readonly_fields = ("currency", "kind", "amount", "balance_after", "reason", "created_at")
    can_delete = False

@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ("user", "energy_balance", "coin_balance", "updated_at")
    search_fields = ("user__username",)
    inlines = (TransactionInline,)

@admin.register(WalletTransaction)
class WalletTransactionAdmin(admin.ModelAdmin):
    list_display = ("wallet", "currency", "kind", "amount", "balance_after", "reason", "created_at")
    list_filter = ("currency", "kind", "reason")
    search_fields = ("wallet__user__username", "idempotency_key")
    readonly_fields = tuple(field.name for field in WalletTransaction._meta.fields)
