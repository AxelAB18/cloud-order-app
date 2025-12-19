from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from app.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String, index=True)
    total = Column(Float)
    status = Column(String, default="CREATED")
    created_at = Column(DateTime, default=datetime.utcnow)
