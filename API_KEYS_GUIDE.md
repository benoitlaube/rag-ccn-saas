# 🔑 Guide des Clés API - RAG CCN

Ce guide vous explique comment obtenir les clés API nécessaires pour faire fonctionner le système RAG CCN en production.

## 📋 Clés API Requises

### 1. API Légifrance (PISTE) - Obligatoire
**Utilisation** : Téléchargement des conventions collectives

### 2. Stripe - Obligatoire pour la facturation
**Utilisation** : Gestion des abonnements et paiements

### 3. OpenAI (Optionnel)
**Utilisation** : Amélioration des réponses du chat (LLM)

## 🔍 API Légifrance (PISTE)

### Étape 1 : Créer un compte
1. Aller sur https://api.piste.gouv.fr/
2. Cliquer sur "Créer un compte"
3. Remplir le formulaire d'inscription
4. Valider votre email

### Étape 2 : Demander l'accès
1. Se connecter à votre compte
2. Aller dans "Mes demandes d'accès"
3. Sélectionner "API Légifrance"
4. Remplir le formulaire de demande :
   - **Motif** : "Développement d'un système RAG pour les conventions collectives"
   - **Usage** : "Consultation et analyse des conventions collectives"
   - **Volume estimé** : "1000 requêtes/mois"

### Étape 3 : Obtenir la clé API
1. Une fois la demande approuvée (généralement 24-48h)
2. Aller dans "Mes clés API"
3. Copier la clé API générée
4. L'ajouter dans votre fichier `.env` :
   ```
   LEGIFRANCE_API_KEY=votre_cle_api_ici
   ```

### 📚 Documentation API Légifrance
- **Documentation** : https://api.piste.gouv.fr/docs
- **Endpoint CCN** : `/dila/legifrance/lf-engine-app/consult/ccn`
- **Limites** : 1000 requêtes/jour par défaut

## 💳 Stripe

### Étape 1 : Créer un compte Stripe
1. Aller sur https://stripe.com/
2. Cliquer sur "Commencer"
3. Créer un compte développeur
4. Remplir les informations de votre entreprise

### Étape 2 : Obtenir les clés API
1. Se connecter au Dashboard Stripe
2. Aller dans "Développeurs" > "Clés API"
3. Copier les clés suivantes :
   - **Clé secrète** (commence par `sk_`)
   - **Clé publique** (commence par `pk_`)

### Étape 3 : Configurer les webhooks
1. Aller dans "Développeurs" > "Webhooks"
2. Cliquer sur "Ajouter un endpoint"
3. URL : `https://votre-domaine.com/billing/webhook`
4. Événements à écouter :
   - `checkout.session.completed`
   - `customer.subscription.created`
   - `customer.subscription.updated`
   - `customer.subscription.deleted`
5. Copier la clé de signature webhook

### Étape 4 : Configuration dans .env
```
STRIPE_SECRET_KEY=sk_test_votre_cle_secrete
STRIPE_PUBLISHABLE_KEY=pk_test_votre_cle_publique
STRIPE_WEBHOOK_SECRET=whsec_votre_webhook_secret
```

### 🔄 Mode Production Stripe
- **Test** : Utilisez les clés commençant par `sk_test_` et `pk_test_`
- **Production** : Remplacez par les clés commençant par `sk_live_` et `pk_live_`

## 🤖 OpenAI (Optionnel)

### Étape 1 : Créer un compte
1. Aller sur https://platform.openai.com/
2. Créer un compte
3. Ajouter une méthode de paiement

### Étape 2 : Obtenir la clé API
1. Aller dans "API Keys"
2. Cliquer sur "Create new secret key"
3. Copier la clé générée

### Étape 3 : Configuration dans .env
```
OPENAI_API_KEY=sk-votre_cle_openai_ici
```

## 🔧 Configuration Complète

### Fichier .env complet
```bash
# API Légifrance (PISTE)
LEGIFRANCE_API_KEY=votre_cle_api_legifrance

# Stripe
STRIPE_SECRET_KEY=sk_test_votre_cle_secrete_stripe
STRIPE_PUBLISHABLE_KEY=pk_test_votre_cle_publique_stripe
STRIPE_WEBHOOK_SECRET=whsec_votre_webhook_secret_stripe

# JWT
JWT_SECRET_KEY=votre_secret_jwt_super_securise_au_moins_32_caracteres
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30

# Base de données vectorielle
VECTOR_DB_PATH=./data/vector_db

# OpenAI (optionnel)
OPENAI_API_KEY=sk-votre_cle_openai

# Configuration serveur
HOST=0.0.0.0
PORT=8000
DEBUG=False

# CORS
ALLOWED_ORIGINS=https://votre-domaine.com

# Rate limiting
RATE_LIMIT_PER_MINUTE=60
```

## 🧪 Test des Clés API

### Test API Légifrance
```bash
python scripts/fetch_ccn.py --search "informatique"
```

### Test Stripe
```bash
# Le test se fait automatiquement au démarrage du backend
python start_backend.py
```

### Test OpenAI
```bash
# Testé automatiquement lors de l'utilisation du chat
```

## ⚠️ Sécurité

### Bonnes pratiques :
1. **Ne jamais commiter** le fichier `.env` dans Git
2. **Utiliser des variables d'environnement** en production
3. **Limiter les permissions** des clés API
4. **Surveiller l'utilisation** des API
5. **Régénérer régulièrement** les clés

### Variables d'environnement en production :
```bash
# Sur votre serveur
export LEGIFRANCE_API_KEY="votre_cle"
export STRIPE_SECRET_KEY="votre_cle"
# etc.
```

## 🆘 Support

### API Légifrance
- **Documentation** : https://api.piste.gouv.fr/docs
- **Support** : support@api.piste.gouv.fr

### Stripe
- **Documentation** : https://stripe.com/docs
- **Support** : https://support.stripe.com/

### OpenAI
- **Documentation** : https://platform.openai.com/docs
- **Support** : https://help.openai.com/

---

**🔐 Une fois toutes les clés configurées, votre système RAG CCN sera prêt pour la production !** 