from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Enum as SAEnum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid, enum
from app.database import Base

class StatusEnum(str, enum.Enum):
    ABERTA = "Aberta"
    EM_ANDAMENTO = "Em andamento"
    BLOQUEADA = "Bloqueada"
    CONCLUIDA = "Concluída"

class PrioridadeEnum(str, enum.Enum):
    BAIXA = "Baixa"
    MEDIA = "Média"
    ALTA = "Alta"
    CRITICA = "Crítica"

class CategoriaEnum(str, enum.Enum):
    BUG = "Bug"
    FEATURE = "Feature"
    MELHORIA = "Melhoria"
    SUPORTE = "Suporte"
    INFRAESTRUTURA = "Infraestrutura"
    DOCUMENTACAO = "Documentação"

class Demanda(Base):
    __tablename__ = "demandas"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    titulo = Column(String(200), nullable=False)
    descricao = Column(Text, nullable=True)
    categoria = Column(SAEnum(CategoriaEnum), default=CategoriaEnum.FEATURE)
    prioridade = Column(SAEnum(PrioridadeEnum), default=PrioridadeEnum.MEDIA)
    status = Column(SAEnum(StatusEnum), default=StatusEnum.ABERTA)
    responsavel_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id"), nullable=True)
    criador_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id"), nullable=False)
    criado_em = Column(DateTime(timezone=True), server_default=func.now())
    atualizado_em = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    responsavel = relationship("Usuario", foreign_keys=[responsavel_id])
    criador = relationship("Usuario", foreign_keys=[criador_id])
    comentarios = relationship("Comentario", back_populates="demanda", cascade="all, delete-orphan")
    historico = relationship("HistoricoStatus", back_populates="demanda", cascade="all, delete-orphan")
