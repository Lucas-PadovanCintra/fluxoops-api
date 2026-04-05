from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.usuario import Usuario
from app.models.demanda import Demanda, StatusEnum, PrioridadeEnum
from app.services.auth_service import get_usuario_atual

router = APIRouter()

@router.get("/resumo")
def resumo(db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    total = db.query(func.count(Demanda.id)).scalar()

    por_status = {}
    for s in StatusEnum:
        count = db.query(func.count(Demanda.id)).filter(Demanda.status == s).scalar()
        por_status[s.value] = count

    por_prioridade = {}
    for p in PrioridadeEnum:
        count = db.query(func.count(Demanda.id)).filter(Demanda.prioridade == p).scalar()
        por_prioridade[p.value] = count

    return {
        "total_demandas": total,
        "por_status": por_status,
        "por_prioridade": por_prioridade,
    }
