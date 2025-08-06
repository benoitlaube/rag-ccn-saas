# 🚀 Guide de Déploiement - Loveable

## 🎯 **Objectif**
Déployer votre SaaS RAG CCN avec facturation Stripe sur Loveable.

## ✅ **État Actuel**
- ✅ **Backend FastAPI** : Prêt
- ✅ **6 CCN importantes** : Indexées et fonctionnelles
- ✅ **Facturation Stripe** : Configurée et testée
- ✅ **Base de données** : JSON + Vector DB
- ✅ **Authentification** : JWT
- ⏳ **Déploiement** : À configurer

## 📋 **Étapes de Déploiement**

### 1. **Préparation du Projet**

#### **Structure de Déploiement**
```
RAG_CCN/
├── backend/           # API FastAPI
├── frontend/          # Interface web
├── data/             # Données CCN
├── scripts/          # Scripts utilitaires
├── requirements.txt  # Dépendances Python
├── .env              # Variables d'environnement
├── Dockerfile        # Containerisation
└── docker-compose.yml # Orchestration
```

#### **Fichiers de Configuration**
- `Dockerfile` : Containerisation du backend
- `docker-compose.yml` : Orchestration complète
- `nginx.conf` : Configuration du serveur web
- `.env.production` : Variables de production

### 2. **Configuration Loveable**

#### **Variables d'Environnement de Production**
```env
# Stripe (Production)
STRIPE_SECRET_KEY=sk_live_votre_cle_secrete_production
STRIPE_PUBLISHABLE_KEY=pk_live_votre_cle_publique_production
STRIPE_WEBHOOK_SECRET=whsec_votre_webhook_secret_production

# Base de données (PostgreSQL recommandé)
DATABASE_URL=postgresql://user:password@host:port/dbname

# JWT (Production)
JWT_SECRET_KEY=secret_jwt_production_super_securise_64_caracteres
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# Configuration serveur
HOST=0.0.0.0
PORT=8000
DEBUG=False

# CORS (Production)
ALLOWED_ORIGINS=https://votre-domaine.com,https://www.votre-domaine.com
```

### 3. **Containerisation**

#### **Dockerfile pour le Backend**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
COPY data/ ./data/
COPY .env.production .env

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### **docker-compose.yml**
```yaml
version: '3.8'

services:
  backend:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - STRIPE_SECRET_KEY=${STRIPE_SECRET_KEY}
    volumes:
      - ./data:/app/data
    restart: unless-stopped

  frontend:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./frontend:/usr/share/nginx/html
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - backend
    restart: unless-stopped

  postgres:
    image: postgres:15
    environment:
      - POSTGRES_DB=rag_ccn
      - POSTGRES_USER=rag_user
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

volumes:
  postgres_data:
```

### 4. **Migration Base de Données**

#### **PostgreSQL (Recommandé pour Production)**
- Migration depuis JSON vers PostgreSQL
- Indexation des CCN dans la base vectorielle
- Sauvegarde automatique

#### **Script de Migration**
```python
# scripts/migrate_to_postgres.py
import psycopg2
from backend.utils.database import get_db

def migrate_data():
    """Migre les données JSON vers PostgreSQL"""
    # Migration des utilisateurs
    # Migration des CCN
    # Migration des abonnements
    pass
```

### 5. **Configuration SSL/HTTPS**

#### **Certificats SSL**
- Certificats Let's Encrypt automatiques
- Configuration HTTPS obligatoire pour Stripe
- Redirection HTTP vers HTTPS

#### **nginx.conf**
```nginx
server {
    listen 80;
    server_name votre-domaine.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name votre-domaine.com;
    
    ssl_certificate /etc/letsencrypt/live/votre-domaine.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/votre-domaine.com/privkey.pem;
    
    location / {
        root /usr/share/nginx/html;
        try_files $uri $uri/ /index.html;
    }
    
    location /api/ {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 6. **Configuration Stripe Production**

#### **Webhooks de Production**
- URL : `https://votre-domaine.com/webhook/stripe`
- Événements : `checkout.session.completed`, `invoice.payment_succeeded`
- Signature vérification activée

#### **Clés de Production**
- Migration depuis les clés de test
- Configuration des produits Stripe
- Test des paiements en production

### 7. **Monitoring et Logs**

#### **Logs**
- Logs d'application
- Logs d'erreurs
- Monitoring des performances

#### **Métriques**
- Nombre d'utilisateurs
- Utilisation des CCN
- Revenus Stripe
- Performance de recherche

## 🚀 **Déploiement sur Loveable**

### **Étape 1 : Préparation**
1. Créer un compte Loveable
2. Configurer le domaine
3. Préparer les certificats SSL

### **Étape 2 : Upload du Code**
1. Upload du projet via Git ou interface
2. Configuration des variables d'environnement
3. Build des containers

### **Étape 3 : Configuration**
1. Configuration de la base de données
2. Migration des données
3. Configuration des webhooks Stripe

### **Étape 4 : Tests**
1. Tests de l'API
2. Tests de facturation
3. Tests de recherche CCN

## 🎯 **Checklist de Déploiement**

### **✅ Pré-déploiement**
- [ ] Code testé localement
- [ ] Variables d'environnement configurées
- [ ] Base de données préparée
- [ ] Certificats SSL obtenus

### **✅ Déploiement**
- [ ] Upload du code
- [ ] Build des containers
- [ ] Configuration des services
- [ ] Migration des données

### **✅ Post-déploiement**
- [ ] Tests de fonctionnalité
- [ ] Tests de facturation
- [ ] Monitoring configuré
- [ ] Sauvegarde configurée

## 💰 **Coûts Estimés**

### **Loveable**
- **Plan de base** : ~20-50€/mois
- **Domaine** : ~10-15€/an
- **SSL** : Gratuit (Let's Encrypt)

### **Stripe**
- **Commission** : 2.9% + 0.30€ par transaction
- **Pas de frais mensuels**

### **Total Estimé**
- **Infrastructure** : ~30-60€/mois
- **Commission Stripe** : 2.9% des revenus

## 🎉 **Félicitations !**

Votre SaaS RAG CCN sera bientôt en ligne sur Loveable !

**Prochaine étape : Lancement commercial** 🚀
