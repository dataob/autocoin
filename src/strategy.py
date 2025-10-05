import ta

def apply_sma_signal(df, short_window=10, long_window=30):
    df['SMA_Short'] = ta.trend.sma_indicator(df['close'], window=short_window)
    df['SMA_Long'] = ta.trend.sma_indicator(df['close'], window=long_window)

    prev_short, prev_long = df['SMA_Short'].iloc[-2], df['SMA_Long'].iloc[-2]
    curr_short, curr_long = df['SMA_Short'].iloc[-1], df['SMA_Long'].iloc[-1]

    if prev_short < prev_long and curr_short > curr_long:
        return "BUY"
    if prev_short > prev_long and curr_short < curr_long:
        return "SELL"
    return "HOLD"
