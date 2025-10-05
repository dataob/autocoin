import pandas as pd
from .config import SYMBOL, INTERVAL
from .binance_client import get_client

client = get_client()

def get_klines(symbol=SYMBOL, interval=INTERVAL, limit=100):
    kl = client.futures_klines(symbol=symbol, interval=interval, limit=limit)
    df = pd.DataFrame(kl, columns=[
        'timestamp','open','high','low','close','volume',
        'close_time','quote_asset_volume','trades',
        'taker_base','taker_quote','ignore'
    ])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df[['open','high','low','close','volume']] = df[['open','high','low','close','volume']].astype(float)
    return df
