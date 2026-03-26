import json
from datetime import datetime

TRANSACTIONS_FILE = "transactions.json"


# -------------------------------
# LOAD TRANSACTIONS
# -------------------------------
def load_transactions():
    try:
        with open(TRANSACTIONS_FILE, "r") as f:
            return json.load(f)
    except:
        return []


# -------------------------------
# SAVE TRANSACTIONS
# -------------------------------
def save_transactions(transactions):
    with open(TRANSACTIONS_FILE, "w") as f:
        json.dump(transactions, f, indent=4)


# -------------------------------
# GET USER TRANSACTIONS
# -------------------------------
def get_user_transactions(username):
    transactions = load_transactions()
    return [
        tx for tx in transactions
        if tx["from_account"] == username or tx["to_account"] == username
    ]


# -------------------------------
# CREATE TRANSACTION
# -------------------------------
def create_transaction(sender, receiver, amount, tx_type="TRANSFER"):

    transactions = load_transactions()

    transaction = {
        "from_account": sender,      # who sent
        "to_account": receiver,     # who received
        "amount": amount,
        "type": tx_type,
        "status": "SUCCESS",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    transactions.append(transaction)
    save_transactions(transactions)

    return transaction
