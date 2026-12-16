
import re
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

vectorizer = joblib.load(MODEL_DIR / "tfidf_vectorizer.pkl")
model = joblib.load(MODEL_DIR / "linear_svm.pkl")

SUSPICIOUS_PHRASES = [
    "verify your account",
    "urgent action required",
    "unusual sign in",
    "account suspended",
    "claim your reward",
    "payment confirmation",
    "password expired",
    "immediate verification"
]


def normalize_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def rule_based_scan(message):
    original_text = message.lower()
    normalized_text = normalize_text(message)

    matched_rules = []

    for phrase in SUSPICIOUS_PHRASES:
        if phrase in normalized_text:
            matched_rules.append(
                f"Suspicious phrase detected: {phrase}"
            )

    if re.search(r"https?://|www\.", original_text):
        matched_rules.append("URL reference detected")

    return matched_rules


def scan_message(message):

    if not message or not message.strip():
        return {
            "status": "INVALID",
            "prediction": "No message provided",
            "risk": "Unknown",
            "reasons": []
        }

    rules = rule_based_scan(message)

    features = vectorizer.transform([message])
    prediction = model.predict(features)[0]
    score = float(model.decision_function(features)[0])

    # Count suspicious indicators
    suspicious_count = len(rules)

    # Decision logic
    if prediction == "Phishing":
        status = "PHISHING"
        risk = "High"
        result = "Potential phishing message"

    elif suspicious_count >= 2:
        status = "PHISHING"
        risk = "High"
        result = "Multiple suspicious indicators detected"

    elif abs(score) < 0.35 or suspicious_count == 1:
        status = "MANUAL_REVIEW"
        risk = "Uncertain"
        result = "Manual review recommended"

    else:
        status = "LEGITIMATE"
        risk = "Low"
        result = "No phishing indicators detected by this model"

    return {
        "status": status,
        "prediction": result,
        "risk": risk,
        "model_label": prediction,
        "decision_score": round(score, 4),
        "rules_detected": rules,
        "reasons": rules if rules else [
            "No configured rule-based indicators detected"
        ]
    }
