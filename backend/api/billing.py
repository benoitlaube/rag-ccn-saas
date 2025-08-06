import os
import json
from fastapi import APIRouter, Depends, HTTPException, Request
from typing import List
import stripe
from loguru import logger

from ..models.billing import CheckoutRequest, CheckoutResponse, PortalRequest, PortalResponse
from ..utils.auth import verify_token
from ..utils.database import get_db
from ..utils.stripe_client import stripe_client

router = APIRouter()

@router.post("/create-checkout-session", response_model=CheckoutResponse)
async def create_checkout_session(checkout_request: CheckoutRequest, current_user: dict = Depends(verify_token)):
    """Crée une session de paiement Stripe"""
    try:
        # Vérifier que les CCN demandées existent
        db = get_db()
        available_ccns = [ccn["idcc"] for ccn in db.get_all_ccn()]
        
        for ccn_id in checkout_request.ccn_ids:
            if ccn_id not in available_ccns:
                raise HTTPException(status_code=400, detail=f"CCN {ccn_id} non disponible")
        
        # Créer la session de paiement
        success_url = f"{checkout_request.base_url}/success?session_id={{CHECKOUT_SESSION_ID}}"
        cancel_url = f"{checkout_request.base_url}/cancel"
        
        session_data = stripe_client.create_checkout_session(
            user_email=current_user["email"],
            ccn_ids=checkout_request.ccn_ids,
            success_url=success_url,
            cancel_url=cancel_url
        )
        
        return CheckoutResponse(
            session_id=session_data["session_id"],
            checkout_url=session_data["url"],
            total_price=session_data["total_price"]
        )
        
    except Exception as e:
        logger.error(f"Erreur lors de la création de la session de paiement: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création de la session de paiement: {str(e)}")

@router.post("/create-portal-session", response_model=PortalResponse)
async def create_portal_session(portal_request: PortalRequest, current_user: dict = Depends(verify_token)):
    """Crée une session pour le portail client Stripe"""
    try:
        # Récupérer le customer_id de l'utilisateur
        db = get_db()
        user = db.get_user_by_email(current_user["email"])
        customer_id = user.get("stripe_customer_id")
        
        if not customer_id:
            raise HTTPException(status_code=404, detail="Aucun abonnement Stripe trouvé pour cet utilisateur")
        
        # Créer la session du portail
        portal_data = stripe_client.create_customer_portal_session(
            customer_id=customer_id,
            return_url=portal_request.return_url
        )
        
        return PortalResponse(
            portal_url=portal_data["url"]
        )
        
    except Exception as e:
        logger.error(f"Erreur lors de la création de la session portail: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur lors de la création de la session portail: {str(e)}")

@router.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    """Webhook Stripe pour gérer les événements de paiement"""
    try:
        # Récupérer le payload
        payload = await request.body()
        sig_header = request.headers.get("stripe-signature")
        
        # Vérifier la signature (en production)
        webhook_secret = os.getenv("STRIPE_WEBHOOK_SECRET")
        if webhook_secret:
            try:
                event = stripe.Webhook.construct_event(
                    payload, sig_header, webhook_secret
                )
            except ValueError as e:
                raise HTTPException(status_code=400, detail="Invalid payload")
            except stripe.error.SignatureVerificationError as e:
                raise HTTPException(status_code=400, detail="Invalid signature")
        else:
            # En développement, parser sans vérification
            event = stripe.Event.construct_from(json.loads(payload), stripe.api_key)
        
        # Traiter l'événement
        if event.type == "checkout.session.completed":
            session = event.data.object
            await handle_checkout_completed(session)
        elif event.type == "invoice.payment_succeeded":
            invoice = event.data.object
            await handle_payment_succeeded(invoice)
        elif event.type == "customer.subscription.deleted":
            subscription = event.data.object
            await handle_subscription_cancelled(subscription)
        
        return {"status": "success"}
        
    except Exception as e:
        logger.error(f"Erreur dans le webhook Stripe: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur webhook: {str(e)}")

async def handle_checkout_completed(session):
    """Gère l'achèvement d'un paiement"""
    try:
        user_email = session.metadata.get("user_email")
        ccn_ids = session.metadata.get("ccn_ids", "").split(",")
        
        # Mettre à jour l'utilisateur
        db = get_db()
        user = db.get_user_by_email(user_email)
        if user:
            # Ajouter les CCN aux abonnements
            current_subs = user.get("subscribed_ccns", [])
            new_subs = list(set(current_subs + ccn_ids))
            
            # Sauvegarder le customer_id Stripe
            db.update_user(user["id"], {
                "subscribed_ccns": new_subs,
                "stripe_customer_id": session.customer
            })
            
            logger.info(f"Abonnements mis à jour pour {user_email}: {new_subs}")
        
    except Exception as e:
        logger.error(f"Erreur lors du traitement du checkout: {e}")

async def handle_payment_succeeded(invoice):
    """Gère un paiement réussi"""
    try:
        # Logique pour gérer les paiements récurrents
        logger.info(f"Paiement réussi pour l'invoice {invoice.id}")
        
    except Exception as e:
        logger.error(f"Erreur lors du traitement du paiement: {e}")

async def handle_subscription_cancelled(subscription):
    """Gère l'annulation d'un abonnement"""
    try:
        # Logique pour gérer les annulations
        logger.info(f"Abonnement annulé: {subscription.id}")
        
    except Exception as e:
        logger.error(f"Erreur lors du traitement de l'annulation: {e}")
