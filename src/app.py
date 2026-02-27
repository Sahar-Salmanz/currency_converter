import streamlit as st
from constants import CURRENCIES
from currency_converter import get_exchange_rate, convert_currency 


st.title(":dollar: Currency Converter")

st.markdown("""
This app converts an amount from one currency to another using the latest exchange rates.
""")

# User input for base currency, target currency, and amount
base_currency = st.selectbox('Select base currency', CURRENCIES, index=0, key='base_currency')
target_currency = st.selectbox('Select target currency', CURRENCIES, index=0, key='target_currency')
amount = st.number_input('Enter amount', min_value=0.0, value=1.0)

# Perform currency conversion when the user clicks the "Convert" button
convert_button = st.button('Convert')
if convert_button and amount > 0 and base_currency and target_currency:
    exchange_rate = get_exchange_rate(base_currency, target_currency)
    if exchange_rate:
        converted_amount = convert_currency(amount, exchange_rate)
        st.success(f"💱 Exchange Rate = {converted_amount:.2f}")
        col1, col2, col3 = st.columns(3)
        col1.metric(label="Base Currency", value=f"{amount:.2f} {base_currency}")
        col2.markdown("<div style='text-align: center; font-size: 60px; color: green'>→</div>", unsafe_allow_html=True)
        col3.metric(label="Target Currency", value=f"{converted_amount:.2f} {target_currency}")
    else:
        st.error("Failed to retrieve exchange rate.")

st.markdown("---")
st.markdown("### ℹ️ About:")
st.markdown("""
This currency converter app uses the [ExchangeRate-API](https://www.exchangerate-api.com/) to fetch the latest exchange rates. It allows users to select a base currency, a target currency, and an amount to convert. The app then calculates and displays the converted amount based on the current exchange rate.
""")
