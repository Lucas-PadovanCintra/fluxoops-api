
"""Popula o banco com dados demonstrativos de forma idempotente."""

from uuid import UUID

from app.database import Base, SessionLocal, engine
from app.models.usuario import Usuario
from app.models.demanda import Demanda, StatusEnum, PrioridadeEnum, CategoriaEnum
from app.models.comentario import Comentario  # Registra relacionamentos do SQLAlchemy
from app.models.historico import HistoricoStatus
from app.services.auth_service import hash_senha


USUARIOS_SEED = [
    ("Admin FluxoOps", "admin@fluxoops.com", "admin123", True),
    ("Maria Silva", "maria@fluxoops.com", "senha123", False),
    ("João Santos", "joao@fluxoops.com", "senha123", False),
]

# UUIDs das seis demandas originais, preservados do banco existente.
DEMANDAS_SEED = [
    {
        "id": UUID("80fe7607-a2e6-4cc1-8207-7c32dfe91c06"),
        "titulo": "Corrigir erro no login",
        "descricao": "Usuários reportam erro 500 ao tentar logar.",
        "categoria": CategoriaEnum.BUG,
        "prioridade": PrioridadeEnum.CRITICA,
        "status": StatusEnum.EM_ANDAMENTO,
        "responsavel_email": "maria@fluxoops.com",
        "criador_email": "admin@fluxoops.com",
    },
    {
        "id": UUID("9a2bc0bd-6f2d-4cea-9478-dfd8cc3c860b"),
        "titulo": "Implementar exportação CSV",
        "descricao": "Adicionar botão para exportar relatórios em CSV.",
        "categoria": CategoriaEnum.FEATURE,
        "prioridade": PrioridadeEnum.MEDIA,
        "status": StatusEnum.ABERTA,
        "responsavel_email": "joao@fluxoops.com",
        "criador_email": "admin@fluxoops.com",
    },
    {
        "id": UUID("2c40e259-0f1d-4173-a791-7e2e52508be8"),
        "titulo": "Otimizar queries do dashboard",
        "descricao": "Dashboard está lento com muitos dados.",
        "categoria": CategoriaEnum.MELHORIA,
        "prioridade": PrioridadeEnum.ALTA,
        "status": StatusEnum.ABERTA,
        "responsavel_email": "maria@fluxoops.com",
        "criador_email": "joao@fluxoops.com",
    },
    {
        "id": UUID("23c281d2-5919-469c-856c-41a08a743e5e"),
        "titulo": "Configurar CI/CD",
        "descricao": "Criar pipeline de deploy automatizado.",
        "categoria": CategoriaEnum.INFRAESTRUTURA,
        "prioridade": PrioridadeEnum.MEDIA,
        "status": StatusEnum.BLOQUEADA,
        "responsavel_email": None,
        "criador_email": "admin@fluxoops.com",
    },
    {
        "id": UUID("64c933bd-c050-42c0-a6e2-9a52676b4140"),
        "titulo": "Escrever documentação da API",
        "descricao": "Documentar todos os endpoints.",
        "categoria": CategoriaEnum.DOCUMENTACAO,
        "prioridade": PrioridadeEnum.BAIXA,
        "status": StatusEnum.CONCLUIDA,
        "responsavel_email": "joao@fluxoops.com",
        "criador_email": "maria@fluxoops.com",
    },
    {
        "id": UUID("3e701bc4-5810-4c2a-a89a-465400ab05bf"),
        "titulo": "Dúvida sobre permissões",
        "descricao": "Como configurar permissões de admin?",
        "categoria": CategoriaEnum.SUPORTE,
        "prioridade": PrioridadeEnum.BAIXA,
        "status": StatusEnum.CONCLUIDA,
        "responsavel_email": "admin@fluxoops.com",
        "criador_email": "joao@fluxoops.com",
    },
]


def executar_seed():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    usuarios_criados = 0
    demandas_criadas = 0

    try:
        usuarios = {}

        for nome, email, senha, is_admin in USUARIOS_SEED:
            usuario = db.query(Usuario).filter(Usuario.email == email).first()

            if usuario is None:
                usuario = Usuario(
                    nome=nome,
                    email=email,
                    senha_hash=hash_senha(senha),
                    is_admin=is_admin,
                )
                db.add(usuario)
                db.flush()
                usuarios_criados += 1

            usuarios[email] = usuario

        for dados in DEMANDAS_SEED:
            existente = db.get(Demanda, dados["id"])

            if existente is not None:
                continue

            demanda = Demanda(
                id=dados["id"],
                titulo=dados["titulo"],
                descricao=dados["descricao"],
                categoria=dados["categoria"],
                prioridade=dados["prioridade"],
                status=dados["status"],
                responsavel_id=(
                    usuarios[dados["responsavel_email"]].id
                    if dados["responsavel_email"]
                    else None
                ),
                criador_id=usuarios[dados["criador_email"]].id,
            )

            db.add(demanda)
            db.flush()

            db.add(
                HistoricoStatus(
                    demanda_id=demanda.id,
                    status_anterior=None,
                    status_novo=demanda.status.value,
                    alterado_por_id=demanda.criador_id,
                    alterado_em=demanda.criado_em,
                )
            )

            demandas_criadas += 1

        db.commit()

        print("✅ Seed concluído com sucesso!")
        print(f"Usuários criados: {usuarios_criados}")
        print(f"Demandas criadas: {demandas_criadas}")

        if usuarios_criados == 0 and demandas_criadas == 0:
            print("ℹ️ Dados demonstrativos já existentes. Nenhuma alteração realizada.")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    executar_seed()
