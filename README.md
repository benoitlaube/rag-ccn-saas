# RAG CCN - SaaS Conventions Collectives

Un système RAG (Retrieval-Augmented Generation) SaaS spécialisé dans les conventions collectives françaises, utilisant l'API Légifrance (PISTE).

## 🎯 Objectif Business

Produire un SaaS où chaque client s'abonne pour :
- **RAG Paie** (BOSS, URSSAF, Service-Public) - *Module à venir*
- **RAG CCN** (une ou plusieurs conventions collectives au choix)
- Facturation mensuelle automatisée via Stripe

## 🏗️ Architecture

```
RAG_CCN/
├── backend/                 # API FastAPI
│   ├── api/                # Endpoints API
│   ├── models/             # Modèles de données
│   └── utils/              # Utilitaires
├── frontend/               # Interface web
│   ├── static/             # CSS, JS, assets
│   └── templates/          # Templates HTML
├── data/                   # Données CCN
│   └── ccn_example/        # Exemple de CCN
├── scripts/                # Scripts de traitement
└── requirements.txt        # Dépendances Python
```

## 🚀 Installation

### Prérequis
- Python 3.9+
- Node.js 16+ (pour le frontend)
- Compte API Légifrance (PISTE)
- Compte Stripe

### 1. Configuration des clés API

Créer le fichier `.env` à la racine :

```bash
# API Légifrance (PISTE)
LEGIFRANCE_API_KEY=votre_cle_api_legifrance

# Stripe
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLISHABLE_KEY=pk_test_...
STRIPE_WEBHOOK_SECRET=whsec_...

# JWT
JWT_SECRET_KEY=votre_secret_jwt_super_securise

# Base de données vectorielle
VECTOR_DB_PATH=./data/vector_db
```

### 2. Installation des dépendances

```bash
# Backend
pip install -r requirements.txt

# Frontend (si nécessaire)
cd frontend && npm install
```

### 3. Lancement

```bash
# Backend
python start_backend.py

# Frontend (dans un autre terminal)
python start_frontend.py
```

## 📋 Fonctionnalités

### Authentification
- Inscription/Connexion par email + mot de passe
- Authentification OTP (optionnel)
- JWT pour la gestion des sessions

### Gestion des CCN
- Sélection des conventions collectives par IDCC
- Chatbots dédiés par CCN
- Réponses limitées au contenu de la CCN choisie

### Facturation
- Abonnement mensuel par CCN
- Intégration Stripe Checkout
- Portail de facturation Stripe

## 🔧 Scripts de traitement

### Ajouter une nouvelle CCN

```bash
# 1. Télécharger la CCN
python scripts/fetch_ccn.py --idcc 1234

# 2. Traiter et chunker
python scripts/process_ccn.py --idcc 1234

# 3. Vectoriser
python scripts/vectorize_ccn.py --idcc 1234
```

### Supprimer une CCN

```bash
python scripts/remove_ccn.py --idcc 1234
```

## 🎨 Interface

Interface de type ChatGPT avec :
- Design moderne et responsive
- Onglets par CCN
- Zone de chat dédiée
- Gestion des abonnements

## 🔒 Sécurité

- Authentification JWT
- Variables d'environnement pour les secrets
- Validation des entrées
- Rate limiting

## 📊 Déploiement

### Local
```bash
python start_backend.py
python start_frontend.py
```

### Loveable
Instructions de déploiement sur Loveable à venir.

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature
3. Commit les changements
4. Push vers la branche
5. Ouvrir une Pull Request

## 📄 Licence

Propriétaire - Tous droits réservés 