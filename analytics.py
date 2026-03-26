# analytics.py
import json
from collections import defaultdict

TRANSACTION_FILE = "data/transactions.json"
ACCOUNT_FILE = "data/accounts.json"


# -------------------------------
# Helpers
# -------------------------------
def load_json(path):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except:
        return []


# -------------------------------
# Dashboard Analytics
# -------------------------------
def get_dashboard_data(user_id):
    transactions = load_json(TRANSACTION_FILE)
    accounts = load_json(ACCOUNT_FILE)

    user_txs = [t for t in transactions if t["user_id"] == user_id]

    sent = sum(t["amount"] for t in user_txs if t["type"] in ["WITHDRAW", "TRANSFER"])
    received = sum(t["amount"] for t in user_txs if t["type"] == "DEPOSIT")

    account = next((a for a in accounts if a["user_id"] == user_id), None)
    balance = account["balance"] if account else 0

    rewards = int(received * 0.02)  # 2% reward logic

    risk_score = calculate_risk(user_txs)

    return {
        "balance": balance,
        "sent": sent,
        "received": received,
        "rewards": rewards,
        "risk_score": risk_score
    }


# -------------------------------
# Risk Analytics (Module 3 Core)
# -------------------------------
def calculate_risk(transactions):
    """
    Simple but defendable risk model
    """

    if not transactions:
        return "LOW"

    total_withdrawals = sum(
        t["amount"] for t in transactions if t["type"] != "DEPOSIT"
    )

    if total_withdrawals > 100000:
        return "HIGH"
    elif total_withdrawals > 50000:
        return "MEDIUM"
    else:
        return "LOW"


# -------------------------------
# Analytics Feed (called by transactions.py)
# -------------------------------
def update_analytics(user_id, transaction):
    """
    Hook for future big data extension.
    Currently implicit via transaction logs.
    """
    pass
