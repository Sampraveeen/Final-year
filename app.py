from flask import Flask, request, jsonify, session, render_template
from auth import authenticate, register_user
from transactions import create_transaction, get_user_transactions
from analytics import get_dashboard_data
from blockchain_log import log_to_chain
from flask import redirect, url_for


app = Flask(__name__)
app.secret_key = "FINAL_YEAR_SECRET_KEY"

# ============================
# FRONTEND PAGES
# ============================

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/transactions")
def transactions_page():
    return render_template("transactions.html", user=session.get("user"))

@app.route("/loans")
def loans():
    return render_template("loans.html")

@app.route("/rewards")
def rewards():
    return render_template("rewards.html")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/transfer")
def transfer():
    return render_template("transfer.html")

@app.route("/ar_view")
def ar_view():
    return render_template("ar_view.html")

@app.route("/bank")
def bank():
    return render_template("bank.html")

@app.route("/biometric")
def biometric():
    return render_template("biometric.html")


# ============================
# AUTH APIs
# ============================

@app.route("/api/signup", methods=["POST"])
def api_signup():
    data = request.get_json()
    success, message = register_user(data)

    if not success:
        return jsonify({"status": "FAILED", "message": message}), 400

    log_to_chain("REGISTER", {"username": data["username"]})
    return jsonify({"status": "SUCCESS"})


@app.route("/api/login", methods=["POST"])
def api_login():
    data = request.get_json()
    user = authenticate(data["username"], data["password"])

    if not user:
        return jsonify({"status": "FAILED"}), 401

    session["user"] = user
    log_to_chain("LOGIN", {"username": user["username"]})
    return jsonify({"status": "SUCCESS"})


# ============================
# DASHBOARD API
# ============================

@app.route("/api/dashboard")
def api_dashboard():
    if "user" not in session:
        return jsonify({"error": "UNAUTHORIZED"}), 401

    user = session["user"]
    return jsonify(get_dashboard_data(user["username"]))


# ============================
# TRANSACTION API (FINAL)
# ============================

@app.route("/api/transaction", methods=["POST"])
def api_transaction():
    if "user" not in session:
        return jsonify({"error": "UNAUTHORIZED"}), 401

    try:
        data = request.get_json()
        sender = session["user"]["username"]
        receiver = data["receiver"]
        amount = int(data["amount"])
        tx_type = data.get("type", "TRANSFER")  # Credit/Debit support

        create_transaction(sender, receiver, amount, tx_type)

        log_to_chain("TRANSACTION", {
            "from": sender,
            "to": receiver,
            "amount": amount,
            "type": tx_type
        })

        return jsonify({"status": "TRANSACTION_SUCCESS"})

    except Exception as e:
        print("Transaction error:", e)
        return jsonify({"status": "FAILED"}), 500


# ============================
# GET USER TRANSACTIONS  ⭐ FIX
# ============================

@app.route("/api/transactions")
def api_transactions():
    if "user" not in session:
        return jsonify({"error": "UNAUTHORIZED"}), 401

    username = session["user"]["username"]
    return jsonify(get_user_transactions(username))


# ============================
# REWARDS API
# ============================

@app.route("/api/rewards/status", methods=["POST"])
def update_rewards_status():
    if "user" not in session:
        return jsonify({"error": "UNAUTHORIZED"}), 401

    data = request.get_json()
    program = data.get("program")
    action = data.get("action")

    log_to_chain("REWARD_UPDATE", {
        "user": session["user"]["username"],
        "program": program,
        "action": action
    })

    return jsonify({
        "status": "SUCCESS",
        "program": program,
        "action": action
    })


# =========================
# SAVE KYC DATA
# =========================

@app.route("/api/kyc", methods=["POST"])
def save_kyc():
    if "user" not in session:
        return jsonify({"status": "UNAUTHORIZED"}), 401

    data = request.json

    session["kyc"] = {
        "name": data["name"],
        "dob": data["dob"],
        "gender": data["gender"],
        "aadhaar": data["aadhaar"],
        "pan": data["pan"],
        "address": data["address"],
        "city": data["city"],
        "state": data["state"],
        "pincode": data["pincode"],
        "account": data["account"],
        "ifsc": data["ifsc"],
        "type": data["type"]
    }

    return jsonify({"status": "SUCCESS"})


# =========================
# GET KYC DATA
# =========================

@app.route("/api/kyc")
def get_kyc():
    if "kyc" not in session:
        return jsonify({})
    return jsonify(session["kyc"])


# ============================
# LOGOUT
# ============================

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

# ============================
# RUN SERVER
# ============================

if __name__ == "__main__":
    app.run(debug=True)
