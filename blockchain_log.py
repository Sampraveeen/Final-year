# blockchain_log.py
import json
import hashlib
import time

CHAIN_FILE = "data/blockchain.json"


# -------------------------------
# Load Blockchain
# -------------------------------
def load_chain():
    try:
        with open(CHAIN_FILE, "r") as f:
            return json.load(f)
    except:
        return []


# -------------------------------
# Save Blockchain
# -------------------------------
def save_chain(chain):
    with open(CHAIN_FILE, "w") as f:
        json.dump(chain, f, indent=4)


# -------------------------------
# Create Genesis Block
# -------------------------------
def create_genesis_block():
    return {
        "index": 0,
        "timestamp": time.time(),
        "event": "GENESIS",
        "data": "Initial block",
        "previous_hash": "0",
        "hash": hashlib.sha256("GENESIS".encode()).hexdigest()
    }


# -------------------------------
# Log Event to Blockchain
# -------------------------------
def log_to_chain(event_type, data):
    chain = load_chain()

    if not chain:
        chain.append(create_genesis_block())

    last_block = chain[-1]

    block = {
        "index": len(chain),
        "timestamp": time.time(),
        "event": event_type,
        "data": data,
        "previous_hash": last_block["hash"]
    }

    block_string = f"{block['index']}{block['timestamp']}{block['event']}{block['data']}{block['previous_hash']}"
    block["hash"] = hashlib.sha256(block_string.encode()).hexdigest()

    chain.append(block)
    save_chain(chain)


# -------------------------------
# Verify Blockchain Integrity
# -------------------------------
def verify_chain():
    chain = load_chain()    

    for i in range(1, len(chain)):
        prev = chain[i - 1]
        curr = chain[i]

        recalculated = hashlib.sha256(
            f"{curr['index']}{curr['timestamp']}{curr['event']}{curr['data']}{curr['previous_hash']}".encode()
        ).hexdigest()

        if curr["hash"] != recalculated:
            return False

        if curr["previous_hash"] != prev["hash"]:
            return False

    return True
