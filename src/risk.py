from .binance_client import get_client
client = get_client()

def get_balance(asset='USDT'):
    bal = client.futures_account_balance()
    for it in bal:
        if it['asset'] == asset:
            return float(it['balance'])
    return 0.0

def set_stop_take(entry_price, stop_percent=0.5, take_percent=1.0, side='BUY'):
    if side == 'BUY':
        sl = entry_price * (1 - stop_percent/100)
        tp = entry_price * (1 + take_percent/100)
    else:
        sl = entry_price * (1 + stop_percent/100)
        tp = entry_price * (1 - take_percent/100)
    return round(sl, 2), round(tp, 2)

def position_size(balance, risk_percent, entry_price, stop_price, leverage=3):
    risk_amt = balance * (risk_percent/100.0)
    per_unit = abs(entry_price - stop_price)
    if per_unit == 0:
        return 0.0
    qty = (risk_amt / per_unit) * leverage
    return round(qty, 4)
