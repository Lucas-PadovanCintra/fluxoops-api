from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional
from app.models.demanda import StatusEnum, PrioridadeEnum, CategoriaEnum

class DemandaCreate(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    categoria: CategoriaEnum = CategoriaEnum.FEATURE
    prioridade: PrioridadeEnum = PrioridadeEnum.MEDIA
    responsavel_id: Optional[UUID] = None

class DemandaUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    categoria: Optional[CategoriaEnum] = None
    prioridade: Optional[PrioridadeEnum] = None
    status: Optional[StatusEnum] = None
    responsavel_id: Optional[UUID] = None

class DemandaResponse(BaseModel):
    id: UUID
    titulo: str
    descricao: Optional[str]
    categoria: CategoriaEnum
    prioridade: PrioridadeEnum
    status: StatusEnum
    responsavel_id: Optional[UUID]
    criador_id: UUID
    criado_em: datetime
    atualizado_em: datetime
    total_comentarios: int = 0

    class Config:
        from_attributes = True

class SugestaoResponse(BaseModel):
    categoria_sugerida: CategoriaEnum
    prioridade_sugerida: PrioridadeEnum
    confianca: str

class HistoricoStatusResponse(BaseModel):
    id: UUID
    status_anterior: Optional[StatusEnum]
    status_novo: StatusEnum
    alterado_por_id: UUID
    alterado_em: datetime

    class Config:
        from_attributes = True
