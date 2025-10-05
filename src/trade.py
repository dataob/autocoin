from binance.enums import SIDE_BUY, SIDE_SELL, ORDER_TYPE_MARKET
from binance.exceptions import BinanceAPIException
from .binance_client import get_client
from .monitor import notify

client = get_client()

def last_price(symbol: str) -> float:
    ticker = client.futures_symbol_ticker(symbol=symbol)
    return float(ticker['price'])

def market_order(symbol: str, side: str, quantity: float):
    if quantity <= 0:
        notify("❗수량이 0 이하입니다. 주문 취소")
        return None
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=SIDE_BUY if side == "BUY" else SIDE_SELL,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )
        return order
    except BinanceAPIException as e:
        notify(f"🚨 주문 실패: {e.message}")
        return None
