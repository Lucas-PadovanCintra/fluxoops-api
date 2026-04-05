from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from app.database import Base

class HistoricoStatus(Base):
    __tablename__ = "historico_status"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    demanda_id = Column(UUID(as_uuid=True), ForeignKey("demandas.id", ondelete="CASCADE"), nullable=False)
    status_anterior = Column(String(50), nullable=True)
    status_novo = Column(String(50), nullable=False)
    alterado_por_id = Column(UUID(as_uuid=True), ForeignKey("usuarios.id"), nullable=False)
    alterado_em = Column(DateTime(timezone=True), server_default=func.now())

    demanda = relationship("Demanda", back_populates="historico")
    alterado_por = relationship("Usuario")
