from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class Order(BaseModel):
    order_id: str
    customer_id: str
    amount: float = Field(gt=0)
    timestamp: datetime
