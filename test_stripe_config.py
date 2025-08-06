#!/usr/bin/env python3
"""
Script de test pour la configuration Stripe
"""

import os
import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

def test_stripe_config():
    """Test de la configuration Stripe"""
    print("�� Test de la configuration Stripe...")
    
    # Vérifier les variables d'environnement
    stripe_secret = os.getenv("STRIPE_SECRET_KEY")
    stripe_publishable = os.getenv("STRIPE_PUBLISHABLE_KEY")
    
    if not stripe_secret:
        print("❌ STRIPE_SECRET_KEY non configurée")
        print("   Ajoutez votre clé secrète Stripe dans le fichier .env")
        return False
    
    if not stripe_publishable:
        print("❌ STRIPE_PUBLISHABLE_KEY non configurée")
        print("   Ajoutez votre clé publique Stripe dans le fichier .env")
        return False
    
    print("✅ Clés Stripe configurées")
    
    # Test d'import du client Stripe
    try:
        from backend.utils.stripe_client import StripeClient
        client = StripeClient()
        print("✅ Client Stripe importé avec succès")
        
        # Vérifier les produits configurés
        print(f"✅ {len(client.products)} produits configurés:")
        for ccn_id, product in client.products.items():
            print(f"   - {ccn_id}: {product['name']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de l'import du client Stripe: {e}")
        return False

def show_setup_instructions():
    """Affiche les instructions de configuration"""
    print("\n📋 Instructions de Configuration Stripe:")
    print("=" * 50)
    print("1. Créez un compte Stripe sur https://dashboard.stripe.com/register")
    print("2. Activez le mode test dans le dashboard")
    print("3. Récupérez vos clés API dans Développeurs → Clés API")
    print("4. Ajoutez les clés dans votre fichier .env:")
    print("   STRIPE_SECRET_KEY=sk_test_votre_cle_secrete")
    print("   STRIPE_PUBLISHABLE_KEY=pk_test_votre_cle_publique")
    print("5. Testez la configuration avec ce script")
    print("\n💡 Prix configuré: 29.99€/mois par CCN")

if __name__ == "__main__":
    if test_stripe_config():
        print("\n🎉 Configuration Stripe prête !")
        print("💳 Vous pouvez maintenant tester la facturation")
    else:
        show_setup_instructions()
