from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from uuid import UUID
from typing import Optional
from app.database import get_db
from app.models.usuario import Usuario
from app.models.demanda import Demanda, StatusEnum, PrioridadeEnum, CategoriaEnum
from app.models.historico import HistoricoStatus
from app.models.comentario import Comentario
from app.schemas.demanda import (
    DemandaCreate,
    DemandaUpdate,
    DemandaResponse,
    SugestaoResponse,
    HistoricoStatusResponse,
)
from app.services.auth_service import get_usuario_atual
from app.services.sugestao_service import sugerir_categoria_prioridade

router = APIRouter()

@router.get("/", response_model=list[DemandaResponse])
def listar_demandas(
    status: Optional[StatusEnum] = None,
    prioridade: Optional[PrioridadeEnum] = None,
    categoria: Optional[CategoriaEnum] = None,
    responsavel_id: Optional[UUID] = None,
    busca: Optional[str] = None,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_usuario_atual),
):
    query = (
        db.query(
            Demanda,
            func.count(Comentario.id).label("total_comentarios"),
        )
        .outerjoin(
            Comentario,
            Comentario.demanda_id == Demanda.id,
        )
        .group_by(Demanda.id)
    )

    if status:
        query = query.filter(Demanda.status == status)

    if prioridade:
        query = query.filter(Demanda.prioridade == prioridade)

    if categoria:
        query = query.filter(Demanda.categoria == categoria)

    if responsavel_id:
        query = query.filter(Demanda.responsavel_id == responsavel_id)

    if busca:
        query = query.filter(
            Demanda.titulo.ilike(f"%{busca}%")
            | Demanda.descricao.ilike(f"%{busca}%")
        )

    resultados = query.order_by(
        Demanda.criado_em.desc()
    ).all()

    return [
        DemandaResponse(
            **{
                **DemandaResponse.model_validate(demanda).model_dump(),
                "total_comentarios": total,
            }
        )
        for demanda, total in resultados
    ]

@router.get("/{demanda_id}", response_model=DemandaResponse)
def obter_demanda(demanda_id: UUID, db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    demanda = db.query(Demanda).filter(Demanda.id == demanda_id).first()
    if not demanda:
        raise HTTPException(status_code=404, detail="Demanda não encontrada")
    return demanda

@router.post("/", response_model=DemandaResponse, status_code=201)
def criar_demanda(dados: DemandaCreate, db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    demanda = Demanda(**dados.model_dump(), criador_id=usuario.id)
    db.add(demanda)
    db.commit()
    db.refresh(demanda)

    historico = HistoricoStatus(
        demanda_id=demanda.id,
        status_novo=demanda.status.value,
        alterado_por_id=usuario.id,
    )
    db.add(historico)
    db.commit()
    return demanda

@router.put("/{demanda_id}", response_model=DemandaResponse)
def atualizar_demanda(demanda_id: UUID, dados: DemandaUpdate, db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    demanda = db.query(Demanda).filter(Demanda.id == demanda_id).first()
    if not demanda:
        raise HTTPException(status_code=404, detail="Demanda não encontrada")

    update_data = dados.model_dump(exclude_unset=True)

    if "status" in update_data and update_data["status"] != demanda.status:
        historico = HistoricoStatus(
            demanda_id=demanda.id,
            status_anterior=demanda.status.value,
            status_novo=update_data["status"].value,
            alterado_por_id=usuario.id,
        )
        db.add(historico)

    for key, value in update_data.items():
        setattr(demanda, key, value)

    db.commit()
    db.refresh(demanda)
    return demanda

@router.delete("/{demanda_id}", status_code=204)
def excluir_demanda(demanda_id: UUID, db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    demanda = db.query(Demanda).filter(Demanda.id == demanda_id).first()
    if not demanda:
        raise HTTPException(status_code=404, detail="Demanda não encontrada")
    db.delete(demanda)
    db.commit()

@router.post("/sugestao", response_model=SugestaoResponse)
def sugerir(texto: str = Query(..., min_length=3), usuario: Usuario = Depends(get_usuario_atual)):
    return sugerir_categoria_prioridade(texto)

@router.get("/{demanda_id}/historico", response_model=list[HistoricoStatusResponse])
def listar_historico(
    demanda_id: UUID,
    db: Session = Depends(get_db),
    usuario: Usuario = Depends(get_usuario_atual),
):
    demanda = db.query(Demanda).filter(Demanda.id == demanda_id).first()

    if not demanda:
        raise HTTPException(status_code=404, detail="Demanda não encontrada")

    return (
        db.query(HistoricoStatus)
        .filter(HistoricoStatus.demanda_id == demanda_id)
        .order_by(HistoricoStatus.alterado_em.asc())
        .all()
    )
