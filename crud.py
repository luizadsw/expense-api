from sqlalchemy.orm import Session
from sqlalchemy import func

import models
import schemas


def criar_gasto(db: Session, gasto: schemas.GastoCreate) -> models.Gasto:
    novo_gasto = models.Gasto(**gasto.model_dump())
    db.add(novo_gasto)
    db.commit()
    db.refresh(novo_gasto)
    return novo_gasto


def listar_gastos(
    db: Session,
    skip: int = 0,
    limit: int = 50,
    categoria: models.Categoria | None = None,
) -> list[models.Gasto]:
    query = db.query(models.Gasto)
    if categoria:
        query = query.filter(models.Gasto.categoria == categoria)
    return query.order_by(models.Gasto.criado_em.desc()).offset(skip).limit(limit).all()


def obter_gasto(db: Session, gasto_id: int) -> models.Gasto | None:
    return db.query(models.Gasto).filter(models.Gasto.id == gasto_id).first()


def atualizar_gasto(
    db: Session, gasto_id: int, dados: schemas.GastoUpdate
) -> models.Gasto | None:
    gasto = obter_gasto(db, gasto_id)
    if not gasto:
        return None
    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(gasto, campo, valor)
    db.commit()
    db.refresh(gasto)
    return gasto


def deletar_gasto(db: Session, gasto_id: int) -> bool:
    gasto = obter_gasto(db, gasto_id)
    if not gasto:
        return False
    db.delete(gasto)
    db.commit()
    return True


def total_por_categoria(db: Session) -> list[dict]:
    resultado = (
        db.query(models.Gasto.categoria, func.sum(models.Gasto.valor).label("total"))
        .group_by(models.Gasto.categoria)
        .all()
    )
    return [{"categoria": r[0], "total": round(r[1], 2)} for r in resultado]
