from flask import Flask, render_template, request, jsonify
import math
import re
import secrets
import string

app = Flask(__name__)

COMMON_PATTERNS = [
    "password", "123456", "qwerty", "admin", "letmein",
    "welcome", "monkey", "dragon", "abc123", "iloveyou",
    "111111", "123123", "passw0rd", "shadow", "master"
]

def calculate_entropy(password: str) -> float:
    pool = 0
    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        pool += 33
    if pool == 0 or len(password) == 0:
        return 0.0
    return round(len(password) * math.log2(pool), 2)

def estimate_crack_time(entropy: float) -> str:
    # Assumes an offline GPU attacker capable of 10 billion guesses/second
    guesses_per_sec = 1e10
    if entropy <= 0:
        return "Instant"
    seconds = (2 ** entropy) / (2 * guesses_per_sec)
    if seconds < 1:
        return "Less than 1 second"
    if seconds < 60:
        return f"{int(seconds)} seconds"
    if seconds < 3600:
        return f"{int(seconds / 60)} minutes"
    if seconds < 86400:
        return f"{int(seconds / 3600)} hours"
    if seconds < 31536000:
        return f"{int(seconds / 86400)} days"
    years = seconds / 31536000
    if years < 1000:
        return f"{int(years)} years"
    if years < 1e6:
        return f"{years / 1000:.1f}K years"
    if years < 1e9:
        return f"{years / 1e6:.1f}M years"
    return "Billions+ years"

def generate_secure_password(length: int = 16, include_symbols: bool = True) -> str:
    alphabet = string.ascii_letters + string.digits
    if include_symbols:
        alphabet += "!@#$%^&*()-_=+[]{}?"
    while True:
        pwd = "".join(secrets.choice(alphabet) for _ in range(length))
        has_lower = any(c.islower() for c in pwd)
        has_upper = any(c.isupper() for c in pwd)
        has_digit = any(c.isdigit() for c in pwd)
        has_sym = any(not c.isalnum() for c in pwd) if include_symbols else True
        if has_lower and has_upper and has_digit and has_sym:
            return pwd

def analyze_password(password: str) -> dict:
    checks = {
        "length_12": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "digits": bool(re.search(r"[0-9]", password)),
        "symbols": bool(re.search(r"[^a-zA-Z0-9]", password)),
        "no_common": not any(p in password.lower() for p in COMMON_PATTERNS),
        "no_repeats": not bool(re.search(r"(.)\1{2,}", password)),
    }

    score = 0
    suggestions = []

    if len(password) >= 16:
        score += 30
    elif len(password) >= 12:
        score += 22
    elif len(password) >= 8:
        score += 12
        suggestions.append("Increase length to at least 12–16 characters.")
    else:
        suggestions.append("Password is too short. Use at least 12 characters.")

    if checks["uppercase"]:
        score += 15
    else:
        suggestions.append("Add uppercase letters (A–Z).")

    if checks["lowercase"]:
        score += 15
    else:
        suggestions.append("Add lowercase letters (a–z).")

    if checks["digits"]:
        score += 15
    else:
        suggestions.append("Include numbers (0–9).")

    if checks["symbols"]:
        score += 15
    else:
        suggestions.append("Include special characters (e.g., !@#$%^&*).")

    if checks["no_common"]:
        score += 5
    else:
        score = max(0, score - 25)
        suggestions.append("Avoid common words or keyboard patterns (e.g., 'password', '123456', 'qwerty').")

    if checks["no_repeats"]:
        score += 5
    else:
        score = max(0, score - 10)
        suggestions.append("Avoid repeating the same character 3 or more times in a row.")

    score = max(0, min(100, score))
    entropy = calculate_entropy(password)
    crack_time = estimate_crack_time(entropy)

    if score < 35:
        label = "Weak"
        color = "#ef4444"
    elif score < 60:
        label = "Fair"
        color = "#f59e0b"
    elif score < 85:
        label = "Strong"
        color = "#10b981"
    else:
        label = "Very Strong"
        color = "#8b5cf6"

    return {
        "score": score,
        "label": label,
        "color": color,
        "entropy": entropy,
        "crack_time": crack_time,
        "length": len(password),
        "checks": checks,
        "suggestions": suggestions if suggestions else ["Great job! This password follows strong security practices."],
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    data = request.get_json(silent=True) or {}
    password = data.get("password", "")
    if not isinstance(password, str):
        return jsonify({"error": "Invalid input"}), 400
    return jsonify(analyze_password(password))

@app.route("/api/generate", methods=["GET"])
def api_generate():
    try:
        length = int(request.args.get("length", 16))
        length = max(12, min(32, length))
    except ValueError:
        length = 16
    include_symbols = request.args.get("symbols", "true").lower() == "true"
    pwd = generate_secure_password(length=length, include_symbols=include_symbols)
    return jsonify({"password": pwd, "analysis": analyze_password(pwd)})

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
