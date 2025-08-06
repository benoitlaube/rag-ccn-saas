# 🎯 Guide d'Utilisation - Système RAG CCN

## 🚀 **Système Prêt à l'Emploi**

Votre système RAG (Retrieval-Augmented Generation) pour les Conventions Collectives Nationales est maintenant **entièrement fonctionnel** !

## 📊 **État Actuel du Système**

### ✅ **Fonctionnalités Opérationnelles**
- **API Légifrance** : OAuth 2.0 configuré et fonctionnel
- **Base de données** : 1 CCN chargée (IDCC 0015 - Services Numériques)
- **Base vectorielle** : 10 chunks d'articles indexés
- **Recherche sémantique** : Fonctionnelle
- **Utilisateur de test** : `test@example.com` / `password123`

### 🔧 **Architecture Technique**
- **Backend** : FastAPI avec authentification JWT
- **Base de données** : JSON (développement) + PostgreSQL (production)
- **Base vectorielle** : ChromaDB (production) + SimpleVectorDB (développement)
- **API Légifrance** : Client OAuth 2.0 intégré
- **Facturation** : Stripe prêt à être configuré

## 🎮 **Comment Utiliser le Système**

### 1. **Démarrage Rapide**

```bash
# Activer l'environnement virtuel
source venv/bin/activate

# Lancer le backend
python3 start_backend.py

# Lancer le frontend (dans un autre terminal)
python3 start_frontend.py
```

### 2. **Test du Système**

```bash
# Vérifier que tout fonctionne
python3 test_system.py
```

### 3. **Accès à l'Interface**

- **Frontend** : http://localhost:3000
- **Backend API** : http://localhost:8000
- **Documentation API** : http://localhost:8000/docs

### 4. **Connexion Utilisateur**

- **Email** : `test@example.com`
- **Mot de passe** : `password123`
- **CCN accessible** : IDCC 0015 (Services Numériques)

## 🔍 **Fonctionnalités Disponibles**

### **Chat RAG par CCN**
- Interface de chat dédiée à chaque CCN
- Réponses basées sur le contenu de la convention
- Recherche sémantique dans les articles

### **Gestion des CCN**
- Ajout de nouvelles CCN via l'API Légifrance
- Indexation automatique des articles
- Gestion des abonnements utilisateurs

### **API Endpoints**
- `POST /auth/login` : Connexion utilisateur
- `POST /chat/ask` : Questions RAG
- `GET /ccn/` : Liste des CCN disponibles
- `POST /billing/create-checkout-session` : Facturation Stripe

## 📈 **Prochaines Étapes**

### **1. Ajout de Vraies CCN**
```bash
# Utiliser l'API Légifrance pour récupérer des CCN
python3 scripts/fetch_ccn.py --idcc 7012  # Centres équestres
python3 scripts/process_ccn.py --idcc 7012
python3 scripts/vectorize_ccn.py --idcc 7012
```

### **2. Configuration Stripe**
- Ajouter vos clés Stripe dans `.env`
- Configurer les prix par CCN
- Tester la facturation

### **3. Déploiement Production**
- Migrer vers PostgreSQL
- Configurer ChromaDB
- Déployer sur Loveable

## 🔧 **Configuration**

### **Variables d'Environnement (.env)**
```env
# API Légifrance (PISTE)
LEGIFRANCE_CLIENT_ID=efbc8cca-585d-47a3-830b-b70c0489c479
LEGIFRANCE_CLIENT_SECRET=d79f52b6-6c3a-4bb8-8dc5-fb7a85777e38

# Stripe (à configurer)
STRIPE_SECRET_KEY=sk_test_votre_cle_secrete_stripe
STRIPE_PUBLISHABLE_KEY=pk_test_votre_cle_publique_stripe

# JWT
JWT_SECRET_KEY=votre_secret_jwt_super_securise_au_moins_32_caracteres
```

### **Structure des Données**
```
data/
├── db/                    # Base de données JSON
├── vector_db/            # Base vectorielle
│   ├── collections/      # Collections par CCN
│   └── embeddings/       # Embeddings des chunks
└── ccn_example/         # CCN d'exemple
    └── chunks.jsonl     # 10 articles pré-chunkés
```

## 🎯 **Exemples d'Utilisation**

### **Question RAG**
```bash
curl -X POST "http://localhost:8000/chat/ask" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "idcc": "0015",
    "question": "Quel est le salaire minimum pour un développeur senior ?"
  }'
```

### **Ajout d'une CCN**
```bash
# 1. Récupérer la CCN depuis Légifrance
python3 scripts/fetch_ccn.py --idcc 7012

# 2. Traiter et chunker
python3 scripts/process_ccn.py --idcc 7012

# 3. Indexer dans la base vectorielle
python3 scripts/vectorize_ccn.py --idcc 7012
```

## 🚨 **Dépannage**

### **Backend ne démarre pas**
```bash
# Vérifier les dépendances
pip install -r requirements.txt

# Vérifier la configuration
python3 -c "from backend.main import app; print('OK')"
```

### **Erreur de base de données**
```bash
# Réinitialiser le système
python3 init_system.py
```

### **Problème API Légifrance**
```bash
# Tester la connexion
python3 test_simple_legifrance.py
```

## 📞 **Support**

- **Documentation API** : http://localhost:8000/docs
- **Tests système** : `python3 test_system.py`
- **Logs** : Vérifier les logs dans la console

---

## 🎉 **Félicitations !**

Votre système RAG CCN est maintenant **opérationnel** et prêt à être utilisé pour :
- ✅ Répondre aux questions sur les CCN
- ✅ Gérer les abonnements utilisateurs
- ✅ Intégrer de nouvelles CCN via l'API Légifrance
- ✅ Facturer via Stripe

**Bon développement ! 🚀**
