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
    async function atualizar() {
        try {
            const resposta = await fetch("/board", { cache: "no-store" });
            if (!resposta.ok) throw new Error();
            const html = await resposta.text();
            if (html !== anterior && !quadro.contains(document.activeElement)) {
                quadro.innerHTML = html;
                anterior = html;
            }
            aviso.textContent = "Atualização automática • 5 s";
        } catch {
            aviso.textContent = "Sem conexão. Tentando novamente…";
        } finally {
            setTimeout(atualizar, 5000);
        }
    }
    setTimeout(atualizar, 5000);
}
