"""Interface HTTP local para o painel de tarefas."""
from html import escape
from urllib.parse import parse_qs

from .domain import PRIORITIES, STATES


def layout(content):
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>TaskFlow</title><style>
    * {{box-sizing:border-box}} body {{font:16px system-ui,sans-serif;background:#f1f5f9;color:#17283b;margin:0}}
    main {{max-width:1100px;margin:auto;padding:28px}} header {{background:#15354b;color:white;padding:20px 28px}}
    h1,h2,h3 {{margin:0 0 12px}} .board {{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:24px}}
    section,article,form.editor {{background:white;border-radius:10px;padding:16px}}
    article {{border:1px solid #d9e2ea;margin:10px 0;overflow-wrap:anywhere}}
    input,textarea,select,button {{font:inherit;padding:9px;border:1px solid #9aabb9;border-radius:6px}}
    button {{background:#176c78;color:white;cursor:pointer}} a {{color:#176c78}} label {{display:block;margin:8px 0}}
    @media(max-width:700px) {{.board {{grid-template-columns:1fr}}}}
    </style></head><body><header><strong>TaskFlow</strong> · Gestão de tarefas</header>
    <main>{content}</main></body></html>"""


def options(values, selected):
    return "".join(f'<option value="{escape(v)}"{" selected" if v == selected else ""}>{escape(v)}</option>' for v in values)


def form(task=None):
    title = escape(task.title) if task else ""
    description = escape(task.description) if task else ""
    state = task.state if task else STATES[0]
    priority = task.priority if task else PRIORITIES[0]
    action = f"/tasks/{task.id}" if task else "/tasks"
    return f"""<form class="editor" method="post" action="{action}">
    <label>Título <input name="title" required maxlength="120" value="{title}"></label>
    <label>Descrição <textarea name="description" maxlength="1000">{description}</textarea></label>
    <label>Estado <select name="state">{options(STATES, state)}</select></label>
    <label>Prioridade <select name="priority">{options(PRIORITIES, priority)}</select></label>
    <button type="submit">Salvar tarefa</button></form>"""


class Application:
    def __init__(self, repository):
        self.repo = repository

    def board_fragment(self):
        tasks = self.repo.list()
        columns = []
        for state in STATES:
            cards = "".join(
                f"<article><h3>{escape(t.title)}</h3><p>{escape(t.description)}</p><p>Prioridade: {escape(t.priority)}</p>"
                f"<a href='/tasks/{t.id}/edit'>Editar</a> "
                f"<form method='post' action='/tasks/{t.id}/delete'>"
                "<button type='submit'>Excluir</button></form></article>"
                for t in tasks if t.state == state
            )
            columns.append(f"<section><h2>{escape(state)}</h2>{cards or '<p>Sem tarefas.</p>'}</section>")
        return "".join(columns)

    def board(self):
        # Atualiza somente os cartões para preservar o formulário em edição.
        script = """<script>
        let previous = null;
        async function refreshBoard() {
          try {
            const response = await fetch('/board', {cache: 'no-store'});
            if (!response.ok) return;
            const html = await response.text();
            if (html !== previous) {
              document.querySelector('.board').innerHTML = html;
              previous = html;
            }
          } catch (_) { /* A próxima consulta tenta novamente. */ }
        }
        setInterval(refreshBoard, 5000);
        </script>"""
        return layout("<h1>Painel de tarefas</h1>" + form() + "<div class='board'>"
                      + self.board_fragment() + "</div>" + script)

    def __call__(self, environ, start_response):
        import re
        method, path = environ["REQUEST_METHOD"], environ["PATH_INFO"]
        status, body = "404 Not Found", layout("<h1>Página não encontrada</h1>")
        headers = [("Content-Type", "text/html; charset=utf-8")]
        edit = re.fullmatch(r"/tasks/(\d+)/edit", path)
        item = re.fullmatch(r"/tasks/(\d+)", path)
        delete = re.fullmatch(r"/tasks/(\d+)/delete", path)
        if method == "GET" and path == "/":
            status, body = "200 OK", self.board()
        elif method == "GET" and path == "/board":
            status, body = "200 OK", self.board_fragment()
            headers.append(("Cache-Control", "no-store"))
        elif method == "GET" and edit:
            task = self.repo.get(int(edit[1]))
            if task:
                status, body = "200 OK", layout("<h1>Editar tarefa</h1>" + form(task) + "<p><a href='/'>Voltar</a></p>")
        elif method == "POST" and (path == "/tasks" or item or delete):
            try:
                if delete:
                    if not self.repo.delete(int(delete[1])):
                        raise LookupError("Tarefa não encontrada.")
                else:
                    size = int(environ.get("CONTENT_LENGTH") or 0)
                    if size < 0 or size > 8192:
                        raise ValueError("Formulário muito grande.")
                    data = parse_qs(environ["wsgi.input"].read(size).decode("utf-8"), keep_blank_values=True)
                    values = (data.get("title", [""])[0], data.get("description", [""])[0], data.get("state", [""])[0], data.get("priority", ["Normal"])[0])
                    if item:
                        if not self.repo.update(int(item[1]), *values):
                            raise LookupError("Tarefa não encontrada.")
                    else:
                        self.repo.create(*values)
                start_response("303 See Other", [("Location", "/")])
                return [b""]
            except (ValueError, UnicodeError, LookupError) as exc:
                status = "404 Not Found" if isinstance(exc, LookupError) else "400 Bad Request"
                body = layout(f"<h1>Não foi possível concluir</h1><p>{escape(str(exc))}</p><a href='/'>Voltar</a>")
        data = body.encode("utf-8")
        start_response(status, headers + [("Content-Length", str(len(data)))])
        return [data]
