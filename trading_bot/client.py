from binance.client import Client
from dotenv import load_dotenv
import os


def get_client():
    # Load API keys from .env file
    load_dotenv()

    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    # Create Binance client in TESTNET mode
    client = Client(api_key, api_secret, testnet=True)

    return client