import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "reviews.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            summary TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")

def save_review(filename, summary):
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO reviews(filename, summary) VALUES (?, ?)", (filename, summary[:1000]))

def get_recent_reviews(limit=10):
    init_db()
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            "SELECT filename, summary, created_at FROM reviews ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
    return [{"filename": r[0], "summary": r[1], "created_at": r[2]} for r in rows]
