# 🚀 Guide GitHub + Loveable - RAG CCN

## 📋 **Étapes pour Déployer via GitHub**

### **1. Créer un Repository GitHub**

#### **Étape 1 : Créer le Repository**
1. **Allez sur** : https://github.com
2. **Connectez-vous** à votre compte
3. **Cliquez** sur "New repository"
4. **Nom** : `rag-ccn-saas`
5. **Description** : "SaaS RAG spécialisé dans les conventions collectives françaises"
6. **Public** ou **Private** (selon votre préférence)
7. **Ne pas initialiser** avec README (nous avons déjà le code)

#### **Étape 2 : Connecter le Repository Local**
```bash
# Dans votre terminal (déjà fait)
cd ~/Documents/RAG_CCN
git remote add origin https://github.com/VOTRE_USERNAME/rag-ccn-saas.git
git branch -M main
git push -u origin main
```

### **2. Configuration Loveable avec GitHub**

#### **Étape 1 : Connecter GitHub**
1. **Dans Loveable**, cherchez l'option "Connect GitHub" ou "Import from GitHub"
2. **Autorisez** Loveable à accéder à votre compte GitHub
3. **Sélectionnez** le repository `rag-ccn-saas`

#### **Étape 2 : Configuration du Projet**
1. **Nom du projet** : "RAG CCN - Conventions Collectives Intelligentes"
2. **Type** : Application web
3. **Point d'entrée** : `frontend/index.html`
4. **Build command** : (Loveable détectera automatiquement)

### **3. Variables d'Environnement**

#### **Dans Loveable, ajoutez ces variables :**
```env
# OpenAI (CRITIQUE)
OPENAI_API_KEY=votre_clé_openai_ici

# Stripe (TEST - Pour la phase de validation)
STRIPE_SECRET_KEY=votre_clé_stripe_secrète_ici
STRIPE_PUBLISHABLE_KEY=votre_clé_stripe_publique_ici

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
```

### **4. Déploiement Automatique**

#### **Avantages de GitHub + Loveable :**
- ✅ **Déploiement automatique** : À chaque push
- ✅ **Versioning** : Gestion des versions
- ✅ **Rollback facile** : Retour aux versions précédentes
- ✅ **Collaboration** : Plusieurs développeurs

### **5. Workflow de Développement**

#### **Pour les mises à jour :**
```bash
# Modifier le code
git add .
git commit -m "Description des changements"
git push origin main
# Loveable déploiera automatiquement
```

## 🎯 **Avantages de cette Approche**

### **✅ Professionnel**
- **Repository GitHub** : Standard de l'industrie
- **Versioning** : Gestion professionnelle du code
- **Collaboration** : Facilite le travail en équipe

### **✅ Automatisation**
- **Déploiement automatique** : À chaque push
- **Tests automatisés** : Possibilité d'ajouter des tests
- **CI/CD** : Intégration continue

### **✅ Scalabilité**
- **Évolutif** : Facile d'ajouter des fonctionnalités
- **Maintenance** : Gestion des versions
- **Backup** : Code sauvegardé sur GitHub

## 🚀 **Prochaines Étapes**

### **1. Créer le Repository GitHub**
- Suivez les étapes ci-dessus
- Uploadez le code

### **2. Connecter à Loveable**
- Importez depuis GitHub
- Configurez les variables d'environnement

### **3. Déployer**
- Loveable déploiera automatiquement
- Testez l'application

### **4. Itérer**
- Modifiez le code
- Push vers GitHub
- Déploiement automatique

## 💡 **Conseils**

### **✅ Bonnes Pratiques**
- **Commits réguliers** : Sauvegardez souvent
- **Messages clairs** : Décrivez les changements
- **Branches** : Utilisez des branches pour les nouvelles fonctionnalités

### **✅ Sécurité**
- **Variables sensibles** : Toujours dans Loveable, jamais dans GitHub
- **Repository privé** : Si le code est sensible
- **Accès limité** : Contrôlez qui peut accéder

**Votre SaaS RAG CCN sera bientôt déployé professionnellement !** 🚀
