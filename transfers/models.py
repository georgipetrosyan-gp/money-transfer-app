from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Transfer(models.Model):

    user = models.ForeignKey(User,on_delete=models.CASCADE , null=True)
    amount_sent = models.DecimalField(max_digits=12, decimal_places=2)
    fee = models.DecimalField(max_digits=12, decimal_places=2)
    amount_converted = models.DecimalField(max_digits=12, decimal_places=2)
    amount_received = models.DecimalField(max_digits=12, decimal_places=2)
    from_currency = models.CharField(max_length=3)
    to_currency = models.CharField(max_length=3)
    created_at = models.DateTimeField(auto_now_add=True)
    
    recipient = models.ForeignKey(User,null=True,blank=True, related_name="received_transfers",on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.amount_sent} {self.from_currency} -> {self.amount_received} {self.to_currency}"

class Wallet(models.Model):

    user = models.ForeignKey(User, on_delete = models.CASCADE)
    currency = models.CharField(max_length=3)
    balance = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    class Meta:
        unique_together = ("user", "currency")

    def __str__(self):
        return f"{self.user.username} {self.currency} {self.balance:.2f}"

class LedgerEntry(models.Model):
    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE,related_name="entries")
    amount = models.DecimalField(max_digits=12,decimal_places=2)
    kind = models.CharField(max_length=20)
    transfer = models.ForeignKey(Transfer,null=True, blank=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.wallet.user.username} {self.wallet.currency} {self.amount:+.2f} ({self.kind})"