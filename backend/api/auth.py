from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from ..models.user import UserCreate, UserLogin, UserResponse, Token
from ..utils.auth import create_access_token, get_password_hash, verify_password, get_current_user
from ..utils.database import get_db
import uuid
from datetime import datetime

router = APIRouter(prefix="/auth", tags=["authentication"])
security = HTTPBearer()

@router.post("/signup", response_model=UserResponse)
async def signup(user_data: UserCreate):
    """Inscription d'un nouvel utilisateur"""
    db = get_db()
    
    try:
        # Vérifier si l'email existe déjà
        existing_user = db.get_user_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email déjà utilisé"
            )
        
        # Créer l'utilisateur
        user_dict = user_data.dict()
        user_dict["hashed_password"] = get_password_hash(user_data.password)
        del user_dict["password"]
        
        user = db.create_user(user_dict)
        
        # Retourner l'utilisateur sans le mot de passe hashé
        user_response = UserResponse(**user)
        user_response.hashed_password = None
        
        return user_response
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/login", response_model=Token)
async def login(user_credentials: UserLogin):
    """Connexion d'un utilisateur"""
    db = get_db()
    
    # Vérifier les identifiants
    user = db.get_user_by_email(user_credentials.email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect"
        )
    
    if not verify_password(user_credentials.password, user.get("hashed_password", user.get("password", ""))):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect"
        )
    
    if not user["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Compte désactivé"
        )
    
    # Créer le token
    access_token = create_access_token(data={"sub": user["email"]})
    
    return Token(access_token=access_token)

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Récupère les informations de l'utilisateur connecté"""
    db = get_db()
    user = get_current_user(credentials.credentials, db)
    
    # Retourner l'utilisateur sans le mot de passe hashé
    user_response = UserResponse(**user)
    user_response.hashed_password = None
    
    return user_response

@router.post("/refresh", response_model=Token)
async def refresh_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Rafraîchit le token d'accès"""
    db = get_db()
    user = get_current_user(credentials.credentials, db)
    
    # Créer un nouveau token
    access_token = create_access_token(data={"sub": user["email"]})
    
    return Token(access_token=access_token) 