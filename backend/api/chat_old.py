from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from ..models.chat import ChatRequest, ChatResponse, Conversation, ConversationList
from ..models.user import UserResponse
from ..utils.auth import get_current_user
from ..utils.database import get_db
from backend.utils.simple_vector_db import get_vector_db
import uuid
from datetime import datetime
from typing import List

router = APIRouter(prefix="/chat", tags=["chat"])
security = HTTPBearer()

@router.post("/ask", response_model=ChatResponse)
async def ask_question(
    chat_request: ChatRequest,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Pose une question sur une CCN spécifique"""
    db = get_db()
    vector_db = get_vector_db()
    user = get_current_user(credentials.credentials, db)
    
    # Vérifier que l'utilisateur est abonné à cette CCN
    if chat_request.idcc not in user["subscribed_ccns"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'êtes pas abonné à cette convention collective"
        )
    
    # Vérifier que la CCN existe
    ccn = db.get_ccn_by_idcc(chat_request.idcc)
    if not ccn:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Convention collective non trouvée"
        )
    
    try:
        # Rechercher dans la base vectorielle
        search_results = vector_db.search(f"ccn_{chat_request.idcc}", chat_request.message, n_results=3)
        
        if not search_results:
            response_message = "Je n'ai pas trouvé d'informations pertinentes dans cette convention collective pour répondre à votre question."
        else:
            # Construire la réponse basée sur les résultats
            context = "\n\n".join([result["content"] for result in search_results])
            
            # Pour l'instant, on retourne simplement le contexte
            # Plus tard, on pourra intégrer un LLM pour générer une réponse plus naturelle
            response_message = f"Voici les informations pertinentes trouvées dans la convention collective :\n\n{context}"
        
        # Créer la réponse
        chat_response = ChatResponse(
            message=response_message,
            conversation_id=chat_request.conversation_id or str(uuid.uuid4()),
            sources=[{
                "article_id": result["metadata"]["article_id"],
                "article_title": result["metadata"]["article_title"],
                "content": result["content"][:200] + "..." if len(result["content"]) > 200 else result["content"]
            } for result in search_results],
            confidence=0.8 if search_results else 0.0,
            timestamp=datetime.utcnow()
        )
        
        return chat_response
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors du traitement de la question: {str(e)}"
        )

@router.get("/conversations/{idcc}", response_model=ConversationList)
async def get_conversations(
    idcc: str,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Récupère les conversations d'un utilisateur pour une CCN"""
    db = get_db()
    user = get_current_user(credentials.credentials, db)
    
    # Vérifier que l'utilisateur est abonné à cette CCN
    if idcc not in user["subscribed_ccns"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Vous n'êtes pas abonné à cette convention collective"
        )
    
    # Pour l'instant, on retourne une liste vide
    # Plus tard, on pourra implémenter la gestion des conversations
    conversations = []
    
    return ConversationList(
        conversations=conversations,
        total_count=len(conversations)
    )

@router.get("/available-ccn")
async def get_available_ccn(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Récupère les CCN disponibles pour l'utilisateur"""
    db = get_db()
    user = get_current_user(credentials.credentials, db)
    
    # Récupérer toutes les CCN
    all_ccn = db.get_all_ccn()
    
    # Marquer celles auxquelles l'utilisateur est abonné
    for ccn in all_ccn:
        ccn["is_subscribed"] = ccn["idcc"] in user["subscribed_ccns"]
    
    return {
        "ccn_list": all_ccn,
        "subscribed_ccn": user["subscribed_ccns"]
    } 