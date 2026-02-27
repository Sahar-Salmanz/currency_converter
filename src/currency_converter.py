import requests
from cachetools import cached, TTLCache


# Create a cache with a maximum size of 100 and a time-to-live of 1 hour (3600 seconds)
cache = TTLCache(maxsize=100, ttl=3600)

@cached(cache)
def get_exchange_rate(base_currency: str, target_currency: str) -> float:
    """
    Fetches the exchange rate from the API and caches the result for 1 hour.

    :param base_currency: The currency you want to convert from (e.g., 'USD').
    :param target_currency: The currency you want to convert to (e.g., 'EUR').
    :raises Exception: If the API request fails.
    :return: The exchange rate from base_currency to target_currency.
    """
    url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"API request failed with status code {response.status_code}")
    return response.json()['rates'][target_currency]

def convert_currency(amount: float, exchange_rate: float) -> float:
    """
    Converts the amount from the base currency to the target currency using the exchange rate.

    :param amount: The amount in the base currency.
    :param exchange_rate: The exchange rate from base to target currency.
    :return: The converted amount in the target currency.
    """
    return amount * exchange_rate


# Test cate
if __name__ == '__main__':
    base_currency = input('Enter base currency: ')
    target_currency = input('Enter target currency: ')
    amount = float(input('Enter amount: '))
    exchange_rate =  get_exchange_rate(base_currency, target_currency)
    converted_amount = convert_currency(amount, exchange_rate)
    print(f'{amount} {base_currency} is {converted_amount} {target_currency}')