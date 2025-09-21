from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class User(BaseModel):
    username: str
    password: str
    role: str

class Product(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    quantity: int
    category: Optional[str] = None

class Sale(BaseModel):
    product_id: str
    user_id: str
    quantity: int
    total_price: float
    date: datetime

class Return(BaseModel):
    sale_id: str
    reason: Optional[str] = None
    date: datetime