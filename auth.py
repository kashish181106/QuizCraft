
import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash, check_password_hash


DB_PATH = Path(__file__).parent / "users.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE COLLATE NOCASE,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def register_user(username, email, password):
    from datetime import datetime

    password_hash = generate_password_hash(password)

    try:
        with get_connection() as connection:
            connection.execute("""
                INSERT INTO users
                (username, email, password_hash, created_at)
                VALUES (?, ?, ?, ?)
            """, (
                username.strip(),
                email.strip().lower(),
                password_hash,
                datetime.now().isoformat(timespec="seconds")
            ))

        return True

    except sqlite3.IntegrityError:
        return False


def authenticate_user(email, password):
    with get_connection() as connection:
        user = connection.execute("""
            SELECT * FROM users
            WHERE email = ?
        """, (email.strip().lower(),)).fetchone()

    if user and check_password_hash(user["password_hash"], password):
        return user

    return None
