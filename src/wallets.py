from decimal import Decimal
from django.contrib.auth.models import User
from django.db import transaction

from . import transfer
from transfers.models import Transfer, Wallet


def convert_between(user, amount, fromC, toC):
    fromC = fromC.strip().upper()
    toC = toC.strip().upper()

    source_wallet = Wallet.objects.filter(user=user, currency=fromC).first()
    if source_wallet is None or float(source_wallet.balance) < amount:
        raise ValueError("Insufficient funds")

    result = transfer(amount, fromC, toC)

    with transaction.atomic():
        source_wallet.balance = float(source_wallet.balance) - amount
        source_wallet.save()

        target_wallet, _ = Wallet.objects.get_or_create(
            user=user,
            currency=toC,
        )
        target_wallet.balance = float(target_wallet.balance) + result["You_get"]
        target_wallet.save()

        Transfer.objects.create(
            amount_sent=result["Amount"],
            fee=result["Fee"],
            amount_converted=result["Converted_Amount"],
            amount_received=result["You_get"],
            from_currency=fromC,
            to_currency=toC,
            user=user,
        )

    return result


def send_money(sender, recipient_username, currency, amount):
    currency = currency.strip().upper()
    recipient_username = recipient_username.strip()
    amount = Decimal(str(amount))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero")

    try:
        recipient = User.objects.get(username=recipient_username)
    except User.DoesNotExist:
        raise ValueError("Recipient not found")

    if recipient == sender:
        raise ValueError("You can't send money to yourself")

    with transaction.atomic():
        source_wallet = Wallet.objects.filter(user=sender, currency=currency).first()
        if source_wallet is None or source_wallet.balance < amount:
            raise ValueError("Insufficient funds")

        source_wallet.balance -= amount
        source_wallet.save()

        target_wallet, _ = Wallet.objects.get_or_create(
            user=recipient,
            currency=currency,
        )
        target_wallet.balance += amount
        target_wallet.save()

        return Transfer.objects.create(
            user=sender,
            recipient=recipient,
            from_currency=currency,
            to_currency=currency,
            amount_sent=amount,
            fee=Decimal("0.00"),
            amount_converted=amount,
            amount_received=amount,
        )