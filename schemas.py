from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict

from models import Categoria


class GastoBase(BaseModel):
    descricao: str = Field(..., min_length=1, max_length=100, json_schema_extra={"example": "Almoço"})
    valor: float = Field(..., gt=0, json_schema_extra={"example": 25.90})
    categoria: Categoria = Categoria.outros


class GastoCreate(GastoBase):
    pass


class GastoUpdate(BaseModel):
    descricao: str | None = None
    valor: float | None = Field(None, gt=0)
    categoria: Categoria | None = None


class GastoResponse(GastoBase):
    id: int
    criado_em: datetime

    model_config = ConfigDict(from_attributes=True)
