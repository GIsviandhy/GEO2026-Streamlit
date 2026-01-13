import sqlite3
from pathlib import Path

# Always point to the SAME database file
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "assignments.db"

conn = sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tailor TEXT,
            pieces INTEGER,
            deadline TEXT,
            salary INTEGER,
            status TEXT
        )
    """)
    conn.commit()

def add_assignment(tailor, pieces, deadline, salary):
    init_db()  # ensure table exists
    conn.execute(
        "INSERT INTO assignments VALUES (NULL, ?, ?, ?, ?, 'PENDING')",
        (tailor, pieces, deadline, salary)
    )
    conn.commit()

def update_status(id, status):
    init_db()
    conn.execute(
        "UPDATE assignments SET status=? WHERE id=?",
        (status, id)
    )
    conn.commit()

def fetch_all():
    init_db()
    return conn.execute("SELECT * FROM assignments").fetchall()
