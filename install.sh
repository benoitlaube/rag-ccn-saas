#!/bin/bash

# Script d'installation automatique pour RAG CCN
# Usage: ./install.sh

set -e  # Arrêter en cas d'erreur

echo "🚀 Installation du système RAG CCN"
echo "=================================="

# Vérifier Python
echo "📋 Vérification de Python..."
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ Python n'est pas installé. Veuillez installer Python 3.9+"
    exit 1
fi

echo "✅ Python trouvé: $($PYTHON_CMD --version)"

# Vérifier pip
echo "📦 Vérification de pip..."
if ! $PYTHON_CMD -m pip --version &> /dev/null; then
    echo "❌ pip n'est pas installé. Veuillez installer pip"
    exit 1
fi

echo "✅ pip trouvé"

# Créer un environnement virtuel (optionnel)
read -p "🤔 Voulez-vous créer un environnement virtuel ? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🔧 Création de l'environnement virtuel..."
    $PYTHON_CMD -m venv venv
    source venv/bin/activate
    echo "✅ Environnement virtuel créé et activé"
fi

# Installer les dépendances
echo "📥 Installation des dépendances Python..."
$PYTHON_CMD -m pip install --upgrade pip
$PYTHON_CMD -m pip install -r requirements.txt

echo "✅ Dépendances installées"

# Créer le fichier .env s'il n'existe pas
if [ ! -f .env ]; then
    echo "🔧 Création du fichier .env..."
    cp env.example .env
    echo "✅ Fichier .env créé (à configurer selon vos besoins)"
else
    echo "✅ Fichier .env déjà existant"
fi

# Initialiser le système
echo "🎯 Initialisation du système..."
$PYTHON_CMD scripts/init_example.py

echo ""
echo "🎉 Installation terminée avec succès !"
echo "======================================"
echo ""
echo "📋 Prochaines étapes :"
echo "1. Configurer les clés API dans le fichier .env (voir API_KEYS_GUIDE.md)"
echo "2. Lancer le backend : $PYTHON_CMD start_backend.py"
echo "3. Lancer le frontend : $PYTHON_CMD start_frontend.py"
echo ""
echo "🔗 URLs utiles :"
echo "- API Docs : http://localhost:8000/docs"
echo "- Frontend : http://localhost:3000"
echo ""
echo "👤 Utilisateur de test :"
echo "- Email : test@example.com"
echo "- Mot de passe : password123"
echo ""
echo "📚 Documentation :"
echo "- Guide rapide : QUICKSTART.md"
echo "- Guide des clés API : API_KEYS_GUIDE.md"
echo "- Documentation complète : README.md" 