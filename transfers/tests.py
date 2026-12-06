from decimal import Decimal
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from src.wallets import check_wallet, convert_between, post_entry, send_money
from transfers.models import LedgerEntry, Wallet


class LedgerAndStatementTests(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(username="alice", password="password123")
        self.bob = User.objects.create_user(username="bob", password="password123")

    def test_topup_creates_one_entry_and_matches_balance(self):
        self.client.force_login(self.alice)
        self.client.post(
            reverse("dashboard"),
            {"currency": "USD", "amount": "100.00"},
        )

        wallet = Wallet.objects.get(user=self.alice, currency="USD")
        self.assertEqual(wallet.entries.count(), 1)
        self.assertEqual(wallet.balance, Decimal("100.00"))
        self.assertEqual(wallet.entries.first().amount, wallet.balance)

    def test_convert_creates_entries_on_both_wallets(self):
        usd_wallet = Wallet.objects.create(user=self.alice, currency="USD")
        post_entry(usd_wallet, Decimal("100.00"), "topup")

        convert_between(self.alice, Decimal("40.00"), "USD", "EUR")

        eur_wallet = Wallet.objects.get(user=self.alice, currency="EUR")
        self.assertTrue(usd_wallet.entries.filter(kind="convert_out").exists())
        self.assertTrue(eur_wallet.entries.filter(kind="convert_in").exists())

    def test_send_creates_entries_for_both_users(self):
        alice_usd = Wallet.objects.create(user=self.alice, currency="USD")
        post_entry(alice_usd, Decimal("100.00"), "topup")

        send_money(self.alice, "bob", "USD", Decimal("25.00"))

        bob_usd = Wallet.objects.get(user=self.bob, currency="USD")
        self.assertTrue(alice_usd.entries.filter(kind="send", amount=Decimal("-25.00")).exists())
        self.assertTrue(bob_usd.entries.filter(kind="receive", amount=Decimal("25.00")).exists())

    def test_failed_send_creates_no_entries(self):
        alice_usd = Wallet.objects.create(user=self.alice, currency="USD")
        post_entry(alice_usd, Decimal("10.00"), "topup")
        initial_count = LedgerEntry.objects.count()

        with self.assertRaises(ValueError):
            send_money(self.alice, "bob", "USD", Decimal("50.00"))

        self.assertEqual(LedgerEntry.objects.count(), initial_count)
        alice_usd.refresh_from_db()
        self.assertEqual(alice_usd.balance, Decimal("10.00"))

    def test_check_wallet_true_after_mixed_operations(self):
        alice_usd = Wallet.objects.create(user=self.alice, currency="USD")
        post_entry(alice_usd, Decimal("200.00"), "topup")
        convert_between(self.alice, Decimal("50.00"), "USD", "EUR")
        send_money(self.alice, "bob", "USD", Decimal("30.00"))

        for wallet in Wallet.objects.all():
            self.assertTrue(check_wallet(wallet))

    def test_other_user_statement_returns_404(self):
        alice_usd = Wallet.objects.create(user=self.alice, currency="USD")
        self.client.force_login(self.bob)

        response = self.client.get(reverse("statement", args=[alice_usd.pk]))
        self.assertEqual(response.status_code, 404)