
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

# Carrega as configurações locais antes de importar a aplicação.
load_dotenv(Path(__file__).resolve().parents[1] / ".env")

database_url = os.environ.get("DATABASE_URL")

if not database_url:
    raise RuntimeError("DATABASE_URL não configurada.")

url = make_url(database_url)

if url.get_backend_name() != "postgresql":
    raise RuntimeError("Os testes exigem PostgreSQL.")

if url.database != "fluxoops":
    raise RuntimeError(
        "Banco de origem inesperado. Esperado: fluxoops."
    )

# Altera apenas o nome do banco, preservando host e credenciais.
test_url = url.set(database="fluxoops_test")

# Confirma que o banco de testes realmente existe.
test_engine = create_engine(test_url)

with test_engine.connect() as conn:
    banco = conn.execute(text("SELECT current_database()")).scalar()

    if banco != "fluxoops_test":
        raise RuntimeError(
            f"Conexão insegura: banco encontrado = {banco}"
        )

# Configura o banco de testes antes de importar main.py.
os.environ["DATABASE_URL"] = test_url.render_as_string(
    hide_password=False
)

from app.database import Base, get_db
from main import app

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)


@pytest.fixture(autouse=True)
def setup_db():
    # Proteção adicional antes de criar ou excluir tabelas.
    with test_engine.connect() as conn:
        banco = conn.execute(
            text("SELECT current_database()")
        ).scalar()

    if banco != "fluxoops_test":
        raise RuntimeError("Operação bloqueada: banco incorreto.")

    Base.metadata.create_all(bind=test_engine)

    yield

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def db():
    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db):
    def override_get_db():
        yield db

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
