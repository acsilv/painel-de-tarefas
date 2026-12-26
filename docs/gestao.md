# Fluxo de desenvolvimento

[Quadro no GitHub Projects](https://github.com/users/acsilv/projects/1/views/2)

Os cartões do estudo de caso foram cadastrados a partir do histórico local. A movimentação do cartão 11 reproduz a mudança solicitada pela logística. Os itens 14 e 15 são propostas de evolução, fora do escopo desta versão.

Em **A Fazer**, o item tem um critério verificável. Ao iniciar a implementação ou a revisão, ele passa para **Em Progresso**, com limite proposto de dois itens simultâneos. Em **Concluído**, o resultado foi conferido contra o critério. Para alterações de código, essa conferência inclui a execução dos testes.

| Cartão | Critério de aceite |
| --- | --- |
| 01 · Estruturar o repositório | Separar src, tests e docs. Entregar um comando de inicialização. |
| 02 · Validar o modelo de tarefa | Recusar título vazio e estado fora das três opções. |
| 03 · Persistir tarefas em SQLite | Manter a tarefa após reiniciar o servidor. |
| 04 · Exibir painel e atualizar os cartões | Consultar o painel a cada cinco segundos sem apagar o formulário. |
| 05 · Cadastrar tarefas pelo navegador | Salvar título, descrição e estado no banco. |
| 06 · Editar tarefa e alterar estado | Mover um pedido da fila para a coluna Concluído pelo formulário. |
| 07 · Excluir tarefa com confirmação | Pedir confirmação e remover apenas a tarefa selecionada. |
| 08 · Testar o CRUD e a validação | Verificar operações, entradas inválidas e respostas HTTP em banco temporário. |
| 09 · Automatizar testes no Actions | Executar testes e conferir sintaxe e indentação a cada push e pull request. |
| 10 · Documentar os modelos UML | Manter os diagramas de classes e casos de uso consistentes com o código. |
| 11 · Mudança de escopo • Prioridade | Na simulação, uma coleta com horário limite precisa se destacar. Acrescentar Normal, Alta e Crítica, migrar registros antigos e testar a alteração. Implementação f88a344 e testes b362f92. |
| 12 · Medir o progresso da operação | Exibir percentual concluído e quantidade de urgências abertas. Verificar o quadro vazio. |
| 13 · Revisar a demonstração em vídeo | Demonstrar cadastro, alteração, exclusão e execução do fluxo de integração contínua. |
| 14 · Filtrar tarefas por responsável | Proposta para o próximo ciclo. Permitir associação de operador e filtro por nome. |
| 15 · Exportar relatório por período | Proposta para o próximo ciclo. Definir datas e gerar arquivo CSV das entregas. |

## Decisão de escopo

Em uma janela curta de expedição, um pedido urgente pode ficar abaixo dos registros recentes. A equipe priorizou o cartão 11 antes de filtros e exportação. A alteração alcançou formulário, validação, armazenamento e apresentação. A migração evita solicitar um novo cadastro das tarefas antigas.

A revisão cobre três riscos. Um nível desconhecido deve ser recusado, uma tarefa crítica precisa aparecer primeiro na própria coluna e a conclusão deve retirá-la da contagem de urgências. O teste do banco legado verifica a preservação dos registros anteriores.
