import os
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = os.path.join(BASE_DIR, "vuln_lab.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT,
            password TEXT,
            role TEXT DEFAULT 'user',
            secret_note TEXT
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            title TEXT,
            content TEXT
        )
        """
    )

    # Intentionally weak sample data with plain-text passwords.
    cur.execute("SELECT COUNT(*) AS total FROM users")
    total = cur.fetchone()["total"]
    if total == 0:
        cur.execute(
            """
            INSERT INTO users (username, email, password, role, secret_note)
            VALUES
            ('admin', 'admin@local.test', 'admin123', 'admin', 'Admin internal note'),
            ('alice', 'alice@local.test', 'alice123', 'user', 'Alice private note'),
            ('bob', 'bob@local.test', 'bob123', 'user', 'Bob private note')
            """
        )
      
    conn.commit()
    conn.close()
