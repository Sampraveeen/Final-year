# auth.py
import json
import hashlib
import uuid
import time

USER_FILE = "data/users.json"


# -------------------------------
# Utilities
# -------------------------------
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def load_users():
    try:
        with open(USER_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=4)


# -------------------------------
# Register User
# -------------------------------
def register_user(form):
    users = load_users()

    # Check duplicate username
    for u in users:
        if u["username"] == form["username"]:
            return False, "User already exists"

    new_user = {
        "user_id": str(uuid.uuid4()),
        "username": form["username"],
        "password_hash": hash_password(form["password"]),
        "created_at": time.time(),
        "kyc_verified": False
    }

    users.append(new_user)
    save_users(users)

    return True, "Registration successful"


# -------------------------------
# Authenticate User
# -------------------------------
def authenticate(username, password):
    users = load_users()
    password_hash = hash_password(password)

    for user in users:
        if user["username"] == username and user["password_hash"] == password_hash:
            return {
                "user_id": user["user_id"],
                "username": user["username"],
                "kyc_verified": user["kyc_verified"]
            }

    return None
