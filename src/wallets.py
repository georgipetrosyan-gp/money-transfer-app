from django.db import transaction
from transfers.models import Transfer, Wallet
from main import transfer  # keep whichever import path you already have for transfer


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