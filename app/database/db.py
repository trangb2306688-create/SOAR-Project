
import sqlite3
import os
from datetime import datetime


DATABASE_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "soar.db"
)


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Threat alerts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS threat_alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT NOT NULL,
            event_type TEXT NOT NULL,
            failed_attempts INTEGER,
            severity TEXT,
            status TEXT,
            created_at TEXT
        )
    """)

    # Audit logs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT,
            action TEXT,
            result TEXT,
            timestamp TEXT
        )
    """)

    # Simulated blocked IPs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blocked_ips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip_address TEXT UNIQUE NOT NULL,
            reason TEXT,
            blocked_at TEXT
        )
    """)

    # Processed log files table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS processed_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_hash TEXT UNIQUE NOT NULL,
            file_path TEXT,
            processed_at TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialized successfully.")

def is_log_processed(file_hash):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT 1 FROM processed_logs WHERE file_hash = ?",
        (file_hash,)
    )

    result = cursor.fetchone()
    connection.close()

    return result is not None


def save_processed_log(file_hash, file_path):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO processed_logs
        (file_hash, file_path, processed_at)
        VALUES (?, ?, ?)
    """, (
        file_hash,
        file_path,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()

def save_alert(alert):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO threat_alerts
        (source_ip, event_type, failed_attempts,
         severity, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        alert["source_ip"],
        alert["event_type"],
        alert["failed_attempts"],
        alert["severity"],
        alert["status"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def save_audit_log(ip_address, action, result):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO audit_logs
        (source_ip, action, result, timestamp)
        VALUES (?, ?, ?, ?)
    """, (
        ip_address,
        action,
        result,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def save_blocked_ip(ip_address, reason):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO blocked_ips
        (ip_address, reason, blocked_at)
        VALUES (?, ?, ?)
    """, (
        ip_address,
        reason,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


if __name__ == "__main__":
    initialize_database()
