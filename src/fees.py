
def fees(amount, fixed = 0.5, prc = 0.006):
    if amount <= 0.5:
        raise ValueError("Amount should be grater than 0.")
    
    fee = round(amount*prc+fixed,2)

    return fee 