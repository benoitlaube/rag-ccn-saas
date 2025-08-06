# 🚀 Guide de Démarrage Rapide - RAG CCN

Ce guide vous permettra de démarrer rapidement le système RAG CCN en quelques minutes.

## 📋 Prérequis

- Python 3.9+
- pip (gestionnaire de paquets Python)

## ⚡ Installation Express

### 1. Installation des dépendances

```bash
# Installer les dépendances Python
pip install -r requirements.txt
```

### 2. Configuration des variables d'environnement

```bash
# Copier le fichier d'exemple
cp env.example .env

# Éditer le fichier .env avec vos clés API
# Pour le développement, vous pouvez laisser les valeurs par défaut
```

### 3. Initialisation du système

```bash
# Initialiser le système avec l'exemple de CCN
python scripts/init_example.py
```

### 4. Démarrage des services

```bash
# Terminal 1 - Backend API
python start_backend.py

# Terminal 2 - Frontend (optionnel)
python start_frontend.py
```

## 🧪 Test du système

### Utilisateur de test créé automatiquement :
- **Email** : `test@example.com`
- **Mot de passe** : `password123`
- **CCN abonnée** : Services Numériques (IDCC: 0015)

### URLs de test :
- **API Documentation** : http://localhost:8000/docs
- **Health Check** : http://localhost:8000/health
- **Frontend** : http://localhost:3000

## 🔧 Test de l'API

### 1. Connexion utilisateur

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

### 2. Poser une question sur la CCN

```bash
# Remplacer YOUR_TOKEN par le token obtenu lors de la connexion
curl -X POST "http://localhost:8000/chat/ask" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Quelle est la durée légale du travail ?",
    "idcc": "0015"
  }'
```

## 📚 Fonctionnalités disponibles

### ✅ Fonctionnel dès le démarrage :
- Authentification JWT
- Base de données JSON (développement)
- Base vectorielle ChromaDB
- API REST complète
- Exemple de CCN avec 10 articles
- Utilisateur de test

### 🔄 À configurer pour la production :
- Clé API Légifrance (PISTE)
- Clés API Stripe
- Base de données PostgreSQL
- Frontend complet

## 🛠️ Scripts utiles

### Ajouter une nouvelle CCN :

```bash
# 1. Télécharger la CCN
python scripts/fetch_ccn.py --idcc 1234

# 2. Traiter et chunker
python scripts/process_ccn.py --idcc 1234

# 3. Vectoriser
python scripts/vectorize_ccn.py --idcc 1234
```

### Lister les CCN vectorisées :

```bash
python scripts/vectorize_ccn.py --list
```

### Supprimer une CCN :

```bash
python scripts/vectorize_ccn.py --remove 1234
```

## 🐛 Dépannage

### Problème de dépendances :
```bash
# Réinstaller les dépendances
pip install -r requirements.txt --force-reinstall
```

### Problème de base de données :
```bash
# Supprimer et recréer les bases
rm -rf data/db data/vector_db
python scripts/init_example.py
```

### Problème de port déjà utilisé :
```bash
# Changer le port dans .env
PORT=8001
```

## 📞 Support

Pour toute question ou problème :
1. Consulter la documentation API : http://localhost:8000/docs
2. Vérifier les logs du serveur
3. Consulter le README.md principal

---

**🎉 Félicitations ! Votre système RAG CCN est opérationnel !** 