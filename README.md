# GestaoFrotas

Aplicação web de **gestão de frotas** desenvolvida em **Python** e **Flask**, criada com o objetivo de consolidar na prática conceitos de desenvolvimento de back-end, desenvolvimento de front-end e persistência de dados relacionais, lecionados na licenciatura em Engenharia Informática (ISPGAYA).

> **Estado do Projeto:** Em desenvolvimento.

## Funcionalidades

- **Autenticação de utilizadores:** registo de novas contas e login com validação de credenciais e gestão da sessão (`Flask session`).
- **Gestão de frota:** registo e listagem de veículos (matrícula, marca, modelo e quilometragem) armazenados numa base de dados.
- **Interface web estruturada:** páginas separadas para autenticação (`/login`, `/registar`) e painel principal (`/frota`) com templates Jinja2.

## Tecnologias Utilizadas

- **Back-end:** Python, Flask, Flask-SQLAlchemy
- **Base de Dados:** SQLite
- **Front-end:** HTML, CSS, Jinja2
- **Controlo de Versões:** Git & GitHub

## Estrutura do Projeto

```text
Projeto_GestaoFrotas/
├── static/
│   └── style.css
├── templates/
│   ├── index.html
│   ├── login.html
│   └── registar.html
├── .gitignore
├── main.py
└── README.md
```
