# TaskFlow

Sistema web de gestão de tarefas para a TechFlow Solutions, empresa fictícia do estudo de caso. O operador de logística cadastra, consulta, edita e exclui tarefas em um painel com três estados. A prioridade destaca tarefas críticas.

## Executar

Requer Python 3.12 ou superior. Não há dependências externas para executar o sistema.

```bash
python run.py
```

Abra http://127.0.0.1:8000. O painel consulta alterações a cada 5 segundos. O banco SQLite é criado em `taskflow.sqlite3`. As variáveis opcionais `PORT` e `TASKFLOW_DB` definem a porta e o caminho do banco. O servidor é destinado a demonstração local.

## Verificar

```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests run.py
python -m tabnanny src tests run.py
```

O workflow `.github/workflows/quality.yml` executa essas verificações em pushes e pull requests. Consulte a aba Actions após publicar.

## Organização

- `src/taskboard/domain.py` contém o modelo e as validações.
- `src/taskboard/repository.py` implementa a persistência SQLite.
- `src/taskboard/web.py` implementa as rotas HTTP e a interface.
- `tests/` contém os testes automatizados.
- `docs/` reúne os diagramas UML e o planejamento.

## Metodologia e mudança de escopo

Adotamos Kanban para acompanhar o trabalho em A fazer, Em progresso e Concluído. O planejamento dos 11 cartões está em [gestão](docs/gestao.md). O quadro real deve ser configurado no GitHub Projects.

Após a versão inicial do CRUD, a equipe de logística solicitou identificar tarefas críticas. O cartão 11 acrescentou os níveis Normal, Alta e Crítica ao modelo, formulário e banco. Bancos anteriores recebem o valor Normal. Os testes cobrem a validação e a migração.

## Limites

A aplicação é uma demonstração local, sem autenticação ou controle de acesso. Para uso em produção seriam necessários controles de segurança e implantação adequados.

## Referências

- [GitHub Actions para Python](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)
- [Quadros no GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout)
