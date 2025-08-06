from fastapi import APIRouter, Depends, HTTPException
from typing import List
from loguru import logger

from ..models.chat import ChatRequest, ChatResponse
from ..utils.auth import verify_token
from ..utils.database import get_db
from ..utils.simple_vector_db import get_vector_db
from ..utils.ai_generator import ai_generator

router = APIRouter()

@router.post("/ask", response_model=ChatResponse)
async def ask_question(chat_request: ChatRequest, current_user: dict = Depends(verify_token)):
    """Pose une question sur une CCN spécifique"""
    try:
        # Vérifier que l'utilisateur est abonné à cette CCN
        db = get_db()
        user = db.get_user_by_email(current_user["email"])
        subscribed_ccns = user.get("subscribed_ccns", [])
        
        if chat_request.idcc not in subscribed_ccns:
            raise HTTPException(
                status_code=403, 
                detail=f"Vous n'êtes pas abonné à la convention collective {chat_request.idcc}"
            )
        
        # Récupérer les informations de la CCN
        ccn_info = db.get_ccn_by_idcc(chat_request.idcc)
        if not ccn_info:
            raise HTTPException(
                status_code=404, 
                detail=f"Convention collective {chat_request.idcc} non trouvée"
            )
        
        # Rechercher dans la base vectorielle
        vector_db = get_vector_db()
        search_results = vector_db.search(f"ccn_{chat_request.idcc}", chat_request.message, n_results=3)
        
        if not search_results:
            return ChatResponse(
                response="Désolé, je n'ai pas trouvé d'informations pertinentes dans cette convention collective pour répondre à votre question. Veuillez reformuler votre question ou contacter le support.",
                sources=[],
                ccn_name=ccn_info.get("title", f"CCN {chat_request.idcc}")
            )
        
        # Générer la réponse avec l'IA
        ccn_name = ccn_info.get("title", f"CCN {chat_request.idcc}")
        ai_response = ai_generator.generate_response(
            question=chat_request.message,
            context_chunks=search_results,
            ccn_name=ccn_name
        )
        
        # Préparer les sources
        sources = []
        for result in search_results:
            sources.append({
                "content": result.get("content", "")[:200] + "...",
                "article_id": result.get("id", "N/A"),
                "relevance_score": 0.95  # Score simulé
            })
        
        logger.info(f"Question traitée pour l'utilisateur {current_user['email']} sur la CCN {chat_request.idcc}")
        
        return ChatResponse(
            response=ai_response,
            sources=sources,
            ccn_name=ccn_name
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Erreur lors du traitement de la question: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne du serveur: {str(e)}")

@router.get("/ccns")
async def get_user_ccns(current_user: dict = Depends(verify_token)):
    """Récupère les CCN auxquelles l'utilisateur est abonné"""
    try:
        db = get_db()
        user = db.get_user_by_email(current_user["email"])
        subscribed_ccns = user.get("subscribed_ccns", [])
        
        ccn_list = []
        for idcc in subscribed_ccns:
            ccn_info = db.get_ccn_by_idcc(idcc)
            if ccn_info:
                ccn_list.append({
                    "idcc": idcc,
                    "title": ccn_info.get("title", f"CCN {idcc}"),
                    "description": ccn_info.get("description", "")
                })
        
        return {"ccns": [ccn["idcc"] for ccn in ccn_list], "ccn_details": ccn_list}
        
    except Exception as e:
        logger.error(f"Erreur lors de la récupération des CCN: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne du serveur: {str(e)}")
