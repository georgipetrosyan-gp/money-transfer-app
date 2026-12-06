from rest_framework import serializers
from .models import Transfer, Wallet, LedgerEntry


class WalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wallet
        fields = ["id", "currency", "balance"]


class TransferSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    recipient = serializers.StringRelatedField()

    class Meta:
        model = Transfer
        fields = [
            "id",
            "user",
            "recipient",
            "from_currency",
            "to_currency",
            "amount_sent",
            "fee",
            "amount_converted",
            "amount_received",
            "created_at",
        ]

class SendSerializer(serializers.Serializer):
    recipient = serializers.CharField()
    currency = serializers.CharField(max_length = 12)
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)