"""Apresentação do fluxo de trabalho em HTML."""
from html import escape
from pathlib import Path

from .domain import PRIORITIES, STATES, Task

PASTA = Path(__file__).parent
ESTILO = (PASTA / "estilo.css").read_text(encoding="utf-8")
SCRIPT = (PASTA / "painel.js").read_text(encoding="utf-8")


def layout(content: str) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Painel de Tarefas | Operação logística</title>
    <style>{ESTILO}</style>
</head>
<body>
    <header><div><strong>Painel de Tarefas</strong> Operação logística</div></header>
    <main>{content}</main>
    <script>{SCRIPT}</script>
</body>
</html>"""


def opcoes(valores, atual):
    return "".join(
        f'<option{" selected" if valor == atual else ""}>{escape(valor)}</option>'
        for valor in valores
    )


def form(task: Task | None = None) -> str:
    titulo = escape(task.title) if task else ""
    descricao = escape(task.description) if task else ""
    estado = task.state if task else STATES[0]
    prioridade = task.priority if task else PRIORITIES[0]
    destino = f"/tasks/{task.id}" if task else "/tasks"
    botao = "Atualizar tarefa" if task else "Salvar tarefa"
    return f"""<form class="editor" method="post" action="{destino}">
        <label>Título
            <input name="title" required maxlength="120" value="{titulo}"
                   placeholder="Ex. Conferir carga">
        </label>
        <label>Descrição
            <textarea name="description" rows="1" maxlength="1000"
                      placeholder="Detalhes da operação">{descricao}</textarea>
        </label>
        <label>Estado<select name="state">{opcoes(STATES, estado)}</select></label>
        <label>Prioridade<select name="priority">{opcoes(PRIORITIES, prioridade)}</select></label>
        <button type="submit">{botao}</button>
    </form>"""


def cartao(tarefa: Task) -> str:
    return f"""<article draggable="true" data-task-id="{tarefa.id}">
        <div class="linha">
            <span class="nivel" data-nivel="{escape(tarefa.priority)}">{escape(tarefa.priority)}</span>
            <small>#{tarefa.id:03}</small>
        </div>
        <h3>{escape(tarefa.title)}</h3>
        <p>{escape(tarefa.description)}</p>
        <form class="mover" method="post" action="/tasks/{tarefa.id}/state">
            <label>Etapa
                <select name="state" aria-label="Etapa de {escape(tarefa.title)}">
                    {opcoes(STATES, tarefa.state)}
                </select>
            </label>
            <button type="submit">Mover</button>
        </form>
        <details class="edicao">
            <summary>Editar dados</summary>
            {form(tarefa)}
        </details>
        <form class="excluir" method="post" action="/tasks/{tarefa.id}/delete">
            <button type="submit">Excluir</button>
        </form>
    </article>"""


def resumo(tarefas: list[Task]) -> str:
    total = len(tarefas)
    concluidas = sum(t.state == "Concluído" for t in tarefas)
    urgentes = sum(t.state != "Concluído" and t.priority == "Crítica" for t in tarefas)
    percentual = round(100 * concluidas / total) if total else 0
    return f"""<div class="resumo">
        <span>Concluídas <b>{concluidas} de {total}</b></span>
        <progress value="{percentual}" max="100" aria-label="Conclusão"></progress>
        <b>{percentual}%</b>
        <span>Críticas em aberto <b>{urgentes}</b></span>
    </div>"""


def painel(tarefas: list[Task]) -> str:
    colunas = []
    for estado in STATES:
        grupo = [t for t in tarefas if t.state == estado]
        # A ordenação estável mantém os cadastros mais recentes primeiro nos empates.
        grupo.sort(key=lambda t: PRIORITIES.index(t.priority), reverse=True)
        itens = "".join(cartao(t) for t in grupo)
        colunas.append(f"""<section data-state="{escape(estado)}">
            <h2>{escape(estado)} <span>{len(grupo)}</span></h2>
            {itens or '<p class="vazio">Sem tarefas.</p>'}
        </section>""")
    return resumo(tarefas) + '<div class="colunas">' + "".join(colunas) + "</div>"
