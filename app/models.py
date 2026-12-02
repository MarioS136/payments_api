from sqlalchemy import Column, String, Integer, DateTime
from datetime import datetime
from .database import Base


class PaymentDB(Base):
    __tablename__='payments'
    id=Column(String(36), primary_key=True)
    amount=Column(Integer)
    currency=Column(String(10), default='AOA')
    phone=Column(String(20))
    reference=Column(String(100))
    status=Column(String(20), default='pending')
    created_at=Column(DateTime, default=datetime.now)
