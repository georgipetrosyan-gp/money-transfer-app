from src.converter import convert

def test_convert_same_currency():
    assert convert(100, "USD", "USD") ==  100