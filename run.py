"""Inicia o servidor local."""
import os
import sys
from pathlib import Path
from wsgiref.simple_server import make_server

sys.path.insert(0, str(Path(__file__).parent / "src"))
from taskboard.repository import Repository
from taskboard.web import Application

if __name__ == "__main__":
    repo = Repository(os.environ.get("PAINEL_DB", "tarefas.sqlite3"))
    port = int(os.environ.get("PORT", "8000"))
    with make_server("127.0.0.1", port, Application(repo)) as server:
        print(f"Painel de Tarefas em http://127.0.0.1:{port}")
        server.serve_forever()
