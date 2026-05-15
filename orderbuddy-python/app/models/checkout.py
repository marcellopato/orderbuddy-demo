from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from enum import Enum
from datetime import datetime

class MultilingualDto(BaseModel):
    en: str
    es: str
    pt: str

class CustomerInfoDto(BaseModel):
    name: str
    phone: Optional[str] = None

class CartItemInput(BaseModel):
    menuItemId: str
    quantity: int
    modifiers: Optional[Dict[str, Any]] = None

class PaymentMethod(str, Enum):
    card = "card"
    wallet = "wallet"

class CheckoutFormDto(BaseModel):
    originId: str
    menuId: str
    items: List[CartItemInput]
    paymentMethod: PaymentMethod
    customerInfo: CustomerInfoDto

class OrderStatus(str, Enum):
    pending = "pending"
    accepted = "accepted"
    ready = "ready"
    picked_up = "picked_up"
    cancelled = "cancelled"

class OrderConfirmationDto(BaseModel):
    orderId: str
    createdAt: str
    status: OrderStatus = OrderStatus.pending
    estimatedReadyAt: Optional[str] = None
