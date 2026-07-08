import secrets
import string
import math
import re
import pandas as pd
from datetime import datetime


COMMON_PASSWORDS = {
    "123456",
    "123456789",
    "password",
    "password123",
    "admin",
    "qwerty",
    "welcome",
    "abc123",
    "football",
    "dragon",
    "monkey",
    "letmein",
    "login",
    "india123",
    "iloveyou",
    "111111",
    "000000",
    "test123",
    "master",
    "root"
}


SPECIAL_CHARACTERS = "!@#$%^&*()-_=+[]{}<>?/"



def generate_password(
    length=16,
    uppercase=True,
    lowercase=True,
    numbers=True,
    symbols=True
):

    characters = ""
    password = []

    if uppercase:
        characters += string.ascii_uppercase
        password.append(secrets.choice(string.ascii_uppercase))

    if lowercase:
        characters += string.ascii_lowercase
        password.append(secrets.choice(string.ascii_lowercase))

    if numbers:
        characters += string.digits
        password.append(secrets.choice(string.digits))

    if symbols:
        characters += SPECIAL_CHARACTERS
        password.append(secrets.choice(SPECIAL_CHARACTERS))

    if not characters:
        return None

    while len(password) < length:
        password.append(secrets.choice(characters))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# ==========================================
# PASSWORD ANALYZER
# ==========================================

def analyze_password(password):

    score = 0
    length = len(password)

    upper = any(c.isupper() for c in password)
    lower = any(c.islower() for c in password)
    digit = any(c.isdigit() for c in password)
    symbol = any(c in SPECIAL_CHARACTERS for c in password)

    repeated = bool(re.search(r"(.)\1{2,}", password))

    sequential = False

    sequences = [
        "1234567890",
        "abcdefghijklmnopqrstuvwxyz",
        "qwertyuiop",
        "asdfghjkl",
        "zxcvbnm"
    ]

    pwd = password.lower()

    for seq in sequences:
        for i in range(len(seq) - 3):
            if seq[i:i+4] in pwd:
                sequential = True
                break

    common = pwd in COMMON_PASSWORDS

    contains_common = any(
        word in pwd and len(word) >= 4
        for word in COMMON_PASSWORDS
    )

    # -----------------------
    # Score Calculation
    # -----------------------

    if length >= 16:
        score += 3
    elif length >= 12:
        score += 2
    elif length >= 8:
        score += 1

    if upper:
        score += 1

    if lower:
        score += 1

    if digit:
        score += 1

    if symbol:
        score += 1

    if not repeated:
        score += 1

    if not sequential:
        score += 1

    if not common:
        score += 1

    if not contains_common:
        score += 1

    score = min(score, 10)

    return {
        "password": password,
        "score": score,
        "length": length,
        "upper": upper,
        "lower": lower,
        "digit": digit,
        "symbol": symbol,
        "repeated": repeated,
        "sequential": sequential,
        "common": common,
        "contains_common": contains_common
    }



# ==========================================
# PASSWORD STRENGTH
# ==========================================

def password_strength(score):

    if score <= 2:
        return "VERY WEAK", "★☆☆☆☆", "#ff1744"

    elif score <= 4:
        return "WEAK", "★★☆☆☆", "#ff9100"

    elif score <= 6:
        return "MEDIUM", "★★★☆☆", "#ffd600"

    elif score <= 8:
        return "STRONG", "★★★★☆", "#00e676"

    else:
        return "VERY STRONG", "★★★★★", "#00e5ff"
    

# ==========================================
# ENTROPY
# ==========================================

def calculate_entropy(password):

    charset = 0

    if any(c.islower() for c in password):
        charset += 26

    if any(c.isupper() for c in password):
        charset += 26

    if any(c.isdigit() for c in password):
        charset += 10

    if any(c in SPECIAL_CHARACTERS for c in password):
        charset += len(SPECIAL_CHARACTERS)

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)

    return round(entropy, 2)

# ==========================================
# CRACK TIME
# ==========================================

def crack_time(entropy):

    if entropy < 28:
        return "Instantly"

    elif entropy < 36:
        return "Few Minutes"

    elif entropy < 50:
        return "Few Hours"

    elif entropy < 60:
        return "Several Days"

    elif entropy < 70:
        return "Several Months"

    elif entropy < 80:
        return "Several Years"

    elif entropy < 100:
        return "Thousands of Years"

    return "Millions of Years"
    

# ==========================================
# SAVE REPORT
# ==========================================

def save_report(result):

    strength, stars, color = password_strength(result["score"])

    entropy = calculate_entropy(result["password"])

    crack = crack_time(entropy)

    report = {

        "Date": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),

        "Password": result["password"],

        "Length": result["length"],

        "Uppercase": result["upper"],

        "Lowercase": result["lower"],

        "Numbers": result["digit"],

        "Symbols": result["symbol"],

        "Repeated": result["repeated"],

        "Sequential": result["sequential"],

        "Common Password": result["common"],

        "Contains Common Word": result["contains_common"],

        "Score": result["score"],

        "Strength": strength,

        "Stars": stars,

        "Entropy": entropy,

        "Crack Time": crack

    }

    try:

        history = pd.read_csv("history.csv")

    except FileNotFoundError:

        history = pd.DataFrame()

    history = pd.concat(
        [history, pd.DataFrame([report])],
        ignore_index=True
    )

    history.to_csv("history.csv", index=False)


# ==========================================
# LOAD HISTORY
# ==========================================

def load_history():

    try:

        return pd.read_csv("history.csv")

    except FileNotFoundError:

        return pd.DataFrame()
    

# ==========================================
# DASHBOARD METRICS
# ==========================================

def dashboard_metrics():

    history = load_history()

    if history.empty:

        return {

            "total": 0,

            "average_score": 0,

            "average_entropy": 0,

            "strong": 0,

            "weak": 0

        }

    return {

        "total": len(history),

        "average_score": round(history["Score"].mean(),2),

        "average_entropy": round(history["Entropy"].mean(),2),

        "strong": len(history[history["Score"]>=7]),

        "weak": len(history[history["Score"]<7])

    }


# ==========================================
# STRENGTH DISTRIBUTION
# ==========================================

def strength_distribution():

    history = load_history()

    if history.empty:

        return pd.DataFrame()

    return history["Strength"].value_counts().reset_index().rename(

        columns={

            "index":"Strength",

            "Strength":"Count"

        }

    )
