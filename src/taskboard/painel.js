// A delegação de eventos preserva a confirmação após cada atualização.
document.addEventListener("submit", (evento) => {
    if (evento.target.matches(".excluir") && !confirm("Excluir esta tarefa?")) {
        evento.preventDefault();
    }
});

const quadro = document.querySelector("#quadro");
const aviso = document.querySelector("#sincronia");

if (quadro) {
    let anterior = null;
    async function atualizarQuadro(forcar = false) {
        const resposta = await fetch("/board", { cache: "no-store" });
        if (!resposta.ok) throw new Error();
        const html = await resposta.text();
        if (forcar || (html !== anterior && !quadro.contains(document.activeElement))) {
            quadro.innerHTML = html;
            anterior = html;
        }
    }

    async function moverTarefa(id, estado) {
        const resposta = await fetch(`/tasks/${encodeURIComponent(id)}/state`, {
            method: "POST",
            headers: { "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8" },
            body: new URLSearchParams({ state: estado }),
        });
        if (!resposta.ok) throw new Error();
        await atualizarQuadro(true);
    }

    async function atualizar() {
        try {
            await atualizarQuadro();
            aviso.textContent = "Atualização automática • 5 s";
        } catch {
            aviso.textContent = "Sem conexão. Tentando novamente…";
        } finally {
            setTimeout(atualizar, 5000);
        }
    }
    setTimeout(atualizar, 5000);

    document.addEventListener("dragstart", (evento) => {
        const cartao = evento.target.closest("#quadro article[data-task-id]");
        if (!cartao) return;
        evento.dataTransfer.setData("text/plain", cartao.dataset.taskId);
        evento.dataTransfer.effectAllowed = "move";
        cartao.classList.add("arrastando");
    });

    document.addEventListener("dragend", (evento) => {
        const cartao = evento.target.closest("#quadro article[data-task-id]");
        cartao?.classList.remove("arrastando");
        document.querySelectorAll("#quadro section.recebendo").forEach((coluna) => {
            coluna.classList.remove("recebendo");
        });
    });

    document.addEventListener("dragover", (evento) => {
        const coluna = evento.target.closest("#quadro section[data-state]");
        if (!coluna) return;
        evento.preventDefault();
        coluna.classList.add("recebendo");
    });

    document.addEventListener("dragleave", (evento) => {
        const coluna = evento.target.closest("#quadro section.recebendo");
        if (coluna && !coluna.contains(evento.relatedTarget)) {
            coluna.classList.remove("recebendo");
        }
    });

    document.addEventListener("drop", async (evento) => {
        const coluna = evento.target.closest("#quadro section[data-state]");
        if (!coluna) return;
        evento.preventDefault();
        coluna.classList.remove("recebendo");
        const id = evento.dataTransfer.getData("text/plain");
        if (!id) return;
        try {
            await moverTarefa(id, coluna.dataset.state);
            aviso.textContent = "Tarefa movida.";
        } catch {
            aviso.textContent = "Não foi possível mover a tarefa.";
        }
    });
}
