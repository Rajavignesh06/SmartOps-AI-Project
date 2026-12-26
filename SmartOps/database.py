import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).parent / "data" / "smartops.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                cpu REAL NOT NULL,
                ram REAL NOT NULL,
                disk REAL NOT NULL,
                network_sent INTEGER NOT NULL,
                network_received INTEGER NOT NULL,
                status TEXT NOT NULL,
                reasons TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                severity TEXT NOT NULL,
                message TEXT NOT NULL
            )
        """)

def save_metrics(timestamp, metrics, detection):
    reasons = "; ".join(detection["reasons"])
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO metrics
            (timestamp, cpu, ram, disk, network_sent, network_received, status, reasons)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            timestamp, metrics["cpu"], metrics["ram"], metrics["disk"],
            metrics["network_sent"], metrics["network_received"],
            detection["status"], reasons
        ))
        if detection["is_anomaly"]:
            conn.execute(
                "INSERT INTO alerts (timestamp, severity, message) VALUES (?, ?, ?)",
                (timestamp, "WARNING", reasons)
            )

def get_metrics(limit=500):
    with get_connection() as conn:
        return pd.read_sql_query(
            "SELECT * FROM metrics ORDER BY id DESC LIMIT ?",
            conn, params=(int(limit),)
        ).sort_values("id")

def get_alerts(limit=200):
    with get_connection() as conn:
        return pd.read_sql_query(
            "SELECT * FROM alerts ORDER BY id DESC LIMIT ?",
            conn, params=(int(limit),)
        )

def clear_data():
    with get_connection() as conn:
        conn.execute("DELETE FROM metrics")
        conn.execute("DELETE FROM alerts")
