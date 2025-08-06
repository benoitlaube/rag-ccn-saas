# 💳 Configuration Stripe - Système RAG CCN

## 🎯 **Objectif**
Configurer Stripe pour la facturation mensuelle par CCN choisie.

## 📋 **Étapes de Configuration**

### 1. **Créer un Compte Stripe**
- Aller sur https://dashboard.stripe.com/register
- Créer un compte Stripe (gratuit)
- Activer le mode test pour les développements

### 2. **Récupérer les Clés API**
- Dans le Dashboard Stripe → Développeurs → Clés API
- **Clé secrète** : `sk_test_...` (pour le backend)
- **Clé publique** : `pk_test_...` (pour le frontend)

### 3. **Créer les Produits Stripe**
- Dashboard → Produits → Créer un produit
- **Nom** : "CCN - [Nom de la CCN]"
- **Prix** : 29.99€/mois par CCN
- **Type** : Prix récurrent (mensuel)

### 4. **Configurer les Webhooks**
- Dashboard → Développeurs → Webhooks
- URL : `https://votre-domaine.com/webhook/stripe`
- Événements : `checkout.session.completed`, `invoice.payment_succeeded`

## 🔧 **Configuration dans le Système**

### Variables d'Environnement (.env)
```env
# Stripe Configuration
STRIPE_SECRET_KEY=sk_test_votre_cle_secrete_stripe
STRIPE_PUBLISHABLE_KEY=pk_test_votre_cle_publique_stripe
STRIPE_WEBHOOK_SECRET=whsec_votre_webhook_secret

# Prix par CCN (en centimes)
STRIPE_PRICE_PER_CCN=2999  # 29.99€
```

### Produits Stripe à Créer
1. **CCN Travaux Publics** : 29.99€/mois
2. **CCN Métallurgie** : 29.99€/mois
3. **CCN FEHAP 51** : 29.99€/mois
4. **CCN FEHAP 66** : 29.99€/mois
5. **CCN Services Numériques** : 29.99€/mois

## 🚀 **Prochaines Étapes**
1. Créer le compte Stripe
2. Récupérer les clés API
3. Configurer les produits
4. Tester la facturation
