import stripe
import os
from typing import List, Dict, Optional
from loguru import logger

class StripeClient:
    def __init__(self):
        self.stripe = stripe
        self.stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
        self.price_per_ccn = int(os.getenv("STRIPE_PRICE_PER_CCN", "2999"))  # 29.99€ en centimes
        
        # Produits Stripe par IDCC
        self.products = {
            "7001": {"name": "CCN Travaux Publics", "description": "Convention collective nationale des travaux publics"},
            "6501": {"name": "CCN Métallurgie", "description": "Convention collective nationale de la métallurgie"},
            "0051": {"name": "CCN FEHAP 51", "description": "Convention collective nationale FEHAP 51"},
            "0066": {"name": "CCN FEHAP 66", "description": "Convention collective nationale FEHAP 66"},
            "0015": {"name": "CCN Services Numériques", "description": "Convention collective nationale des services numériques"},
            "7012": {"name": "CCN Centres Équestres", "description": "Convention collective nationale des centres équestres"}
        }
    
    def create_checkout_session(self, user_email: str, ccn_ids: List[str], success_url: str, cancel_url: str) -> Dict:
        """Crée une session de paiement Stripe"""
        try:
            # Calculer le prix total
            total_price = len(ccn_ids) * self.price_per_ccn
            
            # Créer les line items
            line_items = []
            for ccn_id in ccn_ids:
                if ccn_id in self.products:
                    line_items.append({
                        "price_data": {
                            "currency": "eur",
                            "product_data": {
                                "name": self.products[ccn_id]["name"],
                                "description": self.products[ccn_id]["description"]
                            },
                            "unit_amount": self.price_per_ccn,
                            "recurring": {
                                "interval": "month"
                            }
                        },
                        "quantity": 1
                    })
            
            # Créer la session de paiement
            session = self.stripe.checkout.Session.create(
                payment_method_types=["card"],
                line_items=line_items,
                mode="subscription",
                success_url=success_url,
                cancel_url=cancel_url,
                customer_email=user_email,
                metadata={
                    "user_email": user_email,
                    "ccn_ids": ",".join(ccn_ids)
                }
            )
            
            logger.info(f"Session de paiement créée pour {user_email}: {session.id}")
            return {
                "session_id": session.id,
                "url": session.url,
                "total_price": total_price / 100  # Convertir en euros
            }
            
        except Exception as e:
            logger.error(f"Erreur lors de la création de la session de paiement: {e}")
            raise
    
    def create_customer_portal_session(self, customer_id: str, return_url: str) -> Dict:
        """Crée une session pour le portail client Stripe"""
        try:
            session = self.stripe.billing_portal.Session.create(
                customer=customer_id,
                return_url=return_url
            )
            
            return {
                "url": session.url
            }
            
        except Exception as e:
            logger.error(f"Erreur lors de la création de la session portail: {e}")
            raise
    
    def get_subscription(self, subscription_id: str) -> Dict:
        """Récupère les détails d'un abonnement"""
        try:
            subscription = self.stripe.Subscription.retrieve(subscription_id)
            return {
                "id": subscription.id,
                "status": subscription.status,
                "current_period_end": subscription.current_period_end,
                "items": [
                    {
                        "price_id": item.price.id,
                        "quantity": item.quantity
                    }
                    for item in subscription.items.data
                ]
            }
            
        except Exception as e:
            logger.error(f"Erreur lors de la récupération de l'abonnement: {e}")
            raise
    
    def cancel_subscription(self, subscription_id: str) -> Dict:
        """Annule un abonnement"""
        try:
            subscription = self.stripe.Subscription.modify(
                subscription_id,
                cancel_at_period_end=True
            )
            
            return {
                "id": subscription.id,
                "status": subscription.status,
                "cancel_at": subscription.cancel_at
            }
            
        except Exception as e:
            logger.error(f"Erreur lors de l'annulation de l'abonnement: {e}")
            raise

# Instance globale
stripe_client = StripeClient()
