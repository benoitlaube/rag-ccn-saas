#!/usr/bin/env python3
"""
Script de simulation de facturation Stripe
"""

import sys
from pathlib import Path

# Ajouter le répertoire parent au path pour importer les modules
sys.path.append(str(Path(__file__).parent))

from backend.utils.database import get_db
from backend.models.billing import CheckoutRequest, CheckoutResponse

class MockStripeClient:
    """Client Stripe simulé pour les tests"""
    
    def __init__(self):
        self.price_per_ccn = 2999  # 29.99€ en centimes
        self.products = {
            "7001": {"name": "CCN Travaux Publics", "description": "Convention collective nationale des travaux publics"},
            "6501": {"name": "CCN Métallurgie", "description": "Convention collective nationale de la métallurgie"},
            "0051": {"name": "CCN FEHAP 51", "description": "Convention collective nationale FEHAP 51"},
            "0066": {"name": "CCN FEHAP 66", "description": "Convention collective nationale FEHAP 66"},
            "0015": {"name": "CCN Services Numériques", "description": "Convention collective nationale des services numériques"},
            "7012": {"name": "CCN Centres Équestres", "description": "Convention collective nationale des centres équestres"}
        }
    
    def create_checkout_session(self, user_email: str, ccn_ids: list, success_url: str, cancel_url: str):
        """Simule la création d'une session de paiement"""
        total_price = len(ccn_ids) * self.price_per_ccn
        
        return {
            "session_id": f"mock_session_{user_email}_{len(ccn_ids)}",
            "url": "https://checkout.stripe.com/pay/mock_session",
            "total_price": total_price / 100
        }

def simulate_checkout():
    """Simule un processus de checkout"""
    print("🛒 Simulation de Checkout Stripe")
    print("=" * 40)
    
    # Client Stripe simulé
    stripe_client = MockStripeClient()
    
    # Données de test
    user_email = "test@example.com"
    ccn_ids = ["7001", "6501"]  # Travaux Publics + Métallurgie
    base_url = "http://localhost:3000"
    
    print(f"👤 Utilisateur: {user_email}")
    print(f"📋 CCN sélectionnées: {ccn_ids}")
    
    # Créer la session de paiement
    try:
        session_data = stripe_client.create_checkout_session(
            user_email=user_email,
            ccn_ids=ccn_ids,
            success_url=f"{base_url}/success?session_id={{CHECKOUT_SESSION_ID}}",
            cancel_url=f"{base_url}/cancel"
        )
        
        print(f"✅ Session créée: {session_data['session_id']}")
        print(f"💰 Prix total: {session_data['total_price']}€")
        print(f"🔗 URL de paiement: {session_data['url']}")
        
        # Simuler le succès du paiement
        print("\n🎉 Simulation du paiement réussi...")
        
        # Mettre à jour l'utilisateur
        db = get_db()
        user = db.get_user_by_email(user_email)
        if user:
            current_subs = user.get("subscribed_ccns", [])
            new_subs = list(set(current_subs + ccn_ids))
            
            db.update_user(user["id"], {
                "subscribed_ccns": new_subs,
                "stripe_customer_id": "mock_customer_123"
            })
            
            print(f"✅ Abonnements mis à jour: {new_subs}")
            print(f"💳 Customer ID: mock_customer_123")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la simulation: {e}")
        return False

def show_pricing():
    """Affiche la grille tarifaire"""
    print("\n💰 Grille Tarifaire")
    print("=" * 20)
    print("📋 Prix par CCN: 29.99€/mois")
    print("🎯 Facturation: Mensuelle")
    print("💳 Paiement: Carte bancaire via Stripe")
    print("\n📊 Exemples de prix:")
    print("   1 CCN: 29.99€/mois")
    print("   2 CCN: 59.98€/mois")
    print("   3 CCN: 89.97€/mois")
    print("   6 CCN: 179.94€/mois")

def main():
    """Fonction principale"""
    print("🚀 Test de Facturation Stripe - Mode Simulation")
    print("=" * 50)
    
    show_pricing()
    
    if simulate_checkout():
        print("\n🎉 Simulation réussie !")
        print("�� Pour tester avec de vraies clés Stripe:")
        print("   1. Configurez vos clés dans .env")
        print("   2. Lancez le backend")
        print("   3. Testez via l'API /billing/create-checkout-session")
    else:
        print("\n❌ Simulation échouée")

if __name__ == "__main__":
    main()
