import json
import os

TRADE_FILE = "trade_history.json"

def get_statistics():
    if not os.path.exists(TRADE_FILE):
        return {"Total Trades": 0}

    with open(TRADE_FILE) as f:
        trades = json.load(f)

    buys = sum(1 for t in trades if t["decision"] == "BUY")
    sells = sum(1 for t in trades if t["decision"] == "SELL")

    return {
        "Total Trades": len(trades),
        "BUY Trades": buys,
        "SELL Trades": sells
    }