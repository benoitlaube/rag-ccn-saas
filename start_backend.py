#!/usr/bin/env python3
"""
Script de démarrage du backend RAG CCN
"""

import uvicorn
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

if __name__ == "__main__":
    # Configuration du serveur
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    
    print("🚀 Démarrage du backend RAG CCN...")
    print(f"   📍 Host: {host}")
    print(f"   🔌 Port: {port}")
    print(f"   🐛 Debug: {debug}")
    print(f"   📚 API Docs: http://{host}:{port}/docs")
    print(f"   🔍 Health Check: http://{host}:{port}/health")
    
    # Démarrer le serveur
    uvicorn.run(
        "backend.main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info"
    ) 