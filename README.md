# 💰 API de Controle de Gastos Pessoais

API REST feita com **FastAPI** + **SQLAlchemy** + **SQLite** para registrar, consultar e organizar gastos pessoais por categoria.

## Funcionalidades

- Cadastro, edição, exclusão e listagem de gastos (CRUD completo)
- Filtro de gastos por categoria
- Relatório de total gasto por categoria
- Validação automática de dados (ex: valor não pode ser negativo)
- Documentação interativa automática (Swagger)
- Testes automatizados com pytest

## Tecnologias

- Python 3.12+
- FastAPI
- SQLAlchemy (ORM)
- SQLite
- Pytest

## Como rodar o projeto

```bash
# 1. Clonar o repositório
git clone <url-do-seu-repositorio>
cd expense_api

# 2. Criar ambiente virtual (opcional, mas recomendado)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Rodar a API
uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

Documentação interativa (Swagger UI): `http://127.0.0.1:8000/docs`

## Rodando os testes

```bash
pytest -v
```

## Endpoints principais

| Método | Rota                        | Descrição                          |
|--------|------------------------------|-------------------------------------|
| POST   | `/gastos`                    | Cria um novo gasto                  |
| GET    | `/gastos`                    | Lista todos os gastos (com filtros) |
| GET    | `/gastos/{id}`                | Busca um gasto específico          |
| PATCH  | `/gastos/{id}`                | Atualiza um gasto                  |
| DELETE | `/gastos/{id}`                | Remove um gasto                    |
| GET    | `/relatorio/por-categoria`    | Total gasto por categoria          |

### Exemplo de requisição (criar gasto)

```json
POST /gastos
{
  "descricao": "Almoço",
  "valor": 25.90,
  "categoria": "alimentacao"
}
```

Categorias disponíveis: `alimentacao`, `transporte`, `lazer`, `estudos`, `saude`, `outros`

## Estrutura do projeto

```
expense_api/
├── main.py          # Rotas da API
├── models.py        # Modelos do banco (SQLAlchemy)
├── schemas.py        # Validação de dados (Pydantic)
├── crud.py           # Lógica de acesso ao banco
├── database.py        # Configuração da conexão SQLite
├── test_main.py       # Testes automatizados
└── requirements.txt
```

## Possíveis melhorias futuras

- [ ] Autenticação de usuários (JWT)
- [ ] Múltiplos usuários com gastos isolados
- [ ] Filtro por período (data inicial/final)
- [ ] Deploy em nuvem (Render, Railway)
