from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID
from app.database import get_db
from app.models.usuario import Usuario
from app.models.comentario import Comentario
from app.schemas.comentario import ComentarioCreate, ComentarioResponse
from app.services.auth_service import get_usuario_atual

router = APIRouter()

@router.get("/{demanda_id}", response_model=list[ComentarioResponse])
def listar_comentarios(demanda_id: UUID, db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    return db.query(Comentario).filter(Comentario.demanda_id == demanda_id).order_by(Comentario.criado_em.asc()).all()

@router.post("/", response_model=ComentarioResponse, status_code=201)
def criar_comentario(dados: ComentarioCreate, db: Session = Depends(get_db), usuario: Usuario = Depends(get_usuario_atual)):
    comentario = Comentario(
        texto=dados.texto,
        demanda_id=dados.demanda_id,
        autor_id=usuario.id,
    )
    db.add(comentario)
    db.commit()
    db.refresh(comentario)
    return comentario
