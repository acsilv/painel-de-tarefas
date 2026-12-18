"""Testes das regras e da persistência."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from taskboard.domain import validate
from taskboard.repository import Repository


class TaskTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.repo = Repository(str(Path(self.temp.name) / "test.sqlite3"))

    def test_validate_trims(self):
        self.assertEqual(validate("  Entrega  ", "  Caixa ", "A fazer"), ("Entrega", "Caixa", "A fazer"))

    def test_empty_title_rejected(self):
        with self.assertRaises(ValueError):
            validate("  ", "", "A fazer")

    def test_invalid_state_rejected(self):
        with self.assertRaises(ValueError):
            validate("Entrega", "", "Outro")

    def test_crud(self):
        task_id = self.repo.create("Entrega", "Rota", "A fazer")
        self.assertEqual(self.repo.get(task_id).title, "Entrega")
        self.assertTrue(self.repo.update(task_id, "Entrega 2", "Rota", "Em progresso"))
        self.assertEqual(self.repo.list()[0].state, "Em progresso")
        self.assertTrue(self.repo.delete(task_id))
        self.assertIsNone(self.repo.get(task_id))

    def test_missing_task(self):
        self.assertFalse(self.repo.delete(999))
        self.assertFalse(self.repo.update(999, "Entrega", "", "A fazer"))
