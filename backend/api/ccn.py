from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from ..models.ccn import CCNCreate, CCNResponse, CCNListResponse
from ..utils.auth import get_current_user
from ..utils.database import get_db
from typing import List

router = APIRouter(prefix="/ccn", tags=["conventions collectives"])
security = HTTPBearer()

@router.get("/", response_model=CCNListResponse)
async def get_all_ccn():
    """Récupère toutes les conventions collectives disponibles"""
    db = get_db()
    ccn_list = db.get_all_ccn()
    
    return CCNListResponse(
        ccn_list=ccn_list,
        total_count=len(ccn_list)
    )

@router.get("/{idcc}", response_model=CCNResponse)
async def get_ccn_by_idcc(idcc: str):
    """Récupère une convention collective par son IDCC"""
    db = get_db()
    ccn = db.get_ccn_by_idcc(idcc)
    
    if not ccn:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Convention collective non trouvée"
        )
    
    return ccn

@router.post("/", response_model=CCNResponse)
async def create_ccn(
    ccn_data: CCNCreate,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Crée une nouvelle convention collective (admin seulement)"""
    db = get_db()
    user = get_current_user(credentials.credentials, db)
    
    # Vérifier que l'utilisateur est admin (pour l'instant, on accepte tous les utilisateurs)
    # Plus tard, on pourra ajouter un champ is_admin dans le modèle User
    
    try:
        ccn = db.create_ccn(ccn_data.dict())
        return ccn
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.delete("/{idcc}")
async def delete_ccn(
    idcc: str,
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Supprime une convention collective (admin seulement)"""
    db = get_db()
    user = get_current_user(credentials.credentials, db)
    
    # Vérifier que l'utilisateur est admin
    
    success = db.delete_ccn(idcc)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Convention collective non trouvée"
        )
    
    return {"message": f"Convention collective {idcc} supprimée avec succès"}

@router.get("/{idcc}/stats")
async def get_ccn_stats(idcc: str):
    """Récupère les statistiques d'une convention collective"""
    from backend.utils.simple_vector_db import get_vector_db
    
    vector_db = get_vector_db()
    stats = vector_db.get_collection_stats(idcc)
    
    return stats 