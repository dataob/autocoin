from .data import get_klines
from .strategy import apply_sma_signal

def backtest(symbol='BTCUSDT', interval='1h', limit=1000, fee=0.0004):
    df = get_klines(symbol, interval, limit)
    balance = 1000.0
    position = None
    entry = 0.0
    wins, losses = 0, 0

    for i in range(2, len(df)):
        sig = apply_sma_signal(df.iloc[:i+1], 10, 30)
        price = df['close'].iloc[i]

        if sig == 'BUY' and position != 'LONG':
            if position == 'SHORT':
                pnl = (entry - price) / entry - fee
                balance *= (1 + pnl)
                wins += int(pnl > 0); losses += int(pnl <= 0)
            position, entry = 'LONG', price

        elif sig == 'SELL' and position != 'SHORT':
            if position == 'LONG':
                pnl = (price - entry) / entry - fee
                balance *= (1 + pnl)
                wins += int(pnl > 0); losses += int(pnl <= 0)
            position, entry = 'SHORT', price

    print(f"최종 잔액: {balance:.2f} USDT")
    print(f"수익률: {(balance-1000)/10:.2f}%")
    print(f"승/패: {wins}/{losses}")

if __name__ == "__main__":
    backtest()
