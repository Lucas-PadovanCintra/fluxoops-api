
# FluxoOps — Backend API

API REST desenvolvida com **Python, FastAPI e PostgreSQL** para o FluxoOps, uma aplicação Full Stack de gestão colaborativa de demandas.

O sistema permite cadastrar usuários, autenticar com JWT, criar e acompanhar demandas, atribuir responsáveis, registrar comentários, consultar históricos de status e visualizar indicadores em um dashboard.

Este repositório contém o **backend** da aplicação.

**Frontend:** [FluxoOps — React](https://github.com/Lucas-PadovanCintra/fluxoops-frontend)

> Projeto de portfólio desenvolvido para demonstrar habilidades em desenvolvimento Full Stack, APIs REST, autenticação, modelagem de dados e integração entre frontend e backend.

## Tecnologias

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| FastAPI | API REST |
| SQLAlchemy | ORM e persistência |
| PostgreSQL | Banco de dados relacional |
| Pydantic | Validação e serialização |
| JWT (python-jose) | Autenticação |
| Passlib / bcrypt | Hash de senhas |
| Pytest | Testes automatizados |
| Docker / Docker Compose | Arquivos de configuração para containerização |

## Funcionalidades

- Cadastro e autenticação de usuários com JWT.
- Consulta do perfil autenticado e listagem de usuários.
- Criação, listagem, edição e exclusão de demandas.
- Classificação por categoria, prioridade e status.
- Atribuição de responsáveis.
- Filtros na listagem de demandas.
- Comentários associados às demandas.
- Registro e consulta do histórico de alterações de status.
- Indicadores consolidados para o dashboard.
- Endpoint de sugestão de classificação de demandas.
- Documentação interativa da API com Swagger UI e ReDoc.
- Script idempotente para popular o banco com dados demonstrativos.

## Arquitetura

O projeto organiza as responsabilidades em módulos:

```text
fluxoops-backend/
├── app/
│   ├── models/       # Modelos SQLAlchemy
│   ├── schemas/      # Schemas Pydantic
│   ├── routers/      # Endpoints da API
│   ├── services/     # Regras e serviços
│   ├── config.py     # Configurações
│   └── database.py   # Conexão com PostgreSQL
├── tests/            # Testes automatizados
├── main.py           # Inicialização da aplicação
├── seed.py           # Dados demonstrativos
├── requirements.txt  # Dependências
├── .env.example      # Exemplo de configuração
├── Dockerfile
└── docker-compose.yml
```

## Executando localmente

### Pré-requisitos

- Python 3.11 ou versão compatível
- PostgreSQL
- Git

### 1. Clonar o repositório

```bash
git clone https://github.com/Lucas-PadovanCintra/fluxoops-api.git
cd fluxoops-api
```

### 2. Criar e ativar o ambiente virtual

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o PostgreSQL

Crie um banco de dados chamado `fluxoops` ou utilize outro nome, ajustando a variável `DATABASE_URL`.

### 5. Configurar as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o arquivo `.env`:

```dotenv
DATABASE_URL=postgresql://postgres:SUA_SENHA@localhost:5432/fluxoops
SECRET_KEY=SUBSTITUA_POR_UMA_CHAVE_ALEATORIA_SEGURA
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

Para gerar uma chave secreta, você pode executar:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

A variável `SECRET_KEY` é obrigatória. O arquivo `.env` não deve ser enviado ao GitHub.

### 6. Inicializar os dados demonstrativos

```bash
python seed.py
```

O seed cria três usuários e seis demandas demonstrativas, quando ausentes.

O script é **idempotente**: identifica usuários pelo e-mail e demandas por UUIDs fixos. Assim, pode ser executado novamente sem duplicar esses registros ou sobrescrever alterações feitas nos dados existentes.

### 7. Iniciar a API

```bash
uvicorn main:app --reload
```

A API ficará disponível em:

- http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Usuários demonstrativos

| E-mail | Senha | Perfil |
|---|---|---|
| admin@fluxoops.com | admin123 | Administrador |
| maria@fluxoops.com | senha123 | Usuário |
| joao@fluxoops.com | senha123 | Usuário |

Essas credenciais destinam-se exclusivamente ao ambiente local de demonstração.

Também é possível cadastrar novos usuários pelo endpoint de cadastro.

**Atenção:** não utilize essas senhas demonstrativas em uma implantação pública.

## Endpoints principais

### Autenticação

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/api/auth/cadastro` | Cadastrar usuário |
| POST | `/api/auth/login` | Autenticar usuário |
| GET | `/api/auth/me` | Consultar perfil autenticado |
| GET | `/api/auth/usuarios` | Listar usuários |

### Demandas

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/demandas/` | Listar demandas |
| GET | `/api/demandas/{demanda_id}` | Consultar demanda |
| POST | `/api/demandas/` | Criar demanda |
| PUT | `/api/demandas/{demanda_id}` | Atualizar demanda |
| DELETE | `/api/demandas/{demanda_id}` | Excluir demanda |
| GET | `/api/demandas/{demanda_id}/historico` | Consultar histórico |
| POST | `/api/demandas/sugestao` | Sugerir classificação |

### Comentários

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/comentarios/{demanda_id}` | Listar comentários |
| POST | `/api/comentarios/` | Adicionar comentário |

### Dashboard

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/api/dashboard/resumo` | Consultar indicadores gerais |

Consulte o Swagger UI para verificar parâmetros, schemas e exemplos de requisições.


## Testes automatizados

O backend possui testes automatizados com **Pytest**, cobrindo autenticação, gerenciamento de demandas e sugestão de classificação.

A suíte utiliza um banco PostgreSQL separado do banco principal, evitando alterações nos dados da aplicação durante os testes.

### Preparação do ambiente de testes

Com o PostgreSQL em execução e as variáveis de ambiente configuradas, crie um banco chamado `fluxoops_test`.

É necessário que o usuário configurado em `DATABASE_URL` tenha permissão para criar e excluir tabelas nesse banco.

**Importante:** a configuração atual dos testes espera que o banco principal se chame `fluxoops` e que o banco de testes se chame `fluxoops_test`.

O banco `fluxoops_test` é exclusivo para testes: suas tabelas são criadas e removidas automaticamente durante a execução. Não armazene dados importantes nele.

### Executando os testes

Com o ambiente virtual ativado:

```bash
python -m pytest -v
```

Ou, para uma saída resumida:

```bash
python -m pytest -q --disable-warnings
```

### Resultado da validação

Na última execução local, a suíte apresentou:

- 9 testes aprovados.
- 0 testes com falha.
- Banco de testes PostgreSQL isolado.

Os testes cobrem cadastro, login, proteção de endpoints, criação e listagem de demandas e sugestão de classificação.

Algumas dependências ainda emitem avisos de depreciação, que não impediram a execução dos testes.

## Docker

O repositório também inclui `Dockerfile` e `docker-compose.yml` para execução em containers.

Esses arquivos estão disponíveis como configuração inicial, mas o fluxo com Docker Compose ainda não foi validado nesta versão. O procedimento local descrito acima é o caminho utilizado durante o desenvolvimento.

## Frontend

A interface do FluxoOps foi desenvolvida com **React, TypeScript e Vite**.

O frontend consome esta API para autenticação, gerenciamento de demandas, comentários, histórico e indicadores do dashboard.

Repositório: [fluxoops-frontend](https://github.com/Lucas-PadovanCintra/fluxoops-frontend)

## Possíveis melhorias futuras

- Recuperação de senha e confirmação de e-mail.
- Controle de acesso mais granular por perfil.
- Rate limiting e proteções adicionais para implantação pública.
- Migrações de banco com Alembic.
- Pipeline de integração contínua.
- Notificações e atualizações em tempo real.
- Deploy público da aplicação.

---

**FluxoOps** — Projeto de portfólio Full Stack com Python, FastAPI, PostgreSQL, React e TypeScript.
