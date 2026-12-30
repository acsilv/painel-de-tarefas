# Painel de Tarefas | Operação logística

[![Qualidade](https://github.com/acsilv/painel-de-tarefas/actions/workflows/quality.yml/badge.svg)](https://github.com/acsilv/painel-de-tarefas/actions/workflows/quality.yml) • [Kanban detalhado](https://github.com/users/acsilv/projects/1/views/3) • [Planejamento e critérios de aceite](docs/gestao.md)

O Painel de Tarefas é o protótipo web da TechFlow Solutions para uma startup de logística. O operador registra coletas e entregas, corrige dados e atualiza o estado de cada tarefa. A coordenação acompanha o volume de trabalho, a fração concluída e as tarefas críticas ainda abertas.

## Execução local

Use Python 3.12 ou superior. A aplicação utiliza somente a biblioteca padrão.

```bash
git clone https://github.com/acsilv/painel-de-tarefas.git
cd painel-de-tarefas
python run.py
```

Abra [o painel](http://127.0.0.1:8000). Se já tiver a pasta do código, execute apenas o último comando dentro dela. Para encerrar o servidor, pressione Ctrl+C. O arquivo local `tarefas.sqlite3` armazena os registros. As variáveis opcionais `PORT` e `PAINEL_DB` definem a porta e o caminho do banco.

### Exemplo de uso

1. Cadastre “Liberar carga 42”, escolha “A fazer” e atribua a prioridade “Crítica”.
2. No cartão, escolha “Em progresso” em **Etapa** e clique em **Mover**; também é possível arrastar o cartão para a coluna. A tarefa ainda conta como crítica em aberto.
3. Abra **Editar dados** no próprio cartão para ajustar título, descrição, estado ou prioridade. A alteração atualiza a mesma tarefa. Ao movê-la para “Concluído”, a contagem de urgências diminui e o percentual concluído sobe.
4. Use **Excluir** e confirme para remover um registro de teste.

O painel consulta o servidor a cada cinco segundos sem apagar o formulário. A taxa de conclusão é o número de tarefas concluídas dividido pelo total de tarefas existentes, arredondado para um percentual inteiro. Um quadro vazio mostra 0%. É uma fotografia da fila atual. Exclusões alteram o denominador e o indicador não mede o desempenho individual.

## Método e mudança de escopo

O desenvolvimento segue Kanban com as colunas **A Fazer**, **Em Progresso** e **Concluído**. O [quadro no GitHub Projects](https://github.com/users/acsilv/projects/1/views/3) organiza o desenvolvimento. O painel da aplicação organiza o trabalho da equipe de logística.

O escopo inicial compreendia cadastro, consulta, edição e exclusão de tarefas com título, descrição e estado. Na simulação, surgiu uma coleta com hora limite. A ordem de cadastro podia esconder a urgência entre os demais pedidos.

O **cartão 11** incorporou a prioridade. O commit [f88a344](https://github.com/acsilv/painel-de-tarefas/commit/f88a344) acrescentou os níveis Normal, Alta e Crítica. Na migração, registros antigos recebem Normal. Os [testes de regressão](https://github.com/acsilv/painel-de-tarefas/commit/b362f92) verificam essa regra. A evolução [93fc2ca](https://github.com/acsilv/painel-de-tarefas/commit/93fc2ca) coloca as críticas no topo de cada coluna, mantém a ordem das mais recentes em caso de empate e contabiliza urgências abertas. O cartão 12 trata dos indicadores.

## Qualidade

```bash
python -m compileall -q src tests run.py
python -m tabnanny src tests run.py
python -m unittest discover -s tests -v
```

O [workflow Qualidade](.github/workflows/quality.yml) verifica sintaxe, indentação e 15 testes em Python 3.12 no Ubuntu em cada push e pull request. Os testes usam bancos temporários e não afetam o painel local.

## Organização

- `run.py` inicia o servidor local.
- `src/taskboard/domain.py` define a tarefa e valida os campos.
- `src/taskboard/repository.py` executa as operações e a migração em SQLite.
- `src/taskboard/web.py` recebe requisições e envia as respostas HTTP.
- `src/taskboard/painel.py`, `estilo.css` e `painel.js` compõem a interface.
- `tests/` reúne os testes de domínio, persistência, migração e HTTP.
- `docs/` contém o [diagrama de casos de uso](docs/casos-de-uso.puml), o [diagrama de classes](docs/classes.puml) e o planejamento.

O servidor escuta apenas em 127.0.0.1. O protótipo não possui login, permissões por usuário ou histórico de produtividade. Para a demonstração, utilize dados fictícios.
