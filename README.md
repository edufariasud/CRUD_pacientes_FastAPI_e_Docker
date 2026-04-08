# Clínica API - CRUD com FastAPI e MongoDB 🏥

Uma aplicação backend para gerenciar os dados de pacientes de uma clínica médica. Criada utilizando **FastAPI**, **MongoDB** como banco NoSQL e **Docker** para contêinerizar a aplicação e facilitar a execução.

Este projeto adota uma arquitetura modular, separando responsabilidades para escalar melhor e deixar o código limpo.

## 📦 Tecnologias
- [Python 3.10](https://www.python.org/)
- [FastAPI](https://fastapi.tiangolo.com/) (Web Framework rápido)
- [MongoDB](https://www.mongodb.com/) (Banco de Dados NoSQL)
- [PyMongo](https://pymongo.readthedocs.io/) (Driver do MongoDB para Python)
- [Docker](https://www.docker.com/) & Docker Compose

## 🗂️ Arquitetura do Projeto
A estrutura do projeto está organizada de forma modular:

```bash
.
├── docker-compose.yaml     # Configuração do Docker Compose (API + MongoDB)
├── Dockerfile              # Receita para construir a imagem da API
├── requirements.txt        # Dependências do Python
└── app/                    # Código fonte da aplicação
    ├── main.py             # Arquivo inicial, cria a instância do FastAPI
    ├── database.py         # Conexão principal com o MongoDB
    ├── routes.py           # Rotas / Endpoints do CRUD
    └── schemas.py          # Modelos do pydantic (Validação de Dados)
```

## 💉 Schema — Entidade Paciente
Cada `Paciente` inserido no sistema contém os seguintes atributos exigidos:
- **`nome`** (str) - Nome completo
- **`idade`** (int) - Idade 
- **`cpf`** (str) - Documento de identificação
- **`tipo_sanguineo`** (str) - Tipo sanguíneo do paciente (ex: A+, O-, etc)

---

## 🚀 Como Executar o Projeto

Certifique-se de ter o Docker e o Docker Compose instalados em sua máquina.

1. **Clone este repositório:**
```bash
git clone https://github.com/edufariasud/CRUD_pacientes_FastAPI_e_Docker.git
cd CRUD_pacientes_FastAPI_e_Docker
```

2. **Suba os containers da aplicação e banco de dados:**
```bash
docker compose up --build -d
```

3. **Verifique se rodaram sem erros**
Se quiser verificar os logs, você pode utilizar:
```bash
docker compose logs api
```

## 🧪 Testando as Rotas do CRUD
Com o servidor rodando, toda a manipulação do CRUD (Create, Read, Update, Delete) pode ser feita de maneira muito fácil através da interface visual disponibilizada nativamente pelo FastAPI, o **Swagger UI**.

Para acessar:
Abra seu navegador em [http://localhost:8000/docs](http://localhost:8000/docs). 

Lá você encontrará os testes visuais para os endpoints:
- `GET /pacientes` - Para listar todo o banco
- `POST /pacientes` - Para salvar um novo paciente
- `GET /pacientes/{id}` - Para buscar os detalhes de um único paciente
- `PUT /pacientes/{id}` - Para alterar os dados de maneira iterativa
- `DELETE /pacientes/{id}` - Para remover do sistema
