"""Persistência de tarefas em SQLite."""
import sqlite3
from contextlib import closing

from .domain import Task, validate


class Repository:
    def __init__(self, path: str):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL, description TEXT NOT NULL, state TEXT NOT NULL
            )""")

    def connect(self):
        db = sqlite3.connect(self.path)
        db.row_factory = sqlite3.Row
        return db

    def list(self):
        with closing(self.connect()) as db:
            return [Task(**dict(row)) for row in db.execute("SELECT * FROM tasks ORDER BY id DESC")]

    def get(self, task_id):
        with closing(self.connect()) as db:
            row = db.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
            return Task(**dict(row)) if row else None

    def create(self, title, description, state):
        values = validate(title, description, state)
        with closing(self.connect()) as db, db:
            cursor = db.execute("INSERT INTO tasks (title, description, state) VALUES (?, ?, ?)", values)
            return cursor.lastrowid

    def update(self, task_id, title, description, state):
        values = validate(title, description, state)
        with closing(self.connect()) as db, db:
            return db.execute("UPDATE tasks SET title = ?, description = ?, state = ? WHERE id = ?", (*values, task_id)).rowcount > 0

    def delete(self, task_id):
        with closing(self.connect()) as db, db:
            return db.execute("DELETE FROM tasks WHERE id = ?", (task_id,)).rowcount > 0
