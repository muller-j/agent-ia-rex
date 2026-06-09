from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.infrastructure.api.auth_router import router as auth_router
from app.infrastructure.database.connection import engine
from app.infrastructure.database.models import Base

# Création des tables au démarrage
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Auth API",
    description="Système d'authentification JWT",
    version="1.0.0",
)

# Configuration CORS pour le frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok"}
