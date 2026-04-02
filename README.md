# TaskFlow - Gerenciador de Tarefas em Tkinter

## Descrição do projeto

TaskFlow é um projeto em Python desenvolvido com `tkinter` para demonstrar domínio de interface gráfica desktop, organização de código por funções e uso de recursos nativos da biblioteca. A aplicação foi pensada como um projeto de portfólio para entrevista técnica, com foco em legibilidade, praticidade e funcionalidades reais.

O sistema permite cadastrar, editar, remover, concluir, buscar e filtrar tarefas, além de persistir os dados localmente em um arquivo JSON e exportar as informações para CSV.

## Funcionalidades

- Cadastro de tarefas com:
  - título
  - descrição
  - prioridade
  - status

- Edição de tarefas já existentes
- Exclusão de tarefas
- Marcação rápida de tarefa como concluída
- Busca por texto no título ou descrição
- Filtro por status
- Persistência automática em `tasks.json`
- Exportação das tarefas para arquivo `.csv`
- Barra de status com resumo da quantidade de tarefas

## Tecnologias utilizadas

- Python 3
- tkinter
- ttk
- messagebox
- filedialog
- json
- csv
- pathlib

## Estrutura do projeto

```bash
tkinter_job_project/
├── main.py
├── requirements.txt
└── README.md
```

## Como executar

1. Tenha o Python 3 instalado.
2. Baixe os arquivos do projeto.
3. No terminal, entre na pasta do projeto.
4. Execute:

```bash
python main.py
```

## Observação sobre o requirements.txt

Este projeto não depende de bibliotecas externas instaladas via `pip`. O arquivo `requirements.txt` foi incluído para atender ao critério da avaliação, mas o sistema usa apenas módulos nativos do Python.

## Diferenciais para entrevista

Este projeto demonstra:

- uso prático de interface gráfica com `tkinter`
- manipulação de eventos
- persistência de dados
- organização funcional sem obrigatoriedade de classes
- uso de widgets nativos da `ttk`
- experiência do usuário com filtros, mensagens e exportação de dados
