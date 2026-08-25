from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CustomerSchema(BaseModel):
    customer_id: str
    source: str
    name: Optional[str] = None
    email: Optional[str] = None
    created_at: datetime


class PaymentSchema(BaseModel):
    payment_id: str
    customer_id: str
    amount: float
    currency: str
    payment_date: datetime