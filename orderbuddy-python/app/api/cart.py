from fastapi import APIRouter, Depends, HTTPException, Header
from app.models.preview_order import PreviewOrderInput, PreviewOrderResponse
from app.services.checkout_service import CheckoutService
from typing import Optional

router = APIRouter(prefix="/order-app/cart", tags=["cart"])

@router.post("/preview-order", response_model=PreviewOrderResponse)
async def create_preview_order(
    dto: PreviewOrderInput,
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID"),
    checkout_service: CheckoutService = Depends()
):
    try:
        # In this simplified python backend, we map the preview logic to a new method in CheckoutService
        # or we just reuse the checkout calculation logic if possible.
        # For now, let's implement create_preview_order in CheckoutService.
        result = await checkout_service.create_preview_order(dto, x_request_id)
        return {"previewOrderId": result["previewOrderId"], "totalPriceCents": result["totalPriceCents"]}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Preview order creation failed: {str(e)}"
        )
