FROM python:3.11-slim

# Installation des dépendances système
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copie des dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source
COPY backend/ ./backend/
COPY data/ ./data/
COPY scripts/ ./scripts/

# Copie des fichiers de configuration
COPY .env.production .env

# Création des dossiers nécessaires
RUN mkdir -p ./data/vector_db/collections ./data/vector_db/embeddings

# Exposition du port
EXPOSE 8000

# Commande de démarrage
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
