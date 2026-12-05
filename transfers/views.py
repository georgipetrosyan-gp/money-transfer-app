from django.shortcuts import render
from src.transfer import transfer
from .models import Transfer
from .models import Wallet
from django.contrib.auth.forms import UserCreationForm 
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages 
from src.wallets import convert_between
# Create your views here.

@login_required
def home(request):
    error = None
    result = None

    if request.method == "POST":
        amount = float(request.POST["amount"])
        from_currency = request.POST["from_currency"].strip().upper()
        to_currency = request.POST["to_currency"].strip().upper()
        try:
            result = convert_between(request.user, amount, from_currency,to_currency)

            messages.success(
                request,
                f"Converted {result['Amount']:.2f} {from_currency} to {result['You_get']:.2f} {to_currency} (Fee: {result['Fee']:.2f})",
            )
        except (ValueError, ConnectionError) as e:
            messages.error(request, str(e))

        return redirect("home")

    return render(request, "transfers/home.html")

@login_required
def history(request):
    transfers = Transfer.objects.filter(user=request.user).order_by("-created_at")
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
        currency = request.POST.get("currency","").upper()
        amount = float(request.POST.gey("amount") or "0")

        if amount > 0:
            wallet,_ =Wallet.objects.get_or_create(user=request.user, currency=currency.upper())

            wallet.balance = float(wallet.balance) + amount
            wallet.save()
            return redirect("dashboard")

    wallet = Wallet.objects.filter(user=request.user)
    return render(request, "transfers/dashboard.html", {"wallets": wallet})