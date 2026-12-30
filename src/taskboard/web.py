"""Interface HTTP local para o painel de tarefas."""
import re
from html import escape
from urllib.parse import parse_qs

from .painel import form, layout, painel
from .repository import Repository


def ler_formulario(environ):
    """Limita o corpo recebido e preserva campos vazios para validação."""
    tamanho = int(environ.get("CONTENT_LENGTH") or 0)
    if not 0 <= tamanho <= 16384:
        raise ValueError("Formulário muito grande.")
    corpo = environ["wsgi.input"].read(tamanho).decode("utf-8")
    dados = parse_qs(corpo, keep_blank_values=True)
    return (
        dados.get("title", [""])[0],
        dados.get("description", [""])[0],
        dados.get("state", [""])[0],
        dados.get("priority", ["Normal"])[0],
    )


def ler_estado(environ):
    """Lê apenas a nova coluna escolhida para um cartão do Kanban."""
    tamanho = int(environ.get("CONTENT_LENGTH") or 0)
    if not 0 <= tamanho <= 16384:
        raise ValueError("Formulário muito grande.")
    corpo = environ["wsgi.input"].read(tamanho).decode("utf-8")
    return parse_qs(corpo, keep_blank_values=True).get("state", [""])[0]


class Application:
    def __init__(self, repository: Repository):
        self.repo = repository

    def board_fragment(self):
        return painel(self.repo.list())

    def board(self):
        # O formulário fica fora do trecho atualizado periodicamente.
        return layout(f"""<div class="linha">
            <h1>Quadro da operação</h1>
            <span id="sincronia" role="status">Atualização automática • 5 s</span>
            </div>{form()}<div id="quadro">{self.board_fragment()}</div>""")

    def __call__(self, environ, start_response):

        method, path = environ["REQUEST_METHOD"], environ["PATH_INFO"]
        status, body = "404 Not Found", layout("<h1>Página não encontrada</h1>")
        headers = [("Content-Type", "text/html; charset=utf-8")]
        edit = re.fullmatch(r"/tasks/([0-9]{1,18})/edit", path)
        item = re.fullmatch(r"/tasks/([0-9]{1,18})", path)
        move = re.fullmatch(r"/tasks/([0-9]{1,18})/state", path)
        delete = re.fullmatch(r"/tasks/([0-9]{1,18})/delete", path)
        if method == "GET" and path == "/":
            status, body = "200 OK", self.board()
        elif method == "GET" and path == "/board":
            status, body = "200 OK", self.board_fragment()
            headers.append(("Cache-Control", "no-store"))
        elif method == "GET" and edit:
            task = self.repo.get(int(edit[1]))
            if task:
                status, body = "200 OK", layout("<h1>Editar tarefa</h1>" + form(task) + "<p><a href='/'>Voltar</a></p>")
        elif method == "POST" and (path == "/tasks" or item or move or delete):
            try:
                if delete:
                    if not self.repo.delete(int(delete[1])):
                        raise LookupError("Tarefa não encontrada.")
                elif move:
                    if not self.repo.move_state(int(move[1]), ler_estado(environ)):
                        raise LookupError("Tarefa não encontrada.")
                else:
                    values = ler_formulario(environ)
                    if item:
                        if not self.repo.update(int(item[1]), *values):
                            raise LookupError("Tarefa não encontrada.")
                    else:
                        self.repo.create(*values)
                start_response("303 See Other", [("Location", "/")])
                return [b""]
            except (ValueError, LookupError) as exc:
                status = "404 Not Found" if isinstance(exc, LookupError) else "400 Bad Request"
                body = layout(f"<h1>Não foi possível concluir</h1><p>{escape(str(exc))}</p><a href='/'>Voltar</a>")
        data = body.encode("utf-8")
        start_response(status, headers + [("Content-Length", str(len(data)))])
        return [data]
