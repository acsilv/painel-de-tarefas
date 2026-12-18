"""Testes da mudança de escopo."""
from contextlib import closing
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from taskboard.repository import Repository


class PriorityTests(unittest.TestCase):
    def test_priority_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            repo = Repository(str(Path(folder) / "db.sqlite3"))
            task_id = repo.create("Rota", "", "A fazer", "Crítica")
            self.assertEqual(repo.get(task_id).priority, "Crítica")
            self.assertTrue(repo.update(task_id, "Rota", "", "Concluído", "Alta"))
            self.assertEqual(repo.get(task_id).priority, "Alta")
            with self.assertRaises(ValueError):
                repo.create("Rota", "", "A fazer", "Inválida")

    def test_legacy_database(self):
        with tempfile.TemporaryDirectory() as folder:
            path = str(Path(folder) / "db.sqlite3")
            with closing(sqlite3.connect(path)) as db, db:
                db.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, description TEXT NOT NULL, state TEXT NOT NULL)")
                db.execute("INSERT INTO tasks (title, description, state) VALUES ('Rota', '', 'A fazer')")
            self.assertEqual(Repository(path).get(1).priority, "Normal")
