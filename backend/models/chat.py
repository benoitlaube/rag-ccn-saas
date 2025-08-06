from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    idcc: str
    message: str

class ChatResponse(BaseModel):
    response: str
    sources: List[dict]
    ccn_name: str

class ChatMessage(BaseModel):
    id: str
    user_id: str
    ccn_id: str
    message: str
    response: str
    created_at: str
