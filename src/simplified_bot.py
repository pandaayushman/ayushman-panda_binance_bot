import logging
import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()  # Load keys from .env
if os.path.exists("../.env"):
    load_dotenv("../.env")
else:
    load_dotenv(".env")
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

class BasicBot:
    def __init__(self, testnet: bool = True):
        """Initialize Binance Futures Testnet client."""
        if not API_KEY or not API_SECRET:
            raise ValueError("API key or secret missing. Please set them in .env")
        self.client = Client(API_KEY, API_SECRET)
        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com"
        logging.info("Binance Testnet client initialized.")

if __name__ == "__main__":
    from dotenv import load_dotenv
    import os

    load_dotenv()
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")
    base_url = os.getenv("BASE_URL")

    from binance.client import Client
    client = Client(api_key, api_secret)
    client.FUTURES_URL = base_url

    try:
        account_info = client.futures_account()
        print("Connection successful! Account info:")
        print(account_info)
    except Exception as e:
        print("Connection failed:", e)
