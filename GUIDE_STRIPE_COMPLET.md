# 💳 Guide Complet - Configuration Stripe

## 🎯 **Objectif**
Configurer Stripe pour la facturation mensuelle par CCN dans votre système RAG CCN.

## ✅ **État Actuel**
- ✅ **Client Stripe** : Configuré et fonctionnel
- ✅ **API Endpoints** : Créés et prêts
- ✅ **Modèles Pydantic** : Définis
- ✅ **Simulation** : Testée et validée
- ⏳ **Clés Stripe** : À configurer

## 📋 **Étapes de Configuration**

### 1. **Créer un Compte Stripe**
1. Aller sur https://dashboard.stripe.com/register
2. Créer un compte Stripe (gratuit)
3. Activer le mode test pour les développements

### 2. **Récupérer les Clés API**
1. Dashboard Stripe → Développeurs → Clés API
2. **Clé secrète** : `sk_test_...` (pour le backend)
3. **Clé publique** : `pk_test_...` (pour le frontend)

### 3. **Configurer le Fichier .env**
```env
# Stripe Configuration
STRIPE_SECRET_KEY=sk_test_votre_cle_secrete_stripe
STRIPE_PUBLISHABLE_KEY=pk_test_votre_cle_publique_stripe
STRIPE_WEBHOOK_SECRET=whsec_votre_webhook_secret

# Prix par CCN (en centimes)
STRIPE_PRICE_PER_CCN=2999  # 29.99€
```

### 4. **Tester la Configuration**
```bash
python3 test_stripe_config.py
```

## 🏗️ **Architecture de Facturation**

### **Prix Configurés**
- **Prix par CCN** : 29.99€/mois
- **Facturation** : Mensuelle
- **Paiement** : Carte bancaire via Stripe

### **CCN Disponibles**
1. **Travaux Publics (7001)** : 29.99€/mois
2. **Métallurgie (6501)** : 29.99€/mois
3. **FEHAP 51 (0051)** : 29.99€/mois
4. **FEHAP 66 (0066)** : 29.99€/mois
5. **Services Numériques (0015)** : 29.99€/mois
6. **Centres Équestres (7012)** : 29.99€/mois

### **API Endpoints**
- `POST /billing/create-checkout-session` : Créer une session de paiement
- `POST /billing/create-portal-session` : Accéder au portail client
- `POST /billing/webhook/stripe` : Webhook pour les événements

## 🚀 **Test de la Facturation**

### **1. Configuration des Clés**
```bash
# Ajouter vos clés dans .env
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLISHABLE_KEY=pk_test_...
```

### **2. Test de l'API**
```bash
# Démarrer le backend
python3 start_backend.py

# Tester la création d'une session
curl -X POST "http://localhost:8000/billing/create-checkout-session" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "ccn_ids": ["7001", "6501"],
    "base_url": "http://localhost:3000"
  }'
```

### **3. Simulation (Sans Clés)**
```bash
python3 test_billing_simulation.py
```

## 💰 **Exemples de Prix**

| Nombre de CCN | Prix Mensuel | Prix Annuel |
|---------------|--------------|-------------|
| 1 CCN         | 29.99€       | 359.88€     |
| 2 CCN         | 59.98€       | 719.76€     |
| 3 CCN         | 89.97€       | 1079.64€    |
| 6 CCN         | 179.94€      | 2159.28€    |

## 🔧 **Fonctionnalités Implémentées**

### **✅ Client Stripe**
- Création de sessions de paiement
- Gestion des abonnements
- Portail client
- Webhooks

### **✅ API Endpoints**
- Checkout session
- Portal session
- Webhook handling

### **✅ Modèles de Données**
- CheckoutRequest/Response
- PortalRequest/Response
- Subscription models

### **✅ Gestion des Abonnements**
- Mise à jour automatique des abonnements
- Stockage du customer_id
- Gestion des événements Stripe

## 🎯 **Prochaines Étapes**

1. **Configurer vos clés Stripe** dans `.env`
2. **Tester la configuration** avec `test_stripe_config.py`
3. **Lancer le backend** et tester l'API
4. **Intégrer le frontend** pour l'interface de paiement
5. **Configurer les webhooks** en production

## 🚨 **Sécurité**

- ✅ **Clés secrètes** : Stockées dans `.env`
- ✅ **Webhook signature** : Vérifiée
- ✅ **Mode test** : Utilisé pour le développement
- ⚠️ **HTTPS** : Requis en production

---

## 🎉 **Félicitations !**

Votre système de facturation Stripe est **entièrement configuré** et prêt à être utilisé !

**Prochaine étape : Déploiement sur Loveable** 🚀
