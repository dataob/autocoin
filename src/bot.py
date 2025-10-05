import time
from datetime import datetime
from .config import (SYMBOL, INTERVAL, SHORT_WINDOW, LONG_WINDOW,
                     LEVERAGE, RISK_PERCENT, STOP_PERCENT, TAKE_PERCENT, ORDER_MIN_QTY)
from .binance_client import get_client, ensure_futures_settings
from .data import get_klines
from .strategy import apply_sma_signal
from .risk import get_balance, set_stop_take, position_size
from .trade import last_price, market_order
from .monitor import notify

client = get_client()
ensure_futures_settings(client, SYMBOL, leverage=LEVERAGE, isolated=True)

def run():
    while True:
        try:
            df = get_klines(SYMBOL, INTERVAL, 100)
            signal = apply_sma_signal(df, SHORT_WINDOW, LONG_WINDOW)
            price = last_price(SYMBOL)
            bal = get_balance()

            if signal in ("BUY", "SELL"):
                sl, tp = set_stop_take(price, STOP_PERCENT, TAKE_PERCENT, signal)
                qty = position_size(bal, RISK_PERCENT, price, sl, LEVERAGE)
                qty = max(qty, ORDER_MIN_QTY)

                order = market_order(SYMBOL, signal, qty)
                if order:
                    notify(f"✅ {signal} {qty} @ {price} | SL {sl} / TP {tp} | bal {bal:.2f}")
                else:
                    notify(f"⚠️ 주문 미체결: {signal} {qty}")

            else:
                print(f"[{datetime.now()}] HOLD | price {price}")

            time.sleep(3600)  # 1시간 주기 (INTERVAL=1h일 때 권장)

        except Exception as e:
            notify(f"⚠️ 루프 오류: {e}")
            time.sleep(60)

if __name__ == "__main__":
    run()
