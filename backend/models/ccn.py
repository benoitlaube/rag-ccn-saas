from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class CCNBase(BaseModel):
    idcc: str  # Identifiant de la convention collective
    title: str
    description: Optional[str] = None
    sector: Optional[str] = None
    is_active: bool = True

class CCNCreate(CCNBase):
    pass

class CCNResponse(CCNBase):
    id: str
    created_at: datetime
    updated_at: datetime
    article_count: int = 0
    chunk_count: int = 0

class CCN(CCNResponse):
    raw_data: Optional[Dict[str, Any]] = None
    processed_data: Optional[List[Dict[str, Any]]] = None

class CCNChunk(BaseModel):
    id: str
    idcc: str
    article_id: str
    article_title: str
    content: str
    chunk_index: int
    total_chunks: int
    metadata: Dict[str, Any] = {}

class CCNListResponse(BaseModel):
    ccn_list: List[CCNResponse]
    total_count: int 