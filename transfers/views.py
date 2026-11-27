from django.shortcuts import render
from src.transfer import transfer

# Create your views here.

def home(request):
    error = None
    result = None

    if request.method == "POST":
        try:
            amount = float(request.POST["amount"])
            from_currency = request.POST["from_currency"]
            to_currency = request.POST["to_currency"]
            result = transfer(amount, from_currency,to_currency)
        except (ValueError, ConnectionError) as e:
            error = str(e)


    return render(request, "transfers/home.html", {"result": result, "error": error})

