from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import auth, demandas, comentarios, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FluxoOps API",
    description="Sistema de gestão de demandas e solicitações internas",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://localhost:3000",
    "http://localhost:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Autenticação"])
app.include_router(demandas.router, prefix="/api/demandas", tags=["Demandas"])
app.include_router(comentarios.router, prefix="/api/comentarios", tags=["Comentários"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])

@app.get("/")
def root():
    return {"message": "FluxoOps API v1.0"}
