from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class ComentarioCreate(BaseModel):
    texto: str
    demanda_id: UUID

class ComentarioResponse(BaseModel):
    id: UUID
    texto: str
    demanda_id: UUID
    autor_id: UUID
    criado_em: datetime

    class Config:
        from_attributes = True
