from pydantic import BaseModel, EmailStr
from typing import List

class CheckoutRequest(BaseModel):
    ccn_ids: List[str]
    base_url: str

class CheckoutResponse(BaseModel):
    session_id: str
    checkout_url: str
    total_price: float

class PortalRequest(BaseModel):
    return_url: str

class PortalResponse(BaseModel):
    portal_url: str

class SubscriptionInfo(BaseModel):
    subscription_id: str
    status: str
    current_period_end: int
    ccn_ids: List[str]

class Subscription(BaseModel):
    id: str
    user_id: str
    ccn_ids: List[str]
    status: str
    created_at: str
    updated_at: str

class SubscriptionCreate(BaseModel):
    user_id: str
    ccn_ids: List[str]

class SubscriptionResponse(BaseModel):
    subscription: Subscription
    message: str
