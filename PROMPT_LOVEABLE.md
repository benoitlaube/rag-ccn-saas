# 🚀 Prompt pour Loveable - Déploiement RAG CCN

## 📋 **Instructions pour Loveable**

### **1. Création du Projet**
```
Nom du projet: RAG CCN - Conventions Collectives Intelligentes
Description: SaaS RAG spécialisé dans les conventions collectives françaises avec facturation Stripe
Type: Application web
```

### **2. Upload des Fichiers**
**Structure à uploader :**
```
RAG_CCN/
├── frontend/
│   ├── index.html          # Page d'accueil
│   ├── styles.css          # Styles CSS
│   └── script.js           # JavaScript
├── backend/                # API FastAPI
├── data/                   # Données CCN
├── scripts/                # Scripts utilitaires
├── requirements.txt        # Dépendances Python
├── Dockerfile             # Containerisation
├── docker-compose.yml     # Orchestration
├── nginx.conf             # Configuration serveur
├── deploy.sh              # Script de déploiement
└── .env.production        # Variables d'environnement
```

### **3. Configuration Loveable**

#### **Variables d'Environnement à Configurer :**
```env
# Stripe (Production)
STRIPE_SECRET_KEY=sk_live_votre_cle_secrete_production
STRIPE_PUBLISHABLE_KEY=pk_live_votre_cle_publique_production
STRIPE_WEBHOOK_SECRET=whsec_votre_webhook_secret_production
STRIPE_PRICE_PER_CCN=2999

# JWT (Production)
JWT_SECRET_KEY=secret_jwt_production_super_securise_au_moins_64_caracteres
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# API Légifrance
LEGIFRANCE_CLIENT_ID=efbc8cca-585d-47a3-830b-b70c0489c479
LEGIFRANCE_CLIENT_SECRET=d79f52b6-6c3a-4bb8-8dc5-fb7a85777e38

# Configuration serveur
HOST=0.0.0.0
PORT=8000
DEBUG=False
ALLOWED_ORIGINS=https://votre-domaine.com

# Base de données
DB_PASSWORD=votre_mot_de_passe_postgres_securise
```

#### **Configuration du Domaine :**
- **Domaine principal** : votre-domaine.com
- **SSL** : Activer automatiquement
- **Redirection** : HTTP vers HTTPS

### **4. Build et Déploiement**

#### **Commande de Build :**
```bash
# Installer les dépendances
pip install -r requirements.txt

# Build Docker (si utilisé)
docker-compose build

# Démarrer les services
docker-compose up -d
```

#### **Points d'Entrée :**
- **Frontend** : Port 80/443 (Nginx)
- **Backend API** : Port 8000 (FastAPI)
- **Documentation API** : /docs

### **5. Fonctionnalités du Site**

#### **Page d'Accueil :**
- ✅ Présentation du service RAG CCN
- ✅ Démo interactive du chat
- ✅ Fonctionnalités principales
- ✅ Grille tarifaire (1, 3, 6 CCN)

#### **Authentification :**
- ✅ Modal d'inscription/connexion
- ✅ JWT tokens sécurisés
- ✅ Gestion des sessions

#### **Dashboard Utilisateur :**
- ✅ Liste des CCN souscrites
- ✅ Interface de chat par CCN
- ✅ Sélection de CCN pour questions
- ✅ Gestion des abonnements

#### **Facturation Stripe :**
- ✅ Intégration Checkout Stripe
- ✅ Sélection de CCN avant paiement
- ✅ Webhooks pour automatisation
- ✅ Portail client Stripe

### **6. Test Post-Déploiement**

#### **Tests Fonctionnels :**
1. **Inscription utilisateur** : Créer un compte
2. **Sélection CCN** : Choisir 1-3 CCN
3. **Paiement Stripe** : Tester le checkout
4. **Chat RAG** : Poser des questions
5. **Gestion abonnements** : Accéder au portail

#### **Tests Techniques :**
1. **API Endpoints** : /health, /docs
2. **Base de données** : Vérifier les données
3. **SSL/HTTPS** : Certificats valides
4. **Performance** : Temps de réponse

### **7. Monitoring et Maintenance**

#### **Logs à Surveiller :**
- Logs d'application FastAPI
- Logs Nginx (accès/erreurs)
- Logs Stripe (webhooks)
- Logs base de données

#### **Métriques Clés :**
- Nombre d'utilisateurs actifs
- Utilisation des CCN
- Revenus Stripe
- Performance de recherche

### **8. Support et Documentation**

#### **Fichiers de Documentation :**
- `README.md` : Guide d'installation
- `GUIDE_DEPLOIEMENT_LOVEABLE.md` : Déploiement détaillé
- `API_KEYS_GUIDE.md` : Configuration des clés
- `RESUME_ETAPE_4_DEPLOIEMENT.md` : Résumé complet

#### **Scripts Utilitaires :**
- `deploy.sh` : Déploiement automatisé
- `test_system.py` : Tests complets
- `init_system.py` : Initialisation système

---

## 🎯 **Instructions Spécifiques Loveable**

### **Étape 1 : Créer le Projet**
1. Connectez-vous à votre compte Loveable
2. Créez un nouveau projet "RAG CCN"
3. Sélectionnez le type "Application web"

### **Étape 2 : Upload du Code**
1. Uploadez tous les fichiers du dossier `RAG_CCN`
2. Vérifiez que la structure est respectée
3. Configurez le point d'entrée : `frontend/index.html`

### **Étape 3 : Configuration Environnement**
1. Allez dans "Variables d'environnement"
2. Ajoutez toutes les variables listées ci-dessus
3. Configurez vos clés Stripe de production

### **Étape 4 : Build et Déploiement**
1. Lancez le build automatique
2. Vérifiez que tous les services démarrent
3. Testez l'application

### **Étape 5 : Configuration Domaine**
1. Ajoutez votre domaine personnalisé
2. Activez SSL automatiquement
3. Testez HTTPS

---

## 🎉 **Votre SaaS RAG CCN sera bientôt en ligne !**

**Fonctionnalités prêtes :**
- 🎯 Interface web moderne et responsive
- 💳 Intégration Stripe complète
- 🔍 Chat RAG par CCN
- 👤 Gestion utilisateurs et abonnements
- 🚀 Déploiement automatisé

**Prochaine étape : Lancement commercial !** 🚀
