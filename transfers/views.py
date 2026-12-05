from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from decimal import Decimal, InvalidOperation
from src.wallets import convert_between,send_money
from .models import Transfer, Wallet
from django.db.models import Q


@login_required
def home(request):
    error = None
    result = None

    if request.method == "POST":
        amount = float(request.POST["amount"])
        from_currency = request.POST["from_currency"].strip().upper()
        to_currency = request.POST["to_currency"].strip().upper()
        try:
            result = convert_between(request.user, amount, from_currency, to_currency)
        except (ValueError, ConnectionError) as e:
            error = str(e)

    return render(request, "transfers/home.html", {"result": result, "error": error})


@login_required
def history(request):
    transfers = Transfer.objects.filter(Q(user=request.user) | Q(recipient=request.user)).order_by("-created_at")
    return render(request, "transfers/history.html", {"transfers": transfers})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "registration/signup.html", {"form": form})


@login_required
def dashboard(request):
    if request.method == "POST":
        currency = request.POST.get("currency", "").strip().upper()
        amount = float(request.POST.get("amount") or "0")

        if amount > 0:
            wallet, _ = Wallet.objects.get_or_create(
                user=request.user,
                currency=currency,
            )
            wallet.balance = float(wallet.balance) + amount
            wallet.save()
            messages.success(request, f"Added {amount:.2f} {currency} to your wallet.")
        else:
            messages.error(request, "Amount must be greater than 0.")

        return redirect("dashboard")

    wallets = Wallet.objects.filter(user=request.user)
    return render(request, "transfers/dashboard.html", {"wallets": wallets})


@login_required
def send(request):
    if request.method == "POST":
        recipient = request.POST.get("recipient", "").strip()
        currency = request.POST.get("currency", "").strip().upper()
        raw_amount = request.POST.get("amount", "").strip()

        try:
            amount = Decimal(raw_amount)
            send_money(request.user, recipient, currency, amount)
            messages.success(request, f"Sent {amount} {currency} to {recipient}")
        except InvalidOperation:
            messages.error(request, "Please enter a valid amount.")
        except ValueError as e:
            messages.error(request, str(e))

        return redirect("dashboard")

    return render(request, "transfers/send.html")