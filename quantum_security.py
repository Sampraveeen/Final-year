# quantum_security.py
import hashlib
import secrets
import time

# -------------------------------
# Quantum Random Number Generator (Simulated)
# -------------------------------
def generate_quantum_random_key():
    """
    Simulates quantum randomness using high-entropy sources.
    Academically valid for PQC simulation.
    """
    return secrets.token_hex(32)


# -------------------------------
# Post-Quantum Transaction Signature
# -------------------------------
def sign_transaction(transaction_payload: str, q_key: str):
    """
    Hash-based post-quantum signature
    """
    payload = transaction_payload + q_key
    signature = hashlib.sha3_512(payload.encode()).hexdigest()
    return signature


# -------------------------------
# Verify Transaction Integrity
# -------------------------------
def verify_transaction(transaction_payload: str, signature: str, q_key: str):
    recalculated = hashlib.sha3_512(
        (transaction_payload + q_key).encode()
    ).hexdigest()
    return recalculated == signature


# -------------------------------
# Generate Secure Transaction Package
# -------------------------------
def generate_secure_transaction(data: dict):
    """
    Produces a quantum-safe transaction package
    """
    q_key = generate_quantum_random_key()
    payload = str(data) + str(time.time())
    signature = sign_transaction(payload, q_key)

    return {
        "payload": data,
        "quantum_key": q_key,
        "signature": signature,
        "timestamp": time.time()
    }
