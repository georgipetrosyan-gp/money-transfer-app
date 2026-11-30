from django.shortcuts import render
from src.transfer import transfer
from .models import Transfer
from django.contrib.auth.forms import UserCreationForm 
from django.shortcuts import redirect
# Create your views here.

def home(request):
    error = None
    result = None

    if request.method == "POST":
        amount = float(request.POST["amount"])
        from_currency = request.POST["from_currency"].strip().upper()
        to_currency = request.POST["to_currency"].strip().upper()
        try:
            result = transfer(amount, from_currency,to_currency)

            Transfer.objects.create(
                amount_sent = result["Amount"],
                fee = result["Fee"],
                amount_converted = result["Converted_Amount"],
                amount_received = result["You_get"],
                from_currency = from_currency,
                to_currency = to_currency,
            )

        except (ValueError, ConnectionError) as e:
            error = str(e)


    return render(request, "transfers/home.html", {"result": result, "error": error})

def history(request):
    transfers = Transfer.objects.order_by("-created_at")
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