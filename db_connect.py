import sqlite3

def get_connection():
    """Return SQLite connection with foreign keys enabled."""
    conn = sqlite3.connect("DB/task_manager.db")
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn
