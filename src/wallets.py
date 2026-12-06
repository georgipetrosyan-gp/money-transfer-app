from decimal import Decimal
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import Sum

from src.transfer import transfer
from transfers.models import LedgerEntry, Transfer, Wallet


def post_entry(wallet, amount, kind, transfer=None):
    amount = Decimal(str(amount))

    with transaction.atomic():
        entry = LedgerEntry.objects.create(
            wallet=wallet,
            amount=amount,
            kind=kind,
            transfer=transfer,
        )
        wallet.balance += amount
        wallet.save()

    return entry


def convert_between(user, amount, fromC, toC):
    fromC = fromC.strip().upper()
    toC = toC.strip().upper()
    amount = Decimal(str(amount))

    source_wallet = Wallet.objects.filter(user=user, currency=fromC).first()
    if source_wallet is None or source_wallet.balance < amount:
        raise ValueError("Insufficient funds")

    result = transfer(float(amount), fromC, toC)
    received = Decimal(str(result["You_get"]))

    with transaction.atomic():
        target_wallet, _ = Wallet.objects.get_or_create(
            user=user,
            currency=toC,
        )

        t = Transfer.objects.create(
            amount_sent=Decimal(str(result["Amount"])),
            fee=Decimal(str(result["Fee"])),
            amount_converted=Decimal(str(result["Converted_Amount"])),
            amount_received=received,
            from_currency=fromC,
            to_currency=toC,
            user=user,
        )

        post_entry(source_wallet, -amount, "convert_out", t)
        post_entry(target_wallet, received, "convert_in", t)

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
        sender_wallet = Wallet.objects.filter(user=sender, currency=currency).first()
        if sender_wallet is None or sender_wallet.balance < amount:
            raise ValueError("Insufficient funds")

        recipient_wallet, _ = Wallet.objects.get_or_create(
            user=recipient,
            currency=currency,
        )

        t = Transfer.objects.create(
            user=sender,
            recipient=recipient,
            from_currency=currency,
            to_currency=currency,
            amount_sent=amount,
            fee=Decimal("0.00"),
            amount_converted=amount,
            amount_received=amount,
        )

        post_entry(sender_wallet, -amount, "send", t)
        post_entry(recipient_wallet, amount, "receive", t)

        return t


def check_wallet(wallet):
    total = wallet.entries.aggregate(total=Sum("amount"))["total"] or Decimal("0")
    return total == wallet.balance