from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from sqlalchemy.sql import func
import enum

from database import Base


class Categoria(str, enum.Enum):
    alimentacao = "alimentacao"
    transporte = "transporte"
    lazer = "lazer"
    estudos = "estudos"
    saude = "saude"
    outros = "outros"


class Gasto(Base):
    __tablename__ = "gastos"

    id = Column(Integer, primary_key=True, index=True)
    descricao = Column(String, nullable=False)
    valor = Column(Float, nullable=False)
    categoria = Column(Enum(Categoria), nullable=False, default=Categoria.outros)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
