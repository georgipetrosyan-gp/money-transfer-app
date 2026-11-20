from src.fees import fees
from src.converter import convert

def transfer(amount, fromC, toC):
    fee = fees(amount)

    amountConverted = amount - fee

    result =  round(convert(amountConverted, fromC, toC),2)

    infoUser = {"Amount": amount, "Fee": fee, "Converted_Amount": amountConverted, "You_get": result }

    return infoUser

