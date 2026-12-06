"""SQLite history to avoid repeated topics."""
import sqlite3
from pathlib import Path


class Memory:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.path) as db:
            db.execute("CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY, topic TEXT NOT NULL, folder TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")

    def record(self, topic, folder):
        with sqlite3.connect(self.path) as db:
            db.execute("INSERT INTO runs(topic, folder) VALUES (?, ?)", (topic, folder))

    def recent_topics(self, limit=20):
        with sqlite3.connect(self.path) as db:
            rows = db.execute("SELECT topic FROM runs ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [row[0] for row in rows]
