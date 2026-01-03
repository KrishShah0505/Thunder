import yfinance as yf
import requests
from core.memory import Memory
from core.speech import say
from core.utils import safe_filename

class Finance:
    def __init__(self):
         self.crypto_url = "https://api.coingecko.com/api/v3/simple/price"
    def get_stock_price(self,symbol="AAPL"):
            try:
                stock=yf.Ticker(symbol)
                price = stock.history(period="1d")["Close"].iloc[-1]
                return f"The current price of {symbol} is ${price:.2f}"
            except Exception as e:
                return f"Error fetching stock price: {e}"
    def get_crypto_price(self, coin="bitcoin"):
        try:
            url = f"{self.crypto_url}?ids={coin}&vs_currencies=usd"
            res = requests.get(url).json()
            if coin in res and "usd" in res[coin]:
                price = res[coin]["usd"]
                return f"{coin.capitalize()} is trading at ${price}."
            else:
                return f"Could not find price for {coin}. Try another coin."
        except Exception as e:
            return f"Error fetching crypto price: {e}"


    def get_forex(self, base="USD", target="INR"):
        try:
            url = f"https://open.er-api.com/v6/latest/{base}"
            res = requests.get(url).json()
            rate = res["rates"].get(target)
            if rate:
                return f"1 {base} = {rate:.2f} {target}"
            else:
                return f"Currency {target} not found in API response."
        except Exception as e:
            return f"Error fetching forex rates: {e}"


    def get_finance_news(self):
        try:
            url = "https://newsapi.org/v2/top-headlines?category=business&country=us&apiKey=9f77e23e694948129ebba84678c02518"
            res = requests.get(url).json()
            headlines = [a["title"] for a in res.get("articles", [])[:5]]
            print("Top finance news: " + "; ".join(headlines))
            return "Top finance news: " + "; ".join(headlines)
        except Exception as e:
            return f"Error fetching news: {e}"


ticker_map = {
    "tata motors": "TATAMOTORS.NS",
    "tcs": "TCS.NS",
    "tata steel": "TATASTEEL.NS",
    "reliance": "RELIANCE.NS",
    "hdfc bank": "HDFCBANK.NS",
    "infosys": "INFY.NS",
    "icici": "ICICIBANK.NS",
    "apple": "AAPL",
    "microsoft": "MSFT",
    "google": "GOOGL",
    "amazon": "AMZN"
}
currency_map = {
    "dollar": "USD",
    "usd": "USD",
    "euro": "EUR",
    "eur": "EUR",
    "rupee": "INR",
    "inr": "INR",
    "yen": "JPY",
    "jpy": "JPY",
    "pound": "GBP",
    "gbp": "GBP",
    "canadian dollar": "CAD",
    "cad": "CAD",
    "australian dollar": "AUD",
    "aud": "AUD",
    "swiss franc": "CHF",
    "chf": "CHF",
    "chinese yuan": "CNY",
    "cny": "CNY",
    "south african rand": "ZAR",
    "zar": "ZAR",
    "brazilian real": "BRL",
    "brl": "BRL",
    "russian ruble": "RUB",
    "rub": "RUB",
    "indian rupee": "INR",
    "aed": "AED",
    "saudi riyal": "SAR",
    "sar": "SAR",
    "singapore dollar": "SGD",
    "sgd": "SGD",
    "new zealand dollar": "NZD",
    "nzd": "NZD",
    "dirham": "AED",

}
crypto_map = {
    "btc": "bitcoin",
    "bitcoin": "bitcoin",
    "eth": "ethereum",
    "ethereum": "ethereum",
    "doge": "dogecoin",
    "dogecoin": "dogecoin",
    "ada": "cardano",
    "cardano": "cardano"
}
