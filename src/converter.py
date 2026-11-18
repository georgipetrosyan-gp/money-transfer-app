import requests


def convert(amount, fromC, toC):
    url = f"https://api.frankfurter.dev/v2/rate/{fromC}/{toC}"
    try: 
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data=response.json()
        return amount * data["rate"]
    except requests.exceptions.HTTPError:
        raise ValueError(f"Invalid currency code: {fromC} or {toC}")
    except requests.exceptions.RequestException:
        raise ConnectionError("Could not connect to the currency service. Check your internet.")