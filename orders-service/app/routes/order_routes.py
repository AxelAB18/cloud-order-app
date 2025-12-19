from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Order
from app.schemas import OrderCreate, OrderResponse
from app.core.security import decode_token
from app.core.rabbitmq import publish_order_created

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=OrderResponse)
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    user=Depends(decode_token)
):
    new_order = Order(
        user_email=user["sub"],
        total=order.total
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    publish_order_created(new_order)

    return new_order
