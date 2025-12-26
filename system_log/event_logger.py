import sqlite3
from datetime import datetime
from config.settings import DATABASE_PATH

def log_event(username: str, event: str, status: str):
    """
    Records a security event (e.g., login attempt, registration) into the logs table.
    """
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Use UTC time for standard auditing
    timestamp = datetime.utcnow().isoformat()

    cursor.execute("""
    INSERT INTO logs (timestamp, username, event, status)
    VALUES (?, ?, ?, ?)
    """, (timestamp, username, event, status))

    conn.commit()
    conn.close()

def view_logs():
    """Fetches all logs for administrative viewing."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT timestamp, username, event, status
    FROM logs
    ORDER BY id DESC
    """)

    logs = cursor.fetchall()
    conn.close()

    return logs