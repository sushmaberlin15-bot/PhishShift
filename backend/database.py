
import sqlite3
import json
from pathlib import Path
from datetime import datetime

# Database file will be created in the main PhishShift folder
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "phishshift.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL,
            status TEXT,
            prediction TEXT,
            risk TEXT,
            model_label TEXT,
            reasons TEXT,
            scanned_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_scan(message, result):
    connection = get_connection()

    reasons = result.get("reasons", [])

    connection.execute("""
        INSERT INTO scan_history
        (message, status, prediction, risk, model_label, reasons, scanned_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        message,
        result.get("status", "UNKNOWN"),
        result.get("prediction", ""),
        result.get("risk", "Unknown"),
        result.get("model_label", ""),
        json.dumps(reasons),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_scan_history(limit=100):
    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM scan_history
        ORDER BY id DESC
        LIMIT ?
    """, (limit,)).fetchall()

    connection.close()

    history = []

    for row in rows:
        item = dict(row)
        item["reasons"] = json.loads(item["reasons"] or "[]")
        history.append(item)

    return history


def get_dashboard_stats():
    connection = get_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM scan_history"
    ).fetchone()[0]

    phishing = connection.execute(
        "SELECT COUNT(*) FROM scan_history WHERE status = 'PHISHING'"
    ).fetchone()[0]

    legitimate = connection.execute(
        "SELECT COUNT(*) FROM scan_history WHERE status = 'LEGITIMATE'"
    ).fetchone()[0]

    manual_review = connection.execute(
        "SELECT COUNT(*) FROM scan_history WHERE status = 'MANUAL_REVIEW'"
    ).fetchone()[0]

    connection.close()

    return {
        "total_scanned": total,
        "phishing_detected": phishing,
        "legitimate_messages": legitimate,
        "manual_reviews": manual_review
    }
