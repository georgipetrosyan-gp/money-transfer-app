from django.contrib import admin
from .models import LedgerEntry, Transfer, Wallet

admin.site.register(Wallet)
admin.site.register(Transfer)
admin.site.register(LedgerEntry)
