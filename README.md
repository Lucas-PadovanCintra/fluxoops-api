# FluxoOps - Backend API

API backend para um sistema de gestão de demandas internas (FluxoOps), desenvolvida com FastAPI.

Este projeto demonstra a construção de uma aplicação backend completa com:
- arquitetura em camadas (routers, services, models, schemas)
- autenticação com JWT
- integração com banco de dados PostgreSQL
- testes automatizados com Pytest
- documentação interativa com Swagger

Projeto desenvolvido como parte de portfólio para vagas de Desenvolvedor Full Stack / Backend.

## 🚀 Stack Tecnológica

| Tecnologia | Uso |
|---|---|
| **Python 3.11** | Linguagem principal |
| **FastAPI** | Framework web / API REST |
| **SQLAlchemy** | ORM para banco de dados |
| **PostgreSQL** | Banco de dados relacional |
| **JWT (python-jose)** | Autenticação |
| **Passlib + bcrypt** | Hash de senhas |
| **Pydantic** | Validação de dados |
| **Pytest** | Testes automatizados |
| **Docker** | Containerização |

## 📁 Estrutura de Pastas

```
fluxoops-backend/
├── main.py                 # Entry point da aplicação
├── requirements.txt        # Dependências Python
├── seed.py                 # Script para dados iniciais
├── Dockerfile              # Container da API
├── docker-compose.yml      # Orquestração (API + DB)
├── .env.example            # Variáveis de ambiente
├── app/
│   ├── config.py           # Configurações
│   ├── database.py         # Conexão com banco
│   ├── models/
│   │   ├── usuario.py      # Modelo de usuário
│   │   ├── demanda.py      # Modelo de demanda
│   │   ├── comentario.py   # Modelo de comentário
│   │   └── historico.py    # Modelo de histórico de status
│   ├── schemas/
│   │   ├── usuario.py      # Schemas de usuário (Pydantic)
│   │   ├── demanda.py      # Schemas de demanda
│   │   └── comentario.py   # Schemas de comentário
│   ├── services/
│   │   ├── auth_service.py     # Lógica de autenticação
│   │   └── sugestao_service.py # Sugestão inteligente
│   └── routers/
│       ├── auth.py         # Endpoints de autenticação
│       ├── demandas.py     # Endpoints de demandas
│       ├── comentarios.py  # Endpoints de comentários
│       └── dashboard.py    # Endpoints do dashboard
└── tests/
    ├── conftest.py         # Configuração de testes
    ├── test_auth.py        # Testes de autenticação
    ├── test_demandas.py    # Testes de demandas
    └── test_sugestao.py    # Testes de sugestão
```

## ⚡ Como Rodar Localmente

### Com Docker (recomendado)

```bash
docker-compose up --build
```

A API estará disponível em `http://localhost:8000`

### Sem Docker

1. Crie um ambiente virtual:
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

3. Configure o banco PostgreSQL e crie o arquivo `.env`:
```bash
cp .env.example .env
# Edite o .env com suas configurações
```

4. Rode a aplicação:
```bash
uvicorn main:app --reload
```

5. Popule o banco com dados iniciais:
```bash
python seed.py
```

## 🔑 Variáveis de Ambiente

| Variável | Descrição | Padrão |
|---|---|---|
| `DATABASE_URL` | URL de conexão PostgreSQL | `postgresql://postgres:postgres@localhost:5432/fluxoops` |
| `SECRET_KEY` | Chave secreta para JWT | `dev-secret-key` |
| `ALGORITHM` | Algoritmo JWT | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Expiração do token | `60` |

## 📡 Endpoints Principais

### Autenticação
| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/auth/cadastro` | Criar conta |
| POST | `/api/auth/login` | Fazer login |
| GET | `/api/auth/me` | Perfil do usuário logado |
| GET | `/api/auth/usuarios` | Listar usuários |

### Demandas
| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/demandas/` | Listar demandas (com filtros) |
| GET | `/api/demandas/{id}` | Detalhes de uma demanda |
| POST | `/api/demandas/` | Criar demanda |
| PUT | `/api/demandas/{id}` | Atualizar demanda |
| DELETE | `/api/demandas/{id}` | Excluir demanda |
| POST | `/api/demandas/sugestao?texto=...` | Sugestão inteligente |

### Comentários
| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/comentarios/{demanda_id}` | Listar comentários |
| POST | `/api/comentarios/` | Adicionar comentário |

### Dashboard
| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/dashboard/resumo` | Indicadores gerais |

## 📖 Documentação Interativa

Após rodar a API, acesse:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Testes

```bash
pytest -v
```

## 👤 Usuários de Teste (Seed)

| Email | Senha | Perfil |
|---|---|---|
| admin@fluxoops.com | admin123 | Admin |
| maria@fluxoops.com | senha123 | Usuário |
| joao@fluxoops.com | senha123 | Usuário |

## 🚀 Sugestões de Deploy

- **Backend**: Railway, Render, Fly.io, ou AWS EC2
- **Banco de dados**: Railway PostgreSQL, Supabase, ou Neon
- **Frontend**: Vercel, Netlify, ou Cloudflare Pages

## 💡 Melhorias Futuras

- [ ] Integração com OpenAI para sugestões inteligentes
- [ ] Notificações por email
- [ ] Upload de arquivos nas demandas
- [ ] Relatórios em PDF
- [ ] WebSockets para atualizações em tempo real
- [ ] Rate limiting
- [ ] Cache com Redis
- [ ] Logs estruturados
- [ ] Alembic migrations
- [ ] RBAC mais granular

---

**Desenvolvido como projeto de portfólio Full Stack** | Python · FastAPI · PostgreSQL · React
