import sqlite3
from auth.password_utils import verify_password
from system_log.event_logger import log_event
from config.settings import DATABASE_PATH, MAX_LOGIN_ATTEMPTS

def login_user(username: str, password: str):
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # 1. Retrieve user data, including security state fields
    cursor.execute("""
    SELECT password_hash, failed_attempts, account_locked, role
    FROM users
    WHERE username = ?
    """, (username,))

    user = cursor.fetchone()

    # Handle non-existent user
    if not user:
        print("Invalid username or password.")
        log_event(username, "LOGIN_ATTEMPT", "FAILED")
        conn.close()
        return None

    password_hash, failed_attempts, account_locked, role = user

    # 2. Check for locked status first (Deny Access)
    if account_locked:
        print("Account is locked. Contact admin.")
        log_event(username, "LOGIN_ATTEMPT", "ACCOUNT_LOCKED")
        conn.close()
        return None

    # 3. Verify Password
    if verify_password(password, password_hash):
        # Login Success: Reset failed attempts
        cursor.execute("""
        UPDATE users
        SET failed_attempts = 0
        WHERE username = ?
        """, (username,))

        conn.commit()
        log_event(username, "LOGIN_ATTEMPT", "SUCCESS")
        print("Login successful.")
        conn.close()
        return role

    else:
        # Login Failure: Increment failed attempts and check for lockout
        failed_attempts += 1

        if failed_attempts >= MAX_LOGIN_ATTEMPTS:
            # Lockout logic
            cursor.execute("""
            UPDATE users
            SET failed_attempts = ?, account_locked = 1
            WHERE username = ?
            """, (failed_attempts, username))
            # Commit/Close database lock BEFORE logging
            conn.commit()
            conn.close()

            log_event(username, "ACCOUNT_LOCKOUT", "LOCKED")
            print("Account locked due to too many failed attempts.")

        else:
            # Standard failure logic
            cursor.execute("""
            UPDATE users
            SET failed_attempts = ?
            WHERE username = ?
            """, (failed_attempts, username))

            #  Commit/Close database lock BEFORE logging
            conn.commit()
            conn.close()

            log_event(username, "LOGIN_ATTEMPT", "FAILED")
            print("Invalid username or password.")

        
        return None
    # auth/login.py

def unlock_user(username: str) -> bool:
    """Unlocks a locked user account and resets failed attempts."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT username FROM users WHERE username = ?", (username,))
    if not cursor.fetchone():
        conn.close()
        return False

    cursor.execute("""
    UPDATE users
    SET account_locked = 0, failed_attempts = 0
    WHERE username = ?
    """, (username,))

    conn.commit()
    conn.close()

    log_event(username, "ACCOUNT_RESET", "SUCCESS")
    print(f"Account '{username}' has been successfully unlocked and reset.")
    return True