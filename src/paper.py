import time
from datetime import datetime
from .data import get_klines
from .strategy import apply_sma_signal
from .trade import last_price

def paper(symbol='BTCUSDT', interval='1h'):
    print("📈 페이퍼 트레이딩 시작")
    while True:
        df = get_klines(symbol, interval, 100)
        sig = apply_sma_signal(df, 10, 30)
        price = last_price(symbol)
        print(f"[{datetime.now()}] 신호: {sig} | 가격: {price}")
        time.sleep(3600)

if __name__ == "__main__":
    paper()
