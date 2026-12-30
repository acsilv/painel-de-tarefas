"""Persistência de tarefas em SQLite."""
import sqlite3
from contextlib import closing

from .domain import STATES, Task, validate, validate_priority


class Repository:
    def __init__(self, path: str):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL, description TEXT NOT NULL, state TEXT NOT NULL
            )""")
            # Atualiza bancos criados antes da inclusão de prioridade.
            columns = {row["name"] for row in db.execute("PRAGMA table_info(tasks)")}
            if "priority" not in columns:
                db.execute("ALTER TABLE tasks ADD COLUMN priority TEXT NOT NULL DEFAULT 'Normal'")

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

    def create(self, title, description, state, priority="Normal"):
        values = (*validate(title, description, state), validate_priority(priority))
        with closing(self.connect()) as db, db:
            cursor = db.execute("INSERT INTO tasks (title, description, state, priority) VALUES (?, ?, ?, ?)", values)
            return cursor.lastrowid

    def update(self, task_id, title, description, state, priority="Normal"):
        values = (*validate(title, description, state), validate_priority(priority))
        with closing(self.connect()) as db, db:
            return db.execute("UPDATE tasks SET title = ?, description = ?, state = ?, priority = ? WHERE id = ?", (*values, task_id)).rowcount > 0

    def move_state(self, task_id, state):
        if state not in STATES:
            raise ValueError("Estado inválido.")
        with closing(self.connect()) as db, db:
            return db.execute("UPDATE tasks SET state = ? WHERE id = ?", (state, task_id)).rowcount > 0

    def delete(self, task_id):
        with closing(self.connect()) as db, db:
            return db.execute("DELETE FROM tasks WHERE id = ?", (task_id,)).rowcount > 0
