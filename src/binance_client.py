from binance.client import Client
from binance.exceptions import BinanceAPIException
from .config import BINANCE_API_KEY, BINANCE_API_SECRET, BINANCE_TESTNET

def get_client() -> Client:
    client = Client(BINANCE_API_KEY, BINANCE_API_SECRET, testnet=BINANCE_TESTNET)
    return client

def ensure_futures_settings(client, symbol, leverage=3, isolated=True):
    try:
        if isolated:
            client.futures_change_margin_type(symbol=symbol, marginType='ISOLATED')
    except BinanceAPIException:
        pass
    try:
        client.futures_change_leverage(symbol=symbol, leverage=leverage)
    except BinanceAPIException:
        pass
