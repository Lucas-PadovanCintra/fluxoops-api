"""Script para popular o banco com dados iniciais."""
from app.database import SessionLocal, engine, Base
from app.models.usuario import Usuario
from app.models.demanda import Demanda, StatusEnum, PrioridadeEnum, CategoriaEnum
from app.models.comentario import Comentario
from app.models.historico import HistoricoStatus
from app.services.auth_service import hash_senha

Base.metadata.create_all(bind=engine)

db = SessionLocal()

# Criar usuários
admin = Usuario(nome="Admin FluxoOps", email="admin@fluxoops.com", senha_hash=hash_senha("admin123"), is_admin=True)
user1 = Usuario(nome="Maria Silva", email="maria@fluxoops.com", senha_hash=hash_senha("senha123"))
user2 = Usuario(nome="João Santos", email="joao@fluxoops.com", senha_hash=hash_senha("senha123"))

db.add_all([admin, user1, user2])
db.commit()
db.refresh(admin)
db.refresh(user1)
db.refresh(user2)

# Criar demandas
demandas_data = [
    {"titulo": "Corrigir erro no login", "descricao": "Usuários reportam erro 500 ao tentar logar.", "categoria": CategoriaEnum.BUG, "prioridade": PrioridadeEnum.CRITICA, "status": StatusEnum.EM_ANDAMENTO, "responsavel_id": user1.id, "criador_id": admin.id},
    {"titulo": "Implementar exportação CSV", "descricao": "Adicionar botão para exportar relatórios em CSV.", "categoria": CategoriaEnum.FEATURE, "prioridade": PrioridadeEnum.MEDIA, "status": StatusEnum.ABERTA, "responsavel_id": user2.id, "criador_id": admin.id},
    {"titulo": "Otimizar queries do dashboard", "descricao": "Dashboard está lento com muitos dados.", "categoria": CategoriaEnum.MELHORIA, "prioridade": PrioridadeEnum.ALTA, "status": StatusEnum.ABERTA, "responsavel_id": user1.id, "criador_id": user2.id},
    {"titulo": "Configurar CI/CD", "descricao": "Criar pipeline de deploy automatizado.", "categoria": CategoriaEnum.INFRAESTRUTURA, "prioridade": PrioridadeEnum.MEDIA, "status": StatusEnum.BLOQUEADA, "responsavel_id": None, "criador_id": admin.id},
    {"titulo": "Escrever documentação da API", "descricao": "Documentar todos os endpoints.", "categoria": CategoriaEnum.DOCUMENTACAO, "prioridade": PrioridadeEnum.BAIXA, "status": StatusEnum.CONCLUIDA, "responsavel_id": user2.id, "criador_id": user1.id},
    {"titulo": "Dúvida sobre permissões", "descricao": "Como configurar permissões de admin?", "categoria": CategoriaEnum.SUPORTE, "prioridade": PrioridadeEnum.BAIXA, "status": StatusEnum.CONCLUIDA, "responsavel_id": admin.id, "criador_id": user2.id},
]

for d in demandas_data:
    demanda = Demanda(**d)
    db.add(demanda)

db.commit()
print("✅ Seed concluído! Dados iniciais inseridos.")
print("\nUsuários criados:")
print("  admin@fluxoops.com / admin123 (admin)")
print("  maria@fluxoops.com / senha123")
print("  joao@fluxoops.com / senha123")
