import os
from dotenv import load_dotenv

load_dotenv()

SYMBOL = os.getenv("SYMBOL", "BTCUSDT")
INTERVAL = os.getenv("INTERVAL", "1h")
SHORT_WINDOW = int(os.getenv("SHORT_WINDOW", 10))
LONG_WINDOW = int(os.getenv("LONG_WINDOW", 30))
LEVERAGE = int(os.getenv("LEVERAGE", 3))
RISK_PERCENT = float(os.getenv("RISK_PERCENT", 1.0))
STOP_PERCENT = float(os.getenv("STOP_PERCENT", 0.5))
TAKE_PERCENT = float(os.getenv("TAKE_PERCENT", 1.0))
ORDER_MIN_QTY = float(os.getenv("ORDER_MIN_QTY", 0.001))

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET", "")
BINANCE_TESTNET = os.getenv("BINANCE_TESTNET", "true").lower() == "true"

DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
