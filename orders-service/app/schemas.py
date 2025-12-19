from pydantic import BaseModel
from datetime import datetime

class OrderCreate(BaseModel):
    total: float

class OrderResponse(BaseModel):
    id: int
    user_email: str
    total: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
