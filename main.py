from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import models
import schemas
import crud
from database import SessionLocal, engine

# Cria as tabelas no banco (se ainda não existirem)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Controle de Gastos",
    description="API REST para registrar e acompanhar gastos pessoais, feita com FastAPI + SQLite.",
    version="1.0.0",
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", tags=["Status"])
def raiz():
    return {"mensagem": "API de Controle de Gastos rodando. Acesse /docs para testar."}


@app.post("/gastos", response_model=schemas.GastoResponse, status_code=status.HTTP_201_CREATED, tags=["Gastos"])
def criar_gasto(gasto: schemas.GastoCreate, db: Session = Depends(get_db)):
    return crud.criar_gasto(db, gasto)


@app.get("/gastos", response_model=list[schemas.GastoResponse], tags=["Gastos"])
def listar_gastos(
    skip: int = 0,
    limit: int = 50,
    categoria: models.Categoria | None = None,
    db: Session = Depends(get_db),
):
    return crud.listar_gastos(db, skip, limit, categoria)


@app.get("/gastos/{gasto_id}", response_model=schemas.GastoResponse, tags=["Gastos"])
def obter_gasto(gasto_id: int, db: Session = Depends(get_db)):
    gasto = crud.obter_gasto(db, gasto_id)
    if not gasto:
        raise HTTPException(status_code=404, detail="Gasto não encontrado")
    return gasto


@app.patch("/gastos/{gasto_id}", response_model=schemas.GastoResponse, tags=["Gastos"])
def atualizar_gasto(gasto_id: int, dados: schemas.GastoUpdate, db: Session = Depends(get_db)):
    gasto = crud.atualizar_gasto(db, gasto_id, dados)
    if not gasto:
        raise HTTPException(status_code=404, detail="Gasto não encontrado")
    return gasto


@app.delete("/gastos/{gasto_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Gastos"])
def deletar_gasto(gasto_id: int, db: Session = Depends(get_db)):
    sucesso = crud.deletar_gasto(db, gasto_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Gasto não encontrado")


@app.get("/relatorio/por-categoria", tags=["Relatórios"])
def relatorio_por_categoria(db: Session = Depends(get_db)):
    return crud.total_por_categoria(db)
