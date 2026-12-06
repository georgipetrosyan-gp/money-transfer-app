from django.core.management.base import BaseCommand
from transfers.models import LedgerEntry, Wallet


class Command(BaseCommand):
    help = "Backfill opening ledger entries for wallets that have no entries yet."

    def handle(self, *args, **options):
        wallets = Wallet.objects.filter(entries__isnull=True)
        count = 0

        for wallet in wallets:
            LedgerEntry.objects.create(
                wallet=wallet,
                amount=wallet.balance,
                kind="opening",
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f"Backfilled {count} wallet(s)."))