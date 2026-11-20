from src.converter import convert
from src.fees import fees
from src.transfer import transfer
amount = 100

result = transfer(amount, "USD", "EUR")
print(result)