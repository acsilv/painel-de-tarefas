"""Interface HTTP local para o painel de tarefas."""
from html import escape

from .domain import STATES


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


class Application:
    def __init__(self, repository):
        self.repo = repository

    def board(self):
        tasks = self.repo.list()
        columns = []
        for state in STATES:
            cards = "".join(f"<article><h3>{escape(t.title)}</h3><p>{escape(t.description)}</p></article>"
                            for t in tasks if t.state == state)
            columns.append(f"<section><h2>{escape(state)}</h2>{cards or '<p>Sem tarefas.</p>'}</section>")
        return layout("<h1>Painel de tarefas</h1><div class='board'>" + "".join(columns) + "</div>")

    def __call__(self, environ, start_response):
        if environ["REQUEST_METHOD"] == "GET" and environ["PATH_INFO"] == "/":
            body, status = self.board(), "200 OK"
        else:
            body, status = layout("<h1>Página não encontrada</h1>"), "404 Not Found"
        data = body.encode("utf-8")
        start_response(status, [("Content-Type", "text/html; charset=utf-8"), ("Content-Length", str(len(data)))])
        return [data]
