from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from .checkout import CustomerInfoDto

class OriginDto(BaseModel):
    id: str
    name: str

class DiscountDto(BaseModel):
    name: str
    type: str
    amountCents: int

class OrderItemPreviewDto(BaseModel):
    id: str
    menuItemId: str
    name: str
    price: int
    notes: Optional[str] = None
    variants: Optional[List[Dict[str, Any]]] = []
    modifiers: Optional[List[Dict[str, Any]]] = []
    stationTags: Optional[List[str]] = []

class PreviewOrderInput(BaseModel):
    restaurantId: str
    locationId: str
    locationSlug: str
    origin: OriginDto
    customer: CustomerInfoDto
    items: List[OrderItemPreviewDto]
    getSms: bool
    discount: Optional[DiscountDto] = None

class PreviewOrderResponse(BaseModel):
    previewOrderId: str
    totalPriceCents: int
