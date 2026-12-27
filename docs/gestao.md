# Kanban do Painel de Tarefas

[Quadro detalhado no GitHub Projects](https://github.com/users/acsilv/projects/1/views/3) · [Visão simples](https://github.com/users/acsilv/projects/1/views/2) · [Código e instruções](../README.md)

O quadro acompanha o desenvolvimento do sistema. Para consultar a mudança solicitada pela equipe de logística, veja o [cartão 11](#cartao-11). Os critérios estão reproduzidos aqui para leitura sem login.

## Fluxo de trabalho

| Coluna | Regra para avançar | Cartões nesta revisão |
| --- | --- | --- |
| A Fazer | Definir o resultado esperado, confirmar dependências e reservar capacidade. | 14 e 15 |
| Em Progresso | Trabalhar em até dois itens por vez. Conferir os critérios e registrar a evidência. | 13 |
| Concluído | Manter a evidência da revisão e, para mudanças no código, verificar o resultado dos testes. | 01 a 12 |

O limite de dois itens em andamento é um acordo de trabalho. A equipe controla esse limite ao iniciar uma nova tarefa. Na simulação, a prioridade da coleta entrou antes dos filtros e da exportação. Os cartões foram organizados a partir do histórico local.

## Como ler os cartões

A **área** identifica o tipo de trabalho. A **prioridade** indica a importância para o desenvolvimento. No produto, as prioridades Normal, Alta e Crítica orientam o atendimento de coletas.

| Cartão | Área | Prioridade | Situação |
| --- | --- | --- | --- |
| [01 · Estruturar o repositório](#cartao-1) | Estrutura | Média | Concluído |
| [02 · Validar o modelo de tarefa](#cartao-2) | Estrutura | Alta | Concluído |
| [03 · Persistir tarefas em SQLite](#cartao-3) | Estrutura | Alta | Concluído |
| [04 · Exibir painel e atualizar os cartões](#cartao-4) | Operação | Média | Concluído |
| [05 · Cadastrar tarefas pelo navegador](#cartao-5) | Operação | Alta | Concluído |
| [06 · Editar tarefa e alterar estado](#cartao-6) | Operação | Alta | Concluído |
| [07 · Excluir tarefa com confirmação](#cartao-7) | Operação | Média | Concluído |
| [08 · Testar o CRUD e a validação](#cartao-8) | Qualidade | Alta | Concluído |
| [09 · Automatizar testes no Actions](#cartao-9) | Qualidade | Alta | Concluído |
| [10 · Documentar os modelos UML](#cartao-10) | Entrega | Média | Concluído |
| [11 · Mudança de escopo • Prioridade](#cartao-11) | Evolução | Alta | Concluído |
| [12 · Medir o progresso da operação](#cartao-12) | Operação | Média | Concluído |
| [13 · Revisar a demonstração em vídeo](#cartao-13) | Entrega | Alta | Em Progresso |
| [14 · Filtrar tarefas por responsável](#cartao-14) | Evolução | Média | A Fazer |
| [15 · Exportar relatório por período](#cartao-15) | Evolução | Baixa | A Fazer |

## Critérios de aceite e evidências

<a id="cartao-1"></a>

### 01 · Estruturar o repositório

Facilitar a execução do protótipo por quem recebe o projeto.

**Critérios de aceite**

- [x] Manter código, testes e documentos em pastas separadas.
- [x] Iniciar o servidor local com `python run.py` e abrir o painel na porta 8000.

**Evidências**

[Executar o projeto](https://github.com/acsilv/painel-de-tarefas/blob/main/README.md) · [Commit 102789b](https://github.com/acsilv/painel-de-tarefas/commit/102789b)

---

<a id="cartao-2"></a>

### 02 · Validar o modelo de tarefa

Evitar que um registro incompleto entre na fila de expedição.

**Critérios de aceite**

- [x] Recusar título em branco ou com mais de 120 caracteres.
- [x] Aceitar descrição de até 1.000 caracteres e apenas os três estados definidos.

**Evidências**

[Validações de domínio](https://github.com/acsilv/painel-de-tarefas/blob/main/src/taskboard/domain.py) · [Commit af085de](https://github.com/acsilv/painel-de-tarefas/commit/af085de)

---

<a id="cartao-3"></a>

### 03 · Persistir tarefas em SQLite

Preservar a fila de trabalho entre duas sessões do servidor.

**Critérios de aceite**

- [x] Gravar a tarefa em um arquivo SQLite e recuperar o registro pelo identificador.
- [x] Alterar ou excluir somente o registro solicitado. Preservar tarefas antigas na migração.

**Evidências**

[Acesso ao SQLite](https://github.com/acsilv/painel-de-tarefas/blob/main/src/taskboard/repository.py) · [Commit 6b33caf](https://github.com/acsilv/painel-de-tarefas/commit/6b33caf)

---

<a id="cartao-4"></a>

### 04 · Exibir painel e atualizar os cartões

Permitir que a coordenação acompanhe as mudanças feitas por outro operador.

**Critérios de aceite**

- [x] Consultar o servidor a cada cinco segundos quando a conexão estiver disponível.
- [x] Atualizar os cartões sem apagar o formulário que está sendo preenchido.

**Evidências**

[Atualização automática](https://github.com/acsilv/painel-de-tarefas/blob/main/src/taskboard/painel.js) · [Commit 9903e98](https://github.com/acsilv/painel-de-tarefas/commit/9903e98)

---

<a id="cartao-5"></a>

### 05 · Cadastrar tarefas pelo navegador

Registrar uma solicitação de coleta pelo navegador.

**Critérios de aceite**

- [x] Salvar título, descrição, estado e prioridade válidos.
- [x] Exibir a tarefa na coluna correspondente e recusar um título em branco.

**Evidências**

[Formulário e cartões](https://github.com/acsilv/painel-de-tarefas/blob/main/src/taskboard/painel.py) · [Commit 35dccb7](https://github.com/acsilv/painel-de-tarefas/commit/35dccb7)

---

<a id="cartao-6"></a>

### 06 · Editar tarefa e alterar estado

Acompanhar a mesma coleta até sua conclusão.

**Critérios de aceite**

- [x] Abrir a edição com os dados já preenchidos e manter o identificador ao salvar.
- [x] Mover a tarefa para a nova coluna e recalcular o percentual concluído.

**Evidências**

[Fluxo de edição](https://github.com/acsilv/painel-de-tarefas/blob/main/src/taskboard/web.py) · [Commit 34fc903](https://github.com/acsilv/painel-de-tarefas/commit/34fc903)

---

<a id="cartao-7"></a>

### 07 · Excluir tarefa com confirmação

Retirar um cadastro incorreto sem apagar outras coletas.

**Critérios de aceite**

- [x] Exibir uma confirmação e preservar o registro se o operador cancelar.
- [x] Após a confirmação, remover a tarefa escolhida e atualizar os totais.

**Evidências**

[Confirmação no navegador](https://github.com/acsilv/painel-de-tarefas/blob/main/src/taskboard/painel.js) · [Commit 93fc2ca](https://github.com/acsilv/painel-de-tarefas/commit/93fc2ca)

---

<a id="cartao-8"></a>

### 08 · Testar o CRUD e a validação

Detectar falhas nas operações e nas regras antes de entregar uma nova versão.

**Critérios de aceite**

- [x] Exercitar criação, consulta, edição e exclusão em banco temporário.
- [x] Cobrir formulários inválidos, registros ausentes e os efeitos das mudanças no painel.

**Evidências**

[Suíte de testes](https://github.com/acsilv/painel-de-tarefas/tree/main/tests) · [Commit 3e782e8](https://github.com/acsilv/painel-de-tarefas/commit/3e782e8)

---

<a id="cartao-9"></a>

### 09 · Automatizar testes no Actions

Repetir as mesmas verificações em todo envio ao repositório ou pedido de integração.

**Critérios de aceite**

- [x] Executar a análise de sintaxe e indentação antes dos testes no Ubuntu com Python 3.12.
- [x] Registrar o resultado dos 15 testes na execução vinculada ao commit.

**Evidências**

[Execução aprovada](https://github.com/acsilv/painel-de-tarefas/actions/runs/52032318222) · [Commit 0e35003](https://github.com/acsilv/painel-de-tarefas/commit/0e35003)

---

<a id="cartao-10"></a>

### 10 · Documentar os modelos UML

Deixar explícito quem usa o sistema e quais classes são afetadas por uma mudança.

**Critérios de aceite**

- [x] Representar operador e coordenação no diagrama de casos de uso.
- [x] Relacionar Application, Repository e Task no diagrama de classes.

**Evidências**

[Modelos em PlantUML](https://github.com/acsilv/painel-de-tarefas/tree/main/docs) · [Commit cf42891](https://github.com/acsilv/painel-de-tarefas/commit/cf42891)

---

<a id="cartao-11"></a>

### 11 · Mudança de escopo • Prioridade

A coleta da carga 42 tem saída às 16h. Uma tarefa mais recente pode ocultar esse compromisso na fila.

**Critérios de aceite**

- [x] Aceitar Normal, Alta e Crítica. Atribuir Normal aos registros anteriores.
- [x] Exibir a tarefa crítica primeiro na coluna. Ao concluí-la, retirar a urgência da contagem.

**Evidências**

[Testes de prioridade e migração](https://github.com/acsilv/painel-de-tarefas/blob/main/tests/test_priority.py) · [Commit f88a344](https://github.com/acsilv/painel-de-tarefas/commit/f88a344) · [Ordenação](https://github.com/acsilv/painel-de-tarefas/commit/93fc2ca) · [Regressão](https://github.com/acsilv/painel-de-tarefas/commit/3e782e8)

---

<a id="cartao-12"></a>

### 12 · Medir o progresso da operação

Dar à coordenação uma leitura rápida das entregas concluídas e urgentes.

**Critérios de aceite**

- [x] Calcular a proporção concluída sobre o total atual e mostrar 0% com a fila vazia.
- [x] Ao concluir a única tarefa crítica em uma fila com uma de quatro concluídas, passar de 25% para 50% e de uma urgência para zero.

**Evidências**

[Testes dos indicadores](https://github.com/acsilv/painel-de-tarefas/blob/main/tests/test_web.py) · [Commit 93fc2ca](https://github.com/acsilv/painel-de-tarefas/commit/93fc2ca)

---

<a id="cartao-13"></a>

### 13 · Revisar a demonstração em vídeo

Apresentar a solução com o exemplo de uma coleta urgente em até quatro minutos.

**Critérios de aceite**

- [x] Mostrar o Kanban, a mudança do cartão 11, o CRUD, os indicadores, os testes e o GitHub Actions.
- [ ] Finalizar a narração, explicar a importância da engenharia de software e testar o link público do vídeo em uma janela sem login.

**Referência**

[Fluxo de qualidade](https://github.com/acsilv/painel-de-tarefas/actions/runs/52032318222)

---

<a id="cartao-14"></a>

### 14 · Filtrar tarefas por responsável

Proposta para o próximo ciclo. A coordenação poderá consultar a fila atribuída a cada operador.

**Critérios de aceite**

- [ ] Permitir atribuir uma pessoa à tarefa e localizar os itens ainda sem responsável.
- [ ] Aplicar e retirar o filtro sem mudar a distribuição das tarefas entre as colunas.

**Referência**

[Quadro do próximo ciclo](https://github.com/users/acsilv/projects/1/views/3)

---

<a id="cartao-15"></a>

### 15 · Exportar relatório por período

Proposta para o próximo ciclo. A coordenação poderá analisar as entregas concluídas em um intervalo.

**Critérios de aceite**

- [ ] Registrar a data de conclusão e validar a ordem das datas informadas.
- [ ] Exportar um CSV com as entregas do período e conferir a quantidade de linhas contra o filtro.

**Referência**

[Quadro do próximo ciclo](https://github.com/users/acsilv/projects/1/views/3)
