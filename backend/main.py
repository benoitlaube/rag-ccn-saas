from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv

from .api import auth_router, chat_router, ccn_router, billing_router
from .utils.database import init_db
from backend.utils.simple_vector_db import init_vector_db

# Charger les variables d'environnement
load_dotenv()

# Créer l'application FastAPI
app = FastAPI(
    title="RAG CCN API",
    description="API pour le système RAG des conventions collectives",
    version="1.0.0"
)

# Configuration CORS
origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialiser les bases de données
@app.on_event("startup")
async def startup_event():
    """Événement de démarrage de l'application"""
    try:
        init_db()
        init_vector_db()
        print("✅ Bases de données initialisées")
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation des bases de données: {e}")

# Routes de base
@app.get("/")
async def root():
    """Route racine"""
    return {
        "message": "RAG CCN API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Vérification de l'état de l'API"""
    return {
        "status": "healthy",
        "database": "connected",
        "vector_db": "connected"
    }

# Inclure les routers
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(ccn_router)
app.include_router(billing_router)

# Gestionnaire d'erreurs global
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Gestionnaire d'erreurs global"""
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Erreur interne du serveur",
            "error": str(exc)
        }
    )

if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    ) 