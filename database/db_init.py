import sqlite3
import os # NEW: Import os for file operations
# Imports the path to the database file from the settings file
from config.settings import DATABASE_PATH 

def initialize_database():
    
    print("Attempting to initialize database...")

    # --- FIX ADDED HERE: Delete the old file ---
    if os.path.exists(DATABASE_PATH):
        try:
            os.remove(DATABASE_PATH)
            print(f"Old database file removed: {DATABASE_PATH}")
        except PermissionError:
            print("ERROR: Could not remove old database file. Is the file currently open by another program?")
            # If we can't remove it, proceed and let the user deal with the errors, but warn them.


    # Connects to the database file (creates database.db if it doesn't exist)
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Create users table with security fields
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL,
        failed_attempts INTEGER DEFAULT 0,
        account_locked INTEGER DEFAULT 0
    )
    """)

    # Create logs table for audit trail
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT NOT NULL,
        username TEXT,
        event TEXT NOT NULL,
        status TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    initialize_database()
    print("Database initialized successfully.")