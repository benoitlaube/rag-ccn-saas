#!/bin/bash

# Script de déploiement pour Loveable
echo "🚀 Déploiement RAG CCN sur Loveable"
echo "=================================="

# Vérification des prérequis
echo "📋 Vérification des prérequis..."

# Vérifier Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé"
    exit 1
fi

# Vérifier Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose n'est pas installé"
    exit 1
fi

echo "✅ Prérequis vérifiés"

# Configuration de l'environnement
echo "🔧 Configuration de l'environnement..."

# Créer les dossiers nécessaires
mkdir -p logs ssl data/vector_db/collections data/vector_db/embeddings

# Vérifier le fichier .env.production
if [ ! -f .env.production ]; then
    echo "❌ Fichier .env.production manquant"
    echo "   Copiez .env vers .env.production et configurez les variables de production"
    exit 1
fi

echo "✅ Environnement configuré"

# Build des images
echo "🔨 Build des images Docker..."
docker-compose build

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors du build"
    exit 1
fi

echo "✅ Images construites"

# Démarrage des services
echo "🚀 Démarrage des services..."
docker-compose up -d

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors du démarrage"
    exit 1
fi

echo "✅ Services démarrés"

# Vérification de la santé
echo "🏥 Vérification de la santé des services..."

# Attendre que les services soient prêts
sleep 10

# Vérifier le backend
if curl -f http://localhost:8000/health > /dev/null 2>&1; then
    echo "✅ Backend opérationnel"
else
    echo "❌ Backend non accessible"
    docker-compose logs backend
    exit 1
fi

# Vérifier le frontend
if curl -f http://localhost > /dev/null 2>&1; then
    echo "✅ Frontend opérationnel"
else
    echo "❌ Frontend non accessible"
    docker-compose logs frontend
    exit 1
fi

echo "🎉 Déploiement réussi !"
echo ""
echo "📊 Services disponibles :"
echo "   - Frontend : http://localhost"
echo "   - API : http://localhost:8000"
echo "   - Documentation API : http://localhost:8000/docs"
echo ""
echo "🔍 Logs :"
echo "   - docker-compose logs -f"
echo ""
echo "🛑 Arrêt :"
echo "   - docker-compose down"
