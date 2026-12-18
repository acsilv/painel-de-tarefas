"""Testes HTTP da aplicação WSGI."""
import io
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlencode
from wsgiref.util import setup_testing_defaults

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from taskboard.repository import Repository
from taskboard.web import Application


class WebTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Repository(str(Path(temp.name) / "web.sqlite3"))
        self.app = Application(self.repo)

    def request(self, method, path, fields=None):
        env = {}
        setup_testing_defaults(env)
        payload = urlencode(fields or {}).encode()
        env.update(REQUEST_METHOD=method, PATH_INFO=path, CONTENT_LENGTH=str(len(payload)))
        env["wsgi.input"] = io.BytesIO(payload)
        response = {}
        def start(status, headers):
            response.update(status=status, headers=dict(headers))
        body = b"".join(self.app(env, start)).decode()
        return response, body

    def test_task_lifecycle(self):
        fields = dict(title="Rota <A>", description="Carga", state="A fazer", priority="Crítica")
        response, _ = self.request("POST", "/tasks", fields)
        self.assertTrue(response["status"].startswith("303"))
        _, board = self.request("GET", "/")
        self.assertIn("Rota &lt;A&gt;", board)
        self.assertIn("Crítica", board)
        response, _ = self.request("GET", "/tasks/1/edit")
        self.assertTrue(response["status"].startswith("200"))
        fields["state"] = "Concluído"
        response, _ = self.request("POST", "/tasks/1", fields)
        self.assertTrue(response["status"].startswith("303"))
        response, _ = self.request("POST", "/tasks/1/delete")
        self.assertTrue(response["status"].startswith("303"))
        self.assertIsNone(self.repo.get(1))

    def test_invalid_form(self):
        response, _ = self.request("POST", "/tasks", dict(title="", state="A fazer"))
        self.assertTrue(response["status"].startswith("400"))

    def test_board_fragment(self):
        self.repo.create("Carga", "", "A fazer")
        response, fragment = self.request("GET", "/board")
        self.assertEqual(response["headers"]["Cache-Control"], "no-store")
        self.assertIn("Carga", fragment)
        self.assertNotIn("<!doctype", fragment)
