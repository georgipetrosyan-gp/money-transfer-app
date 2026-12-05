from decimal import Decimal
from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Transfer, Wallet


class WalletAndTransferTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("anna", password="pass12345")
        self.client.login(username="anna", password="pass12345")

    # Test 1: Top up adds money
    def test_top_up_adds_money(self):
        self.client.post(reverse("dashboard"), {"currency": "USD", "amount": "100"})

        wallet = Wallet.objects.get(user=self.user, currency="USD")
        self.assertEqual(wallet.balance, Decimal("100.00"))

    # Test 2: Top up rejects a bad amount (no wallet created)
    def test_top_up_rejects_bad_amount(self):
        res_zero = self.client.post(
            reverse("dashboard"), {"currency": "USD", "amount": "0"}, follow=True
        )
        res_neg = self.client.post(
            reverse("dashboard"), {"currency": "USD", "amount": "-5"}, follow=True
        )

        self.assertEqual(Wallet.objects.count(), 0)
        self.assertContains(res_zero, "Amount must be greater than 0.")
        self.assertContains(res_neg, "Amount must be greater than 0.")

    # Test 4: Convert with too little money (proves atomic / no money lost)
    def test_convert_with_too_little_money(self):
        Wallet.objects.create(user=self.user, currency="USD", balance=Decimal("50"))

        with patch("src.wallets.transfer") as mock_transfer:
            mock_transfer.return_value = {
                "Amount": 100.0,
                "Fee": 1.1,
                "Converted_Amount": 98.9,
                "You_get": 90.16,
            }
            self.client.post(
                reverse("home"),
                {"amount": "100", "from_currency": "USD", "to_currency": "EUR"},
            )

        usd_wallet = Wallet.objects.get(user=self.user, currency="USD")
        self.assertEqual(usd_wallet.balance, Decimal("50.00"))
        self.assertFalse(Wallet.objects.filter(user=self.user, currency="EUR").exists())
        self.assertEqual(Transfer.objects.count(), 0)

    # Test 3: Convert with enough money
    def test_convert_with_enough_money(self):
        Wallet.objects.create(user=self.user, currency="USD", balance=Decimal("200"))

        with patch("src.wallets.transfer") as mock_transfer:
            mock_transfer.return_value = {
                "Amount": 100.0,
                "Fee": 1.1,
                "Converted_Amount": 98.9,
                "You_get": 90.16,
            }
            self.client.post(
                reverse("home"),
                {"amount": "100", "from_currency": "USD", "to_currency": "EUR"},
            )

        usd_wallet = Wallet.objects.get(user=self.user, currency="USD")
        eur_wallet = Wallet.objects.get(user=self.user, currency="EUR")
        self.assertEqual(usd_wallet.balance, Decimal("100.00"))
        self.assertEqual(eur_wallet.balance, Decimal("90.16"))
        self.assertEqual(Transfer.objects.count(), 1)

    # Test 5: Login required
    def test_login_required(self):
        self.client.logout()
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.url)

    # Test 6: Users can't see each other's wallets
    def test_users_cannot_see_each_others_wallets(self):
        other_user = User.objects.create_user("bob", password="pass12345")
        Wallet.objects.create(user=other_user, currency="JPY", balance=Decimal("777.00"))

        response = self.client.get(reverse("dashboard"))

        self.assertNotContains(response, "777")