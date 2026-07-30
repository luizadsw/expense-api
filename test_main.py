import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base
from main import app, get_db

# Banco de dados separado só para os testes
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_gastos.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_e_limpeza():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_raiz():
    response = client.get("/")
    assert response.status_code == 200


def test_criar_gasto():
    response = client.post(
        "/gastos",
        json={"descricao": "Lanche", "valor": 15.5, "categoria": "alimentacao"},
    )
    assert response.status_code == 201
    dados = response.json()
    assert dados["descricao"] == "Lanche"
    assert dados["valor"] == 15.5
    assert "id" in dados


def test_criar_gasto_valor_invalido():
    response = client.post(
        "/gastos",
        json={"descricao": "Erro", "valor": -10, "categoria": "outros"},
    )
    assert response.status_code == 422  # validação do Pydantic deve barrar


def test_listar_gastos():
    client.post("/gastos", json={"descricao": "Uber", "valor": 20, "categoria": "transporte"})
    client.post("/gastos", json={"descricao": "Cinema", "valor": 30, "categoria": "lazer"})
    response = client.get("/gastos")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_obter_gasto_inexistente():
    response = client.get("/gastos/9999")
    assert response.status_code == 404


def test_atualizar_gasto():
    criado = client.post(
        "/gastos", json={"descricao": "Livro", "valor": 50, "categoria": "estudos"}
    ).json()
    response = client.patch(f"/gastos/{criado['id']}", json={"valor": 45})
    assert response.status_code == 200
    assert response.json()["valor"] == 45


def test_deletar_gasto():
    criado = client.post(
        "/gastos", json={"descricao": "Remédio", "valor": 12, "categoria": "saude"}
    ).json()
    response = client.delete(f"/gastos/{criado['id']}")
    assert response.status_code == 204
    assert client.get(f"/gastos/{criado['id']}").status_code == 404


def test_relatorio_por_categoria():
    client.post("/gastos", json={"descricao": "Pizza", "valor": 40, "categoria": "alimentacao"})
    client.post("/gastos", json={"descricao": "Marmita", "valor": 20, "categoria": "alimentacao"})
    response = client.get("/relatorio/por-categoria")
    assert response.status_code == 200
    dados = response.json()
    assert any(d["total"] == 60 for d in dados)
