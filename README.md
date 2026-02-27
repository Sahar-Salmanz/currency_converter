<image src='./images/banner.png'>


# 💱 Currency Converter
A simple and interactive __Currency Converter__ built with __Python__ and __Streamlit__.  
The app fetches real-time exchange rates from __ExchangeRate-API__ and caches them for improved performance.


## Features
* 🌍 Convert between multiple international currencies
* 🔄 Real-time exchange rates
* ⚡ 1-hour caching using `TTLCache` (reduces unnecessary API calls)
* 🖥️ Clean and interactive UI built with __Streamlit__
* 🧪 CLI version for quick terminal-based conversions


## Project Structure
```
currency_converter/
│
├── src/
│   ├── app.py                # Streamlit web app
│   ├── currency_converter.py # Core logic (API + conversion)
│   └── constants.py          # Supported currency list
│
├── requirements.txt
└── README.md
```


## Installation
1. __Clone the repository__:
```
git clone https://github.com/Sahar-Salmanz/currency_converter.git
cd currency-converter
```

2. __Create and activate a virtual environment__:
```
conda create --name currency_conv python=3.10
conda activate currency_conv
```

3. __Install dependencies__:
```
pip install -r requirements.txt
```


## Running the App
Run the Streamlit application:
```
streamlit run src/app.py
```


## How It Works
1️⃣ __Fetching Exchange Rates__  
The function:
```
get_exchange_rate(base_currency, target_currency)
```
* Sends a GET request to the ExchangeRate-API.
* Retrieves the latest exchange rates.
* Caches results for 1 hour using TTLCache.  

This prevents excessive API calls and improves performance.

2️⃣ __Currency Conversion__  
The function:
```
convert_currency(amount, exchange_rate)
```

Simply multiplies:
```
amount × exchange_rate
```


## Dependencies
* `requests`
* `streamlit`
* `cachetools`


## Caching Strategy
The app uses:
```
TTLCache(maxsize=100, ttl=3600)
```

* Maximum 100 cached exchange rate pairs
* Cache expires after 1 hour (3600 seconds)  

This improves speed and reduces API usage.


## ℹ️ About the API
Exchange rate data is provided by:  

__ExchangeRate-API__  
Website: https://www.exchangerate-api.com/  

No API key is required for basic usage.