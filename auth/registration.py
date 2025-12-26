import sqlite3
from auth.password_utils import hash_password
from system_log.event_logger import log_event
from config.settings import DATABASE_PATH

def register_user(username: str, password: str, role: str = "USER"):
    """
    Registers a new user securely into the database.
    """
    if not username or not password:
        print("Username and password are required.")
        return

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    try:
        # 1. Hash the password before storing (Core Security)
        password_hash = hash_password(password)

        # 2. Insert user into the database
        cursor.execute("""
        INSERT INTO users (username, password_hash, role)
        VALUES (?, ?, ?)
        """, (username, password_hash, role))

        conn.commit()
        # 3. Log Success Event
        log_event(username, "USER_REGISTRATION", "SUCCESS")
        print("User registered successfully.")

    except sqlite3.IntegrityError:
        # This is caught if the username (UNIQUE field) already exists
        print("Username already exists.")
        conn.rollback()
        # 3. Log Failure Event
        log_event(username, "USER_REGISTRATION", "FAILED")

    finally:
        conn.close()