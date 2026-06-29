import json
import os

TRADE_FILE = "trade_history.json"

def load_trades():
    if os.path.exists(TRADE_FILE):
        with open(TRADE_FILE, "r") as f:
            return json.load(f)
    return []

def save_trade(city, prediction, decision, confidence, bet_size):
    trades = load_trades()

    trade = {
        "city": city,
        "prediction": prediction,
        "decision": decision,
        "confidence": confidence,
        "bet_size": bet_size
    }

    trades.append(trade)

    with open(TRADE_FILE, "w") as f:
        json.dump(trades, f, indent=4)

    return trade